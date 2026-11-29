# K03 — Cooking emission design numbers + containment / air-wash airflow engineering

**Project:** PanHalo V2 redesign
**Workstream:** K03 — emissions design basis, containment physics, air-wash wall jet, thermal plume, pressure losses, home-lab test methods
**Date:** 23 November 2026
**Status:** complete as an expert-knowledge report. No web access was available in this session; read section 0.1 before relying on any literature number.

---

## 0. Read this first

### 0.1 Method and limits

- **No look-ups were possible.** Web search and page fetching were unavailable. Every literature value in Part A is recalled from memory of the papers, handbooks and standards named, not re-read. Every one carries a confidence tag. Section 7 (VERIFY-NEXT) lists what to check first when web access returns.
- **Part B is derived, not recalled.** The containment, wall-jet, plume, moisture, heat-balance and pressure-loss numbers were computed for the PanHalo operating point with short Python scripts (saved in `/home/user/panhalo/analysis/k03_calcs/`, files `c1`–`c6` and `props.py`). The arithmetic is checked; the models are engineering correlations applied to a small, hot, low-Reynolds-number geometry, so each result carries a tag for how far I trust the model.
- Nothing here has been measured on PanHalo hardware. Section 3.12 gives the tests that replace these estimates with data, in the order I would run them.

### 0.2 Confidence tags

| Tag | For a recalled fact | For a computed result |
|---|---|---|
| **[HIGH]** | Standard, well-established value | Textbook physics, inputs well known; expect within about ±10% |
| **[MED]** | Recalled from a paper, handbook or datasheet; plausible, verify before publishing or designing to it | Correlation used near the edge of its validity, or inputs uncertain; expect ±30–50% |
| **[LOW]** | Uncertain recall; treat as an order of magnitude | Order-of-magnitude model; must be tested |

A tag at the end of a sentence or table row covers every number in it unless a number carries its own tag. "calc" beside a tag means I computed the value; the tag then rates the model. Targets and recommendations (sections 4 to 6) are my engineering choices and inherit the confidence of the results they rest on.

Abbreviations: ACGIH is the American Conference of Governmental Industrial Hygienists, whose ventilation manual is the standard reference for hoods and enclosures. VDI is the German engineers' association, which publishes ventilation guidelines. NDIR is non-dispersive infrared, the usual CO2 sensing method.

### 0.3 Flow convention used in this report

The team's "3 / 5 / 7.5 L/s" is ambiguous once the air is hot and wet. I use:

- **std L/s** = make-up air entering the dome, expressed at 25 °C density (1.184 kg/m³). So 3 / 5 / 7.5 std L/s = 3.55 / 5.92 / 8.88 g/s of room air [HIGH].
- **Actual L/s at the cartridge and fan** = that air heated to exhaust temperature plus the water vapour picked up. For electric/induction searing (0.3 g/s vapour) this is **3.9 / 6.0 / 8.7 L/s** (8.2 / 12.8 / 18.4 CFM), i.e. 1.16–1.3 times the std figure; on gas or with wet food it is 1.35–1.67 times [HIGH for the arithmetic; exhaust temperatures from section 3.4].

The CFD parameter file defines its 5.0 L/s at ambient density through the cartridge face, which is within 5% of my 5 std L/s. **Recommendation:** specify set-points as mass flow (std L/s) and size the fan for the actual volume flow.

### 0.4 Reference geometry

"As drawn" means the defaults in `/home/user/panhalo/analysis/cfd/phgeom.py`: pan rim radius 140 mm, pan depth 50 mm, dome rise 65 mm, glass hole radius 52 mm, basket outer radius 45 mm, deflector flange radius 64 mm, air-wash slot 4 mm, basket drop 50 mm, perforated band 15 mm tall at 40% open, cartridge face radius 42 mm, uniform rim lift 0.75 mm.

"Optimised" means the changes recommended in this report: glass hole radius 55 mm (annulus 31 cm²), flange lip radius 66–68 mm, converging slot 5.5 mm at entry to 3.5–4 mm at the lip with a rounded inner corner, band 24 mm tall at 50% open, make-up inlet at least 30 cm², exhaust outlet at least 32 cm², soft rim seal.

```
                      knob: cell + PCB
                 _________________________
   exhaust  <== |   fan (clean side)      | ==> exhaust outlet (>= 32 cm2)
                |   cartridge             |
 make-up  ==>   |_________________________|   <== make-up inlet (>= 30 cm2)
 =====glass=====|  |               |  |=====glass==================\
   wash jet <---+  |    basket     |  +---> wash jet (slot 3.5-4 mm) \
   along glass     | band + mesh   |    flange lip r0 = 64-68 mm      \   dome rise
                   | fume enters   |                                   \  55-65 mm
                   |___solid tray__|                                    |
            ~~~~~~ plume from pan ~~~~~~                                | rim seal
   ________________ pan floor 200-260 C _______________________________/
```

### 0.5 Cross-check against sibling reports

Made after this report was written, from the summary lines of K04 (fans and acoustics) and K09 (materials and thermal) only, not a full reading:

- **System pressure.** K04's provisional curve is 80 / 150 / 256 Pa at 3 / 5 / 7.5 L/s. That matches my "as drawn with a 110 Pa cartridge" case (82 / 157 / 281 Pa). My headline 49 / 92 / 162 Pa assumes a 70 Pa cartridge and the optimised inlet, band and outlet. The two reports agree that system pressure, and so the cartridge, is the main lever on noise.
- **Exhaust temperature.** K09 gives 74–97 °C at 3 L/s for a hard sear and 80–100 °C on gas at 5 L/s. I get 67–75 °C and 96–139 °C. The gas difference is my hotter assumption for make-up air at the module (60–100 °C). Both conclude that more flow does not fix gas.
- **Under-pressure.** K09 says 3–6 Pa is enough against 0.1–0.5 Pa of buoyancy; I say at least 2.5–3 Pa at the lowest speed against 0.10–0.25 Pa. Consistent.
- **Rim leakage.** K09 quotes 1.1 L/s through a 0.3 mm rim gap at 15 Pa. My viscous-gap model gives 0.30 L/s for the same gap with a 5 mm contact land (section 3.3); the sharp-orifice formula gives about 1 L/s. Thin gaps are viscous, so I believe the lower figure. It matters for how much burner exhaust a "good" seal still lets in.

**[corrected by auditor] Four cross-report conflicts that the summary-line check above missed.** Each is explained in "Independent audit notes" at the end of this report.

- **Cartridge pressure, and so the whole fan duty.** Three sources in this project now give three figures for the cartridge at 5 std L/s: 70 Pa here (a budget), about 110 Pa implied by the K04 brief, and about 280 Pa in the system model (`analysis/model/panhalo_model.py`: E11 glass pleated 92 mm disc with 20 mm pleats and a carbon web, representative media data; 210 Pa for E10). The system model's totals are 200 / 323 / 493 Pa at 3 / 5 / 7.5 L/s against my 49 / 92 / 162 Pa. Mine is the outlier and it is the optimistic one. In that model a 70–77 Pa cartridge at normal flow needs about 0.25 m² of E10 media (a 140 mm disc with 30 mm pleats), 3.6 times the provisional media area.
- **Exhaust temperature and the hot-side rating.** K09 concludes "specify for 85 °C continuous and 100 °C excursions" on electric and induction. Section 5.2 of this report said 70 °C suffices. K09 is right; see the corrections in sections 3.4 and 5.2.
- **What V1 moved.** Section 3.10 here says about 4.1 L/s (2.7–5.4). K04 says about 1.7 L/s (0.9–2.3). The difference is the assumed rim leak (4 cm² here, tight in K04) and filter resistance (45 Pa at 4 L/s here, far more in K04). Neither is measured.
- **Noise at normal.** 47–51 dBA here (a bare catalogue blower on a table); 36–43 dBA in K04 (backward-curved wheel, enclosed inlet, lined outlet). Both use the 92 Pa system curve, which the first bullet puts in doubt.

---

## 1. Bottom line

**Verdict on the provisional "coaxial air-wash puck": the physics supports it, with six corrections and two open risks.**

Supported:

1. **Enclosing the pan is what makes a small fan work.** An open 28 cm pan throws a plume of 6–13 L/s at rim height on electric and 10–23 L/s on gas, growing to 15–45 L/s at 30 cm [MED]. Standard industrial-hygiene sizing asks for roughly 15–90 L/s to capture it in the open close to the pan, and 185–370 L/s at kitchen-hood height. A closed dome needs only 1–3 L/s to hold every leak flowing inward [MED]. Section 3.1.
2. **Containment is easy.** The buoyancy head across a 55–65 mm dome at 80–120 °C is only 0.10–0.25 Pa [HIGH]. Any under-pressure above about 2.5 Pa gives more than 1 m/s inward through any gap wide enough to matter [HIGH]. Section 3.2.
3. **Make-up air from the top is the right choice.** Rim-only make-up would need 15–20 cm² of deliberate rim openings, which on gas would swallow burner exhaust. Section 3.3.
4. **3 / 5 / 7.5 std L/s is the right order of magnitude**, set by heat and moisture rather than capture: predicted exhaust 67 / 59 / 54 °C and dew point 52 / 44 / 38 °C on electric or induction [MED]. Sections 3.4 and 3.5. [corrected by auditor: those exhaust figures assume 25 °C make-up and a 230 °C pan. With make-up 10–20 K warm or a 300 °C pan they rise to about 67–78 °C at 5 std L/s and 84–90 °C at 3; design the hot side for 85 °C continuous, 100 °C excursions (sections 3.4, 5.2; K09 agrees).]

Corrections:

5. **The dome under-pressure is a by-product of the wash-jet velocity, not a containment need.** As drawn it is about 5 / 15 / 34 Pa at 3 / 5 / 7.5 std L/s because of sharp corners and a small annulus [MED]. Aim for about 3 / 9 / 20 Pa. Lower is better on gas because rim leaks then ingest less burner exhaust. [corrected by auditor: 5 / 15 / 34 Pa is for a 2 cm² rim. With the `phgeom.py` default rim of 0.75 mm (6.6 cm²), which section 0.4 calls "as drawn", the same model gives about 3.2–3.7 / 9–10 / 20–23 Pa (section 3.3), and the system model gives 8.4 Pa at 5 L/s. Compare CFD against 9–10 Pa, not 15.]
6. **The air-wash will keep the glass free of fog and will roughly halve, not prevent, smoke film toward the rim; it does nothing against splatter** [corrected by auditor; the original heading said "free of fog and smoke film", which the next sentence contradicts]. The film next to the glass is at least 90% room air for only the first 27–31 mm of travel and about 45–50% at the rim [MED]. Droplets above roughly 30–50 µm fly straight through it [HIGH]. Say "stays fog-free", never "stays clean". Section 3.7. [corrected by auditor: in steady searing the fog-free view comes mainly from dilution, not from the film. The through-flow holds the dome dew point at 38–52 °C while the glass sits at 58 °C or more with the wash and 81 °C or more without it (sections 3.4 and 3.5). The film's own contribution is the first minutes after a cold start and the smoke-film reduction.]
7. **Use a 3.5–4 mm slot, not 6 mm**, with a flange lip that launches the jet radially at r = 64–68 mm, a rounded inner corner and at least 12 mm of slot length. The slot Reynolds number is 350–950 whatever the slot height, so the jet is transitional: standard turbulence-model CFD will misjudge it and it must be checked with fog and a laser sheet [HIGH for the Reynolds number].
8. **The fume band as drawn is too small**: 15 mm at 40% open gives 3.6 m/s through the holes and about 9 Pa at normal flow [MED]. Make it 24 mm at 50% open.
9. **Exhaust temperature barely responds to fan speed** (about 2–4 K lower per extra L/s) because more wash air also picks up more heat [MED]. Use the temperature sensor for protection and for burst detection, not as a set-point loop.
10. **The fan duty is harder than a 75 mm scroll blower can meet.** With a cartridge of 70 Pa clean at normal flow the system needs about 49 / 92 / 162 Pa clean and 79 / 137 / 227 Pa loaded at 3.9 / 6.0 / 8.7 actual L/s [MED]. The V1 blower shuts off at 121 Pa. The cartridge is 70–80% of the total once the rest is cleaned up, so cartridge face area is the lever for both noise and power. Section 3.10. **[corrected by auditor] The 70 Pa cartridge is an unvalidated budget and these pressures are a best case, not a design duty.** The project's system model gives about 280 Pa for an E11 pleated cartridge of the provisional size at 5 std L/s (210 Pa for E10) and 200 / 323 / 493 Pa for the system at 3 / 5 / 7.5 L/s; this report's own Ergun table puts a pellet-carbon bed alone at 61–103 Pa on the 84 mm face. Do not choose the fan, the battery or the noise target from 92 Pa. Either measure a candidate cartridge first (Test 1) or commit to about three to four times the provisional media area.

Open risks:

11. **Gas stoves.** The module sits where the burner plume converges. Make-up air drawn at the module is likely 60–125 °C, not room air, which puts the cartridge and fan at 90–140 °C whatever the fan speed [LOW–MED]. "Exhaust at or below 70 °C" is probably not achievable on gas. This drives materials, fan choice and battery placement and must be measured before anything else is frozen. Section 3.4. [corrected by auditor: 90–140 °C corresponds to make-up air of 60–100 °C. The upper end of this report's own estimate for a 3.5–4.4 kW burner (make-up at 145–170 °C) gives about 155–190 °C at the cartridge with the section 3.4 heat balance.]
12. **Steam bursts and a stopped fan both defeat containment.** Deglazing makes 5–10 g/s of steam for a few seconds, which is 8.5–17 L/s and more than any feasible fan flow [MED]. With the fan off, the air-wash annulus becomes an unfiltered chimney carrying 0.02–0.4 L/s plus all generated vapour [MED]. Neither is dangerous; both need honest claims and a battery-reserve rule. Sections 3.3 and 3.6.

One geometry conflict to raise with the design lead: **a basket hanging 50 mm below the glass leaves only 5–15 mm of clearance above the pan-rim plane at the centre**, which is exactly where tall food sits and is the founder's stated reason for having a dome. Section 6, item 8.

---

# PART A — Cooking emissions design basis

All literature values in Part A are recalled. Where sources disagree by a factor of ten or more, I say why and choose a design number.

## 2.1 Temperatures: pan surfaces and oil smoke points

| Quantity | Value | Conf. | Note |
|---|---|---|---|
| Maillard browning becomes fast | 140–165 °C | HIGH | Why searing needs a dry, hot surface |
| Eggs, gentle sauté | 120–160 °C | MED | Low emission regime |
| Pan-frying, shallow-frying | 175–205 °C | MED | |
| Recommended sear (steak, burgers) | 200–260 °C | MED | Design nominal 230 °C |
| Cast iron preheated hard on gas or induction ("ripping hot") | 290–370 °C | MED | Design worst case 300 °C |
| Home wok stir-fry on a domestic burner | 200–260 °C; restaurant 250–350 °C+ | MED | |
| PTFE non-stick maximum | 260 °C | HIGH | Coating degrades above; not a PanHalo problem to solve |
| Leidenfrost point of water on a steel pan | about 190–220 °C | MED | Sets how violently wet food and deglazing liquid flash |
| Pan side-wall temperature when the floor is at 230 °C | 150–200 °C | MED | 175 °C used in the heat balance |
| Black-body-like emission from the pan floor (emissivity 0.8) | 2.9 / 3.7 / 4.9 kW/m² at 230 / 260 / 300 °C | HIGH | Calc. This is what heats the glass and the basket tray |

**Smoke points** (onset of continuous visible smoke; fall by tens of degrees as the oil ages or picks up food debris) [MED for every row]:

| Fat | Smoke point | Fat | Smoke point |
|---|---|---|---|
| Butter | 150–175 °C | Canola, refined | 205–230 °C |
| Extra-virgin olive oil | 160–207 °C | Sunflower, refined | 225–232 °C |
| Lard, bacon fat | 180–190 °C | Peanut, corn, soybean, refined | 230–234 °C |
| Beef tallow | 200–215 °C | Ghee / clarified butter | 230–250 °C |
| Grapeseed | about 215 °C | Avocado, refined; safflower, refined | 250–270 °C |

Flash point of cooking oils is about 300–330 °C, fire point about 340–360 °C and autoignition about 360–445 °C [MED].

**Design consequence.** A 230–260 °C sear is at or above the smoke point of every common fat except refined avocado and safflower. PanHalo's core use case is, by definition, cooking above the smoke point. Emission rises steeply with temperature in this region, roughly doubling every 10–15 °C near the smoke point [MED], so the worst case is not a small multiple of the nominal: it is ten times.

## 2.2 Particle mass emission rates

### What the literature reports

| Source (recalled) | Activity | PM2.5 emission | Conf. |
|---|---|---|---|
| He, Morawska et al., Atmos. Environ. 38 (2004), 15 Brisbane houses | Frying | 2.68 mg/min | MED |
| same | Grilling | 2.78 mg/min | MED |
| same | General cooking | 0.11 mg/min | MED |
| O'Leary et al., Indoor Air 29 (2019), whole meals in a test kitchen | Cooked meals | 0.54–3.7 mg/min | MED–LOW |
| Olson and Burke, ES&T 40 (2006), personal-monitor study | All cooking, mean | 36 mg/min | LOW–MED |
| same | Frying / grilling / burned food | about 60 / 173 / 470 mg/min | LOW |
| Berkeley Lab apartment studies (Chan, Singer and co-workers, about 2018) | Mass per cooking event | typically tens of mg; range about 1–1,000 mg | LOW |
| Korean Ministry of Environment kitchen tests (2016) | Peak room PM2.5: grilled mackerel / pork belly / fried egg / fried rice | about 2,290 / 1,360 / 1,130 / 183 µg/m³ | MED–LOW |
| See and Balasubramanian, Atmos. Environ. 42 (2008), at the stove | Deep-fry / pan-fry / stir-fry / boil / steam | about 190 / 130 / 120 / 81 / 66 µg/m³ | MED–LOW |
| Sjaastad and Svendsen (2008, 2010), pan-frying beefsteak | Breathing-zone total particles | 1–11.6 mg/m³ | LOW–MED |
| Commercial test data (South Coast AQMD / UC Riverside 1997; Hildemann 1991; McDonald 2003) | Griddle-fried hamburger | about 1–5 g PM per kg meat | MED |
| same | Under-fired charbroiled hamburger | about 15–40 g/kg | MED |

### Why these differ by 100 times, and which to design to

- Residential chamber and house studies (0.1–5 mg/min) measure what stays airborne as PM2.5 after seconds to minutes of dilution, deposition and evaporation, mostly for moderate cooking.
- Commercial emission factors (1–5 g/kg for a griddle) include condensable organics and coarse grease, for fatty patties on very hot plates. For 0.45 kg of burgers over 8 minutes that is 60–280 mg/min [MED, calc].
- A lid sees something in between and closer to the commercial figure, because it collects the emission within one second of release, before coarse droplets have fallen out and before semi-volatile vapour has dispersed.

A sanity check from the room side: a hard sear that visibly hazes a 100 m³ apartment to about 1,000 µg/m³ has put about 100 mg of fine particles into the air; one that sets off a hallway smoke alarm has released several hundred milligrams to a gram [MED, calc; alarm threshold LOW].

**Design numbers (my choice):** fine smoke generation inside the dome **10 mg/min nominal, 100 mg/min worst case**; per 10-minute cook **100 mg nominal, 1 g worst case** [LOW–MED]. These feed filter loading, not a marketing claim.

## 2.3 Particle number and size

| Quantity | Value | Conf. | Source (recalled) |
|---|---|---|---|
| Ultrafine particle emission rate, frying and grilling | 10¹¹–10¹² particles/min typical | MED | He et al. 2004 (about 5–7 × 10¹¹); Buonanno et al. 2009 |
| Ultrafine emission, hard frying, and gas or electric burners themselves | 10¹²–10¹³ particles/min | MED | Wallace et al. 2004, 2008; Wallace and Ott 2011 |
| Peak ultrafine concentration in a kitchen while frying bacon | about 1.6 × 10⁵ /cm³ electric, 5.9 × 10⁵ /cm³ gas | MED–LOW | Dennekamp et al. 2001 |
| Number mode of frying and oil-heating aerosol | 20–80 nm, growing toward 100–150 nm at high emission | MED | Abdullahi et al. review 2013; Wallace; Yeung and To |
| Mass (volume) mode of oil smoke | 0.2–0.5 µm | MED | same |
| Second, mechanical mode (bursting water bubbles in fat) | 1–10 µm airborne; 50 µm–2 mm ballistic splatter | MED | Commercial-kitchen effluent studies (ASHRAE research project 745) |
| Share of particle number below 100 nm | above 90% | MED | Wallace et al. 2004 |

**What the filter will actually see under a dome** [calc, MED]:

- Concentration at 6 actual L/s: 28 mg/m³ at 10 mg/min and 278 mg/m³ at 100 mg/min. Number concentration 3 × 10⁶–3 × 10⁷ /cm³.
- Aerosol age at the filter is about 0.8 s (5 L free volume, 6 L/s). The coagulation half-time at these concentrations is 70–700 s, so the aerosol reaches the filter essentially fresh: number mode 20–60 nm, mass mode 0.1–0.4 µm.
- That mass mode sits on the most-penetrating particle size of fibrous filters. **Specify the particulate stage by its efficiency at 0.1–0.3 µm**, not by a nominal micron rating.
- Cooking smoke is an oil aerosol. Oil coats fibres and neutralises electret (electrostatically charged) media, so charged media that test well on salt lose efficiency in this service [MED]. This is a filter-workstream decision; the emission basis here says it matters.
- Inside the dome the smoke is nearly invisible while the fan runs: light transmission over a 0.15 m path is 98% at 10 mg/min and 85% at 100 mg/min. With the fan off the same sources make the dome hazy to opaque within a minute. This is a ready-made demonstration, and a reason the dome will look clear in use.

## 2.4 Grease: aerosol, splatter and semi-volatile vapour

| Stream | Nominal per 10-min cook | Worst case | Conf. | Where it goes |
|---|---|---|---|---|
| Ballistic splatter, above about 50 µm | 1–3 g | 10 g (bacon, skin-on chicken, wet food into oil) | LOW–MED | Dome, basket tray, band; never reaches the cartridge |
| Coarse aerosol, 1–20 µm | 100 mg | 1 g | LOW | Grease mesh if it has enough inertial capture; otherwise the cartridge |
| Fine smoke, below 1 µm | 100 mg | 1 g | LOW–MED | Cartridge particulate stage |
| Semi-volatile organic vapour | see below | see below | LOW | Passes a hot particle filter; loads the carbon or re-condenses in the exhaust |

**Particle behaviour in the lid's air speeds** (oil droplets, air at 80 °C) [HIGH, calc]:

| Diameter | Settling speed | Stopping distance from 2 m/s | Follows the air? |
|---|---|---|---|
| 0.3 µm | 0.004 mm/s | 0.001 mm | Completely |
| 1 µm | 0.03 mm/s | 0.006 mm | Completely |
| 5 µm | 0.6 mm/s | 0.12 mm | Yes |
| 10 µm | 2.4 mm/s | 0.5 mm | Mostly |
| 30 µm | 21 mm/s | 4.3 mm (3.6 mm with finite-Reynolds drag) | Partly; crosses a thin wall jet |
| 100 µm | 0.2 m/s | 48 mm by Stokes' law; about 34 mm with finite-Reynolds drag | No; ballistic |
| 300 µm | 1.1 m/s | 430 mm by Stokes' law; about 235 mm with finite-Reynolds drag | No |

[corrected by auditor: the stopping distances were pure Stokes values, which over-state the range once the droplet Reynolds number passes about 1 (it is 10 at 100 µm and 29 at 300 µm from 2 m/s). The corrected figures use the Schiller–Naumann drag law. The settling speeds already included it. The conclusion is unchanged: everything above about 50 µm is ballistic at the scale of a 5–12 mm film.]

**What a wire grease mesh can do** (single-wire impaction, Stokes number = τU/d_wire) [MED, calc]: with 0.4 mm wire at 2 m/s the capture per wire is about 0% at 2 µm, 30% at 5 µm, 68% at 10 µm and 90% at 20 µm. Four layers of 20-mesh therefore take most droplets above about 8–10 µm and almost nothing below 3 µm. Finer wire (0.1–0.2 mm) or higher velocity moves the cut to 3–5 µm. The mesh protects the cartridge from splatter and coarse grease; it does not touch smoke.

**Semi-volatile vapour: a reason to keep the filter cool that is separate from material limits.** Oil smoke is largely condensed decomposition products, including free fatty acids. Their vapour pressure climbs fast with temperature. For palmitic acid as a marker, the saturation concentration is about 5–50 mg/m³ at 60 °C, 12–100 mg/m³ at 70 °C and 190–650 mg/m³ at 100 °C (two estimates of the heat of vaporisation; real smoke is a mixture, so true partial pressures are lower) [LOW]. A particle filter at 100–120 °C therefore lets a large part of the "smoke" through as vapour, which either loads the carbon or re-condenses as a blue-white wisp when the exhaust meets room air. At 60 °C the effect is ten or more times smaller. **Every 10 K cooler at the cartridge roughly halves vapour pass-through** [LOW]. [corrected by auditor: (1) my own estimate from a recalled 1 mmHg at about 154 °C gives 25–120 mg/m³ at 100 °C and 2–10 mg/m³ at 60 °C, two to five times below the figures above; the order of magnitude is unsettled (VERIFY-NEXT 8). (2) Even the lower 60 °C figure is comparable with the nominal 28 mg/m³ of smoke under the dome (section 2.3), so cooling the cartridge reduces but does not remove vapour pass-through at nominal loading; the carbon stage must be sized for it either way.]

## 2.5 Gases and odour

### Compounds, emission rates and thresholds

Odour thresholds are from Nagata's triangle-bag compilation (Japan Ministry of the Environment, 2003) as I recall them [MED]. Emission rates are order-of-magnitude [LOW] unless noted.

| Compound | Source in cooking | Character | Threshold (ppb) | Mass that brings a 100 m³ flat to threshold | Typical emission while frying |
|---|---|---|---|---|---|
| Acrolein | Glycerol and linolenic-acid breakdown above about 180 °C | Acrid, eye-stinging | 3.6 | 0.83 mg | 0.1–1 mg/min; more above the smoke point |
| Acetaldehyde | Oil oxidation, Maillard | Pungent, fruity | 1.5 | 0.27 mg | 0.1–1 mg/min |
| Formaldehyde | Oil oxidation; gas flames | Pungent | 500 | 61 mg | 0.05–0.5 mg/min; health-relevant, not odour-relevant |
| Hexanal | Linoleic-acid oxidation | Green, fatty, tallow | 0.28 | 0.11 mg | 0.1–1 mg/min |
| Heptanal | Oil oxidation | Fatty, rancid | 0.18 | 0.08 mg | 0.05–0.5 mg/min |
| Octanal | Oleic-acid oxidation | Fatty, soapy | 0.010 | 0.005 mg | 0.05–0.5 mg/min |
| Nonanal | Oleic-acid oxidation | Fatty, waxy | 0.34 | 0.20 mg | 0.1–1 mg/min |
| Decanal | Oleic-acid oxidation | Waxy, orange peel | 0.40 | 0.26 mg | 0.05–0.5 mg/min |
| 2,4-Decadienal | Linoleic-acid oxidation | "Deep-fried" | about 0.05–0.2 [LOW] | about 0.05 mg | 0.05–0.5 mg/min |
| Butyric acid | Butter, dairy fat | Rancid, cheesy | 0.19 | 0.07 mg | µg/min to 0.1 mg/min |
| Isovaleric acid | Meat, cheese | Sweaty | 0.078 | 0.03 mg | µg/min |
| Hexanoic acid | Fat oxidation | Goaty, fatty | 0.60 | 0.29 mg | µg/min to 0.1 mg/min |
| Acetic acid | Vinegar, fat oxidation | Sour | 6.0 | 1.5 mg | up to grams when deglazing with vinegar |
| Hydrogen sulfide | Eggs, meat, brassicas | Rotten egg | 0.41 | 0.06 mg | µg/min |
| Methanethiol | Meat, brassicas, alliums | Cabbage | 0.070 | 0.014 mg | µg/min |
| Dimethyl sulfide / disulfide | Brassicas, seafood, alliums | Cooked cabbage, garlic | 3.0 / 2.2 | 0.76 / 0.85 mg | µg/min |
| Diallyl disulfide | Garlic | Garlic | 0.22 | 0.13 mg | µg/min to 0.1 mg/min |
| Trimethylamine | Fish, especially not-quite-fresh | Fishy | 0.032 | 0.008 mg | µg/min; up to mg per cook |
| Ammonia | Fish, protein breakdown | Sharp | 1,500 | 104 mg | Irrelevant to odour |

Named measurements I recall: acrolein of 26–65 µg/m³ in kitchens after cooking with oils (Seaman, Bennett and Cahill, Atmos. Environ. 43, 2009) [MED]; acrolein emission from a litre of oil at 180 °C of roughly 5–50 mg/h, several times higher at 240 °C (Fullana et al. 2004; Katragadda et al. 2010) [LOW]; aldehyde emissions of the order of 10–100 mg per kg of food for stir-frying (Schauer et al. 2002) and gram-per-kilogram levels for charbroiling (Schauer et al. 1999) [LOW].

### Design numbers for the gas phase

- **Adsorbable organic vapour reaching the carbon: 6 mg/min nominal (60 mg per cook), 50 mg/min worst case (500 mg per cook)** [LOW].
- **Deglazing with 100 mL of wine releases about 9.5 g of ethanol** (12% by volume × 0.789 g/mL) in a minute or two [HIGH, calc]. That is 20–150 times the whole cook's odorant load. Ethanol is weakly held by carbon and will pass, and it can displace lighter compounds already adsorbed. Do not size the carbon for it; do not promise anything about wine or vinegar fumes.
- Acrolein inside the exhaust stream before the carbon: 0.1–2 mg/min in 0.36 m³/min is 0.3–6 mg/m³, i.e. 0.1–2.4 ppm [LOW, calc], against an eye-irritation threshold of about 0.1–0.3 ppm [MED]. If the carbon is absent or spent, the exhaust will sting at close range. Plain activated carbon holds light aldehydes (acrolein, acetaldehyde, formaldehyde) poorly; heavier C6–C10 aldehydes and fatty acids adsorb well [MED]. This points to a blended or impregnated sorbent, a filter-workstream decision.

### What a given removal fraction means for smell

Perceived odour intensity follows a power law in concentration with an exponent of about 0.3–0.6 for these compounds [MED]. So:

| Overall removal | Concentration left | Perceived strength |
|---|---|---|
| 50% | 1/2 | about 0.65–0.8 of the original: barely different |
| 90% | 1/10 | about 0.25–0.5: clearly weaker, still there |
| 99% | 1/100 | about 0.06–0.25: faint |

A cook emits each of the main fatty aldehydes at roughly 10–100 times the amount needed to bring a 100 m³ flat to threshold (compare the last two columns above) [LOW]. **Ninety percent overall removal leaves a faint smell; it does not leave none.** Trimethylamine is far worse: a few micrograms is detectable. Claim "much less cooking smell", never "odourless".

Lingering next-day smell is carried mostly by grease aerosol and semi-volatile compounds that deposit on fabrics and walls and re-emit for hours to days [MED]. Capturing the aerosol at the pan therefore does more for the "morning after" than the gas-phase numbers suggest.

## 2.6 Water vapour

| Case | Evaporation | Conf. | Basis |
|---|---|---|---|
| One 350–450 g steak, sear | 0.1–0.25 g/s average; 0.5–1 g/s for the first 10–20 s | MED | Steak loses 15–20% of raw mass, mostly water |
| Four burger patties (600 g) | 0.2–0.25 g/s | MED | 25–35% cook loss including fat |
| Bacon, 250 g | about 0.15 g/s | MED | About 35–40% of raw mass is lost as water |
| Skin-on chicken thighs | 0.2–0.3 g/s | MED | |
| Stir-fried vegetables, high heat | 0.2–0.4 g/s; 1 g/s with wet vegetables | MED | |
| Mushrooms or onions sweating | 0.4–0.5 g/s | MED | 500 g of mushrooms shed 200–250 g |
| Simmering or reducing a sauce | 0.25–0.8 g/s | HIGH | 0.6–1.9 kW into the liquid ÷ 2,257 kJ/kg |
| Deglazing, first seconds | 2–10 g/s | MED | Section 3.6 |

One gram per second of steam is 1.70 L/s at 100 °C [HIGH].

**Design numbers:** 0.3 g/s nominal, 1.0 g/s sustained worst case, 5 g/s for 3 s as the design burst.

## 2.7 Gas-burner pollutants a filter lid cannot fix

| Quantity | Value | Conf. |
|---|---|---|
| US residential burner input | 1.5–2.8 kW standard; 3.5–5.3 kW power burners | HIGH |
| Fraction of gas-burner heat that reaches the pan | 32–45% (electric coil 70–75%, radiant smooth-top 65–75%, induction 80–88%) | MED |
| NO2 emission factor, cooktop burners | about 5–20 ng per joule of gas; about 10 typical | MED (Singer et al. 2017; Lebel et al. 2022) |
| NO2 per kW of burner | about 36 mg/h | MED, calc |
| CO emission factor | about 20–250 ng/J depending on burner condition | MED |
| Example: 2.6 kW for 15 min into a closed 100 m³ flat | NO2 about 23 mg, giving about 230 µg/m³ (125 ppb); CO about 140 mg, giving about 1.2 ppm | MED, calc |
| Reference limits | NO2: WHO 1-hour 200 µg/m³, US EPA 1-hour 100 ppb | HIGH |

Burner exhaust forms under and around the pan, outside the dome. PanHalo never sees it, apart from the small part drawn in through rim leaks, and a particulate-plus-carbon cartridge removes none of the CO and only a small, short-lived fraction of the NO2 [MED]. **Make no claim about NO2, CO or "gas-stove pollution".** The honest statement is that PanHalo addresses what the food and the oil emit.

## 2.8 Capture-efficiency benchmarks

| Benchmark | Value | Conf. |
|---|---|---|
| Berkeley Lab, installed hoods in the lab and in homes | Capture efficiency from below 15% to above 98%; about 200 CFM "necessary but not sufficient" for more than 75% on front burners | MED |
| Berkeley Lab (Lunden, Delp, Singer 2015) | Capture of cooking particles tracks capture of burner CO2 on back burners; lower and erratic for front-burner stir-frying | MED |
| NIST (Rim et al. 2012) | Hoods cut ultrafine exposure by about 31–94% depending on flow and burner position | MED–LOW |
| ASTM E3087 | Standard capture-efficiency test: tracer gas from heated emitters on the cooktop; efficiency from tracer concentration in the exhaust, the room and the supply | HIGH that it exists; MED on details |
| ASHRAE 62.2 | 100 CFM on-demand kitchen exhaust at no more than 3 sone | HIGH |
| California Title 24 (2022) | Either a minimum capture efficiency of about 50–85% or a minimum flow of about 110–280 CFM, depending on dwelling size and fuel | MED |
| Recirculating carbon hoods | About 30% PM2.5 reduction; NO2 removal decaying from about 60% to 20% in weeks | MED (already in report R02) |

**What "capture" means for a lid.** Three numbers multiply:

1. **Containment while the lid is down.** With the under-pressure of section 3.2 this should be 97–99% outside steam bursts.
2. **Share of the emission that happens while the lid is down.** This dominates. A flip coincides with a burst of emission, so I weight open time by 1.5.
3. **Single-pass filter efficiency.**

| Cook | Emission share while open | Capture, lid simply lifted | Capture if a "tilt" mode catches 60% | Overall PM removal at 85% / 95% filter efficiency (tilt mode) |
|---|---|---|---|---|
| Steak, 10 min, lifted twice for 15 s | 8% | 91% | 95% | 81% / 90% |
| Burgers, 10 min, lifted once | 4% | 94% | 97% | 82% / 92% |
| Bacon, 12 min, lifted three times | 9% | 89% | 94% | 80% / 90% |
| Sauté, stirred every 30 s for 8 s | 32% | 67% | 86% | 73% / 82% |
| Stir-fry, tossed half the time | 50% | 49% | 79% | 67% / 75% |

All [LOW–MED, calc]. **A realistic product-level target is 75–90% less PM2.5 for sear-and-fry cooks.** Stir-frying is a weak use case unless the tilt mode works. The clear dome matters because it removes the need to lift the lid just to look.

For scale: removing 80% of a cooking source is equivalent, for time-averaged room concentration in a 100 m³ flat, to running an air purifier with a clean-air delivery rate of about 320–400 m³/h (190–235 CFM) for the whole exposure period, meaning the cook and the hours of decay after it, not the cook alone [corrected by auditor: the figure is four times the room's own loss rate of 0.8–1.0 per hour times 100 m³, which is a statement about the time-integrated concentration], and it also prevents the deposition that a purifier cannot undo [MED, calc].

## 2.9 Design-numbers table

| # | Quantity | Nominal | Worst case | Conf. |
|---|---|---|---|---|
| 1 | Pan floor temperature | 230 °C | 300 °C | MED |
| 2 | Pan wall temperature | 175 °C | 220 °C | MED |
| 3 | Radiant emission from pan floor | 2.9 kW/m² | 4.9 kW/m² | HIGH |
| 4 | Water vapour, sustained | 0.3 g/s | 1.0 g/s | MED |
| 5 | Steam burst | 2 g/s for 5 s | 5–10 g/s for 3 s | MED |
| 6 | Fine smoke (below 1 µm) generated in the dome | 10 mg/min; 100 mg per cook | 100 mg/min; 1 g per cook | LOW–MED |
| 7 | Coarse grease aerosol (1–20 µm) reaching the intake | 10 mg/min | 100 mg/min | LOW |
| 8 | Ballistic splatter onto dome, tray and band | 1–3 g per cook | 10 g per cook | LOW–MED |
| 9 | Particle number emission | 10¹² /min | 10¹³ /min | MED |
| 10 | Size at the filter | Number mode 20–60 nm; mass mode 0.1–0.4 µm; coarse mode 2–10 µm | — | MED |
| 11 | Adsorbable organic vapour to the carbon | 6 mg/min; 60 mg per cook | 50 mg/min; 500 mg per cook; plus about 10 g ethanol per wine deglaze | LOW |
| 12 | Acrolein | 0.1 mg/min | 1–2 mg/min | LOW |
| 13 | Make-up air temperature at the module | 25 °C [corrected by auditor: a lower bound; plan on 35–45 °C, see note below] | 40 °C (summer, electric); 60–125 °C on gas [corrected by auditor: up to 145–170 °C on a 3.5–4.4 kW burner per section 3.4] | MED; gas LOW |
| 14 | Sensible heat picked up by the through-flow | 205 W at 5 std L/s | 250–320 W; plus 50–270 W of burner exhaust through rim leaks on gas | MED–LOW |
| 15 | Exhaust temperature at 5 std L/s | 59 °C [corrected by auditor: 67–75 °C if the make-up arrives at 35–45 °C] | 67 °C (hot empty pan) [corrected by auditor: 74–78 °C for the 300 °C pan of row 1; 84–90 °C at 3 std L/s]; 95–140 °C on gas | MED; gas LOW |

[corrected by auditor, rows 13 and 15: the nominal 25 °C make-up assumes the module breathes undisturbed room air. On any hob the outside of the pan wall (150–200 °C) drives an annular plume of roughly 50–100 W up the dome toward the module, the dome's own outer surface adds a warm boundary layer, and some of the 59 °C exhaust is re-ingested unless inlet and outlet are well separated (10 / 20 / 30% re-ingestion raises the exhaust by about 4 / 9 / 15 K). A radiant or coil hob with exposed element around the pan behaves like a low gas flame. Each kelvin on the make-up adds about 0.76 K to the exhaust. The worst-case column also never ran this table's own 300 °C pan through the heat balance.]
| 16 | Dew point of the exhaust at 5 std L/s | 44 °C | 63 °C at 1 g/s | HIGH given row 4 |
| 17 | Equivalent convective plume power of the open pan | 250 W electric/induction | 400 W; 1.0–2.4 kW on gas | MED |
| 18 | Open-pan plume flow at rim height | 6–11 L/s | 10–23 L/s on gas | MED |
| 19 | Cook duration | 10 min | 25 min | MED |
| 20 | Lid lifts | 2 × 15 s | 6 × 15 s | MED |
| 21 | Rim leak area | 2 cm² | 6–10 cm² | MED |

---

# PART B — Containment and air-wash engineering

## 3.1 Why enclose: flow needed by each capture strategy

Pan 28 cm, surface 616 cm², perimeter 0.88 m [calc from the formulas named; MED unless tagged]:

| Strategy | Sizing rule | Flow needed |
|---|---|---|
| Canopy hood 15 cm above the pan (industrial-hygiene rule Q = 1.4 × perimeter × height × capture velocity, 0.25–0.5 m/s) | ACGIH | 46–92 L/s (98–196 CFM) |
| Same at 60 cm, a kitchen hood | ACGIH | 185–370 L/s (390–780 CFM) |
| Low canopy the same diameter as the pan, directly above it (Hemeon: Q = 4.7 D^2.33 Δt^0.42 in CFM, feet, °F) | ACGIH / Hemeon | 20–23 L/s (43–49 CFM) at 200–260 °C [LOW–MED on the coefficient]. [corrected by auditor: as I recall the manual, D in this formula is the hood diameter, taken as source diameter plus 1 ft. With a 0.58 m hood it asks for 113–128 L/s (240–272 CFM). The 20–23 L/s figure is the formula evaluated at the pan diameter, which no ACGIH design would use; it approximates the rising column, not a recommended hood flow] |
| Rim slot exhaust around an open tank, 50–150 CFM per ft² | ACGIH | 16–47 L/s |
| Push-pull air curtain across an open tank, 75 CFM per ft² of exhaust | ACGIH | about 23 L/s, plus the push jet [MED] |
| Air-curtain "wall" judged only by its ability to resist the stack pressure (deflection modulus 0.15–0.5, opening 6–15 cm) | Hayes and Stoecker | Curtain supply 2–8 L/s, but the exhaust side must swallow three to five times that after entrainment, and curtains typically spill 10–40% |
| The plume itself at rim height | Section 3.9 | 6–13 L/s electric, 10–23 L/s gas |
| **Sealed dome: vapour generated plus 0.5–1 m/s inward through 2–10 cm² of leaks** | This report | **1–3 L/s** |

The founder's instinct about the "wall of sucking air" is right: a curtain strong enough to resist the buoyancy is cheap, but it entrains fume on its inner face and spills it at the far side, so the exhaust must be 10–25 L/s and capture is still partial. That is AirHood territory for noise. The dome wins by a factor of 10–20 in airflow.

## 3.2 Containment criteria and the minimum dome under-pressure

**Industrial practice for openings in enclosures** [HIGH]: 0.25–0.5 m/s inward where the contaminant is released gently into still air, 0.5–1.0 m/s for hot or actively generated contaminants, 1–2.5 m/s only for violent release. Laboratory fume hoods run 0.4–0.5 m/s. Hospital isolation rooms hold a minimum of 2.5 Pa to guarantee flow direction through door gaps. For hot enclosures the additional rule is that the exhaust must exceed the volume of gas generated or expanded inside, and the inward velocity must beat the thermal draft at the highest opening.

**Thermal draft.** Hot gas inside is lighter, so pressure falls more slowly with height inside than outside. Across a height H:

- Δp_b = g H (ρ_ambient − ρ_inside); the equivalent velocity is v = √(2 Δp_b / ρ) ≈ √(2 g H ΔT / T).

| Dome rise | Gas inside | Dry | 15% steam | 30% steam | Equivalent velocity |
|---|---|---|---|---|---|
| 55 mm | 80 °C | 0.10 Pa | 0.13 Pa | 0.16 Pa | 0.41–0.52 m/s |
| 55 mm | 120 °C | 0.15 Pa | 0.18 Pa | 0.21 Pa | 0.51–0.59 m/s |
| 65 mm | 80 °C | 0.12 Pa | 0.15 Pa | 0.19 Pa | 0.45–0.57 m/s |
| 65 mm | 100 °C | 0.15 Pa | 0.19 Pa | 0.22 Pa | 0.51–0.61 m/s |
| 65 mm | 120 °C | 0.18 Pa | 0.22 Pa | 0.25 Pa | 0.56–0.65 m/s |

[HIGH, calc]. Measured from the pan floor (115 mm) the figures are 0.21–0.44 Pa.

**Which opening is critical.** With make-up entering at the ceiling, the under-pressure at the rim equals the under-pressure at the ceiling plus this buoyancy head. The highest opening is the one at risk, and that is the make-up inlet itself, where flow is inward by construction. The rim is safer by 0.1–0.25 Pa.

**Inward velocity bought by a given under-pressure** [HIGH, calc]:

| Dome under-pressure | Jet velocity in the gap | Mean velocity (discharge coefficient 0.62) |
|---|---|---|
| 0.5 Pa | 0.9 m/s | 0.6 m/s |
| 1 Pa | 1.3 m/s | 0.8 m/s |
| 2 Pa | 1.8 m/s | 1.1 m/s |
| 3 Pa | 2.3 m/s | 1.4 m/s |
| 5 Pa | 2.9 m/s | 1.8 m/s |
| 8 Pa | 3.7 m/s | 2.3 m/s |
| 15 Pa | 5.0 m/s | 3.1 m/s |

**Disturbances the margin must cover:** room draughts and hand movement 0.05–0.15 Pa; a person walking past about 0.6 Pa; burner exhaust streaming up past the rim at 1–2 m/s on gas, which lowers the static pressure outside the gap by up to about 1 Pa [MED]; the wash jet stagnating at the rim, 0.25–1.7 Pa depending on speed (section 3.7).

**Minimum specification: at least 2.5–3 Pa of dome under-pressure at the lowest fan speed** [MED]. That is 10–25 times the buoyancy head and matches isolation-room practice. Counter-flow inside a thin gap is impossible above a mean velocity of √(g′h): 0.04 m/s for a 0.75 mm gap and 0.1 m/s for a 5 mm pour spout [HIGH], so once the direction is inward it stays inward.

The provisional "−5 to −15 Pa" is therefore not a containment requirement. It is what a 3–4 mm wash slot produces. Section 3.3 shows why the lower half of that band is preferable.

## 3.3 Leak areas, discharge coefficients, make-up split and the fan-off case

### Discharge coefficients [HIGH]

| Opening | Cd |
|---|---|
| Sharp-edged orifice or slot | 0.60–0.62 (theory for a slot: π/(π+2) = 0.611) |
| Thick plate or short tube, length 2–3 diameters | 0.75–0.82 |
| Well-rounded inlet, radius at least 0.15–0.2 of the width | 0.95–0.98 |
| Re-entrant (pipe protruding into the reservoir) | 0.50–0.52 |
| Long narrow crack | Use the laminar gap formula below, not a Cd |

Thin gaps are viscous, not orifice-like: Δp = 12 μ L v / h² + K ρ v²/2, with L the flow length and K about 1.5 [HIGH].

### What a lid on a real pan leaks

Rim 280 mm inside diameter, circumference 0.88 m, contact land 5 mm, at 8 Pa [calc, HIGH for the formula, MED for the geometry]:

| Uniform gap | Velocity | Leak flow |
|---|---|---|
| 0.1 mm | 0.07 m/s | 0.006 L/s |
| 0.2 mm | 0.29 m/s | 0.05 L/s |
| 0.3 mm | 0.62 m/s | 0.17 L/s |
| 0.5 mm | 1.4 m/s | 0.62 L/s |
| 0.75 mm (the CFD default) | 2.1 m/s | 1.4 L/s |
| 1.0 mm | 2.4 m/s | 2.2 L/s |

Features: a cast-iron pour spout is roughly a 30 × 6 mm triangle, 0.9 cm², and passes about 0.2 L/s at 8 Pa; skillets usually have two. Handle rivets sit below the rim and do not affect the seal. An upswept handle root does: a universal lid that overhangs a smaller pan rests on the handle and tilts, opening a 2–3 mm crescent over a third of the circumference, about 4–5 cm². Thin carbon-steel and aluminium rims warp by 0.3–1 mm.

| Scenario | Equivalent leak area | Conf. |
|---|---|---|
| A. Soft silicone lip on a flat rim | 0.5 cm² | MED |
| B. Silicone lip, two small spouts or 0.2 mm waviness (design nominal) | 2 cm² | MED |
| C. Hard glass or steel edge directly on the rim, 0.5 mm mean gap | 4.4 cm² | MED |
| CFD default, 0.75 mm uniform | 6.6 cm² | — |
| D. Cast-iron spouts and lid tilted by the handle | 6–10 cm² | MED |

### Make-up split and dome under-pressure

The air-wash path is a set of losses in series, expressed as a coefficient K_aw on the slot-exit velocity head. My estimates [MED]: **as drawn K_aw ≈ 3.5–4.3** (inlet gap 0.6, turn into a 21 cm² annulus 0.6, sharp bend into a 13 cm² slot entry 1.7, friction 0.15, unrecovered radial diffusion 0.25, exit 1.0); **optimised K_aw ≈ 2.1** (30 cm² inlet, 31 cm² annulus, rounded bend, converging slot).

Recommended slot family, lip at r0 = 66 mm, K_aw = 2.1 [calc, MED]. Each cell: under-pressure / slot velocity U0 / share of make-up entering at the rim.

| Slot height | Rim leak | 3 std L/s | 5 std L/s | 7.5 std L/s |
|---|---|---|---|---|
| 3.0 mm | 2 cm² | 5.5 Pa / 2.1 m/s / 13% | 15.1 Pa / 3.5 m/s | 34 Pa / 5.2 m/s |
| 3.5 mm | 0.5 cm² | 5.0 Pa / 2.0 m/s / 3% | 13.8 Pa / 3.3 m/s | 31 Pa / 5.0 m/s |
| 3.5 mm | 2 cm² | 4.2 Pa / 1.8 m/s / 11% | 11.6 Pa / 3.1 m/s | 26 Pa / 4.6 m/s |
| 3.5 mm | 6.6 cm² | 2.6 Pa / 1.5 m/s / 30% | 7.2 Pa / 2.4 m/s | 16 Pa / 3.6 m/s |
| **4.0 mm** | **2 cm²** | **3.3 Pa / 1.6 m/s / 10%** | **9.1 Pa / 2.7 m/s** | **20.5 Pa / 4.1 m/s** |
| 4.0 mm | 6.6 cm² | 2.2 Pa / 1.3 m/s / 27% | 6.0 Pa / 2.2 m/s | 13.4 Pa / 3.3 m/s |
| 4.0 mm | 10 cm² | 1.7 Pa / 1.2 m/s / 36% | 4.6 Pa / 1.9 m/s | 10.3 Pa / 2.9 m/s |
| 5.0 mm | 2 cm² | 2.2 Pa / 1.3 m/s / 8% | 6.1 Pa / 2.2 m/s | 13.7 Pa / 3.3 m/s |
| 6.0 mm | 2 cm² | 1.6 Pa / 1.1 m/s / 7% | 4.3 Pa / 1.9 m/s | 9.8 Pa / 2.8 m/s |
| 6.0 mm | 10 cm² | 1.0 Pa / 0.9 m/s / 28% | 2.6 Pa / 1.5 m/s | 5.9 Pa / 2.2 m/s |

As drawn (K_aw 3.5, 4 mm at r0 = 64 mm, 2 cm² rim): 5.4 / 15.1 / 34 Pa.

[corrected by auditor: this is not the CFD default, although section 0.4 defines "as drawn" as the `phgeom.py` defaults, which include a 0.75 mm uniform rim lift (6.6 cm²). With that rim and K_aw of 3.5–4.3 the same formula gives **3.2–3.7 / 8.9–10.2 / 20–23 Pa**, a slot velocity of only 1.2 / 2.0 / 3.0–3.1 m/s and a third of the make-up entering at the rim. The system model gives 8.4 Pa at 5 L/s for this case. Check the CFD against about 9–10 Pa, not 15 Pa. With the top of the as-drawn K_aw range (4.3) and a 2 cm² rim the figures are 6.5 / 18 / 41 Pa.]

Reading the table:

- A 4 mm slot with a soft rim seal gives 3 / 9 / 20 Pa, which meets the 2.5–3 Pa floor at the lowest speed and spends about a tenth of the fan's pressure on make-up.
- With a badly seated lid (10 cm²) the lowest speed falls to 1.7 Pa and a third of the make-up enters at the rim. The lid still contains, but margin is thin; normal speed is fine.
- A 6 mm slot fails the floor at low speed and gives a weak jet. A 3 mm slot wastes 34 Pa at boost.
- **Rim-only make-up is not viable**: 5 std L/s through 6.6 cm² needs about 80 Pa, through 2 cm² about 900 Pa [calc, HIGH]. It would need 15–20 cm² of deliberate notches: the V1 hole pattern again, with five or six times the area.

### Burner exhaust drawn in through the rim (gas)

Mass flow through a leak scales with √(ρ Δp). Heat brought in, relative to 25 °C room air, with exhaust gas at 200–300 °C at the rim [calc, MED]:

| Rim leak | at 3 Pa | at 8.6 Pa | at 15 Pa |
|---|---|---|---|
| 0.5 cm² | 13–18 W | 21–31 W | 28–40 W |
| 2 cm² | 51–72 W | 86–122 W | 113–161 W |
| 4.4 cm² | 111–159 W | 188–269 W | 249–355 W |
| 6.6 cm² | 167–238 W | 282–403 W | 373–532 W |

Compare with about 205 W picked up from the pan at normal flow. On gas, a hard rim at high under-pressure can double the heat load. **A soft rim seal (at most 2 cm²) and a moderate under-pressure are thermal requirements on gas, not refinements.**

[corrected by auditor, two qualifications. (1) This recommendation collides with the seal's own survival. The gas arriving at the rim is 200–300 °C by this section's assumption, and nearer 300–500 °C at a high flame before it has mixed (2.6 kW × 60% into roughly 2–4 g/s of products and excess air). Food-grade silicone is good for about 200–230 °C continuous. A soft lip that is exposed to the flue gas on the outside of the rim will harden and crack on gas; it must sit inboard of the rim or behind a metal skirt, or the gas rating must accept a hard rim and the lower under-pressure. Resolve with the materials workstream (K09) before the seal is drawn. (2) The table uses the sharp-orifice law for every leak. For a tight seal the gap is viscous, and hot gas is both thinner and more viscous: a 0.3 mm × 5 mm gap at 8 Pa passes 0.195 g/s of 25 °C air but only 0.077 g/s of 250 °C gas, about 18 W. The 0.5 cm² row is therefore conservative; the rows for spouts and tilted lids stand.]

### Fan off: the air-wash path becomes a chimney

With the fan stopped, cold air enters at the rim and hot gas leaves through the air-wash annulus, unfiltered. For dome gas at 80–120 °C the stack flow is about 0.02 L/s with a tight rim (0.5 cm²), 0.07–0.09 L/s at 2 cm², 0.20–0.28 L/s at 6.6 cm² and 0.28–0.38 L/s at 10 cm² [calc, MED]. On top of that, all vapour generated (0.5 L/s at 0.3 g/s) and all thermal expansion leave the same way, because the annulus has far less resistance than the cartridge. A lid with a dead fan is roughly as leaky as an ordinary vented lid, and visibly smokier because nothing dilutes the dome. [corrected by auditor: the 0.02 L/s tight-rim figure is not a floor. Buoyancy also drives a two-way exchange through the top opening itself, hot gas out along the glass and room air in along the flange, of the order of 0.03 L/s for a 4 mm slot whatever the rim seal does [LOW]. Neither matters beside the displaced vapour. The thermal side of the same event, heat soak of the fan deck, cartridge and cell with the fan stopped on a hot pan, is treated in K09 section 16 and is the sizing case for the cell and the fan bearing; this section covers only the leak.]

Consequences: (a) a low-battery warning must leave enough charge for a full cook, at least 15–20 minutes at normal speed; (b) the run-on after cooking should continue until the exhaust has cooled, to purge the dome; (c) a thin-film backdraft flap on the make-up inlet that closes at zero flow is possible, opening at 1–2 Pa, but adds a part that must stay clean. I would not fit one in the first prototype.

## 3.4 Dome heat balance and exhaust temperature

A lumped balance: heat reaches the through-flow by convection from the exposed pan floor, the pan wall and the food, from steam at 100 °C, from the glass (which absorbs pan radiation and is cooled by the wash jet), and from the basket. Gas-side coefficient 15 W/m²K at 5 std L/s, scaling with flow to the power 0.6, floor 9 W/m²K.

| Case | 3 std L/s | 4 | 5 | 6 | 7.5 | 10 |
|---|---|---|---|---|---|---|
| Electric or induction, pan 230 °C, typical food cover | 67 °C / 150 W | 63 / 179 | **59 °C / 204 W** | 57 / 228 | 54 °C / 260 W | 51 / 308 |
| Electric or induction, pan 260 °C, little food | 75 °C / 180 W | 70 / 216 | 67 / 248 | 64 / 278 | 61 / 319 | 57 / 379 |
| Electric, gentle (200 °C, pan mostly covered) | 61 °C / 130 W | 57 / 153 | 54 / 174 | 52 / 193 | 50 / 219 | 47 / 258 |
| Gas, medium flame: make-up at 60 °C, 60 W of rim ingestion | 106 °C | 100 | 96 | 93 | 89 | 85 |
| Gas, high flame, tight rim: make-up at 100 °C | 128 °C | 125 | 123 | 121 | 119 | 117 |
| Gas, high flame, leaky rim: make-up at 100 °C, 150 W of rim ingestion | 153 °C | 145 | 139 | 135 | 131 | 126 |

Exhaust temperature / heat removed. [MED for electric, about ±10 K; LOW for gas.]

Three conclusions:

1. **On induction, at or below 70 °C holds at normal and boost for a 230–260 °C pan with room-temperature make-up. It does not hold at the lowest speed with a hot, nearly empty pan (75 °C in the table above), nor for this report's own 300 °C worst-case pan (74–78 °C at 5 std L/s, 84–90 °C at 3), nor when the make-up arrives 10–20 K warm (67–75 °C at 5 std L/s for the nominal case).** [corrected by auditor; the original sentence read "holds at all three speeds, with little margin at the lowest speed and a hot, empty pan", which the table contradicts. Reproduced with the same lumped model: gas-side coefficient ±33% moves the nominal 59 °C to 53–65 °C. K09 gets 74–97 °C at 3 L/s for a hard sear. Specify the hot side for 85 °C continuous and 100 °C excursions on electric and induction, as K09 does.]
2. **Exhaust temperature is insensitive to flow**: going from 5 to 7.5 std L/s buys only about 5 K, because the stronger wash jet strips more heat from the pan wall and glass. Flow is a weak actuator for temperature.
3. **On gas the make-up air temperature dominates and no fan speed fixes it.**

### Why the make-up air is hot on gas

A gas burner sends 55–68% of its heat around the pan as hot exhaust. That annular plume rises past the rim, clings to the outside of the dome and converges on the centre, which is where the module and its inlet sit. Estimated mixed-mean temperature rise of that plume at lid-top height, 10–20 cm above the burner [LOW–MED, calc from the plume correlations of section 3.9]:

| Burner input | Convective loss | Mean rise at lid top | Air temperature at the module |
|---|---|---|---|
| 1.2 kW (low-medium) | 0.56 kW | 20–52 K | 45–75 °C |
| 2.0 kW | 1.0 kW | 30–80 K | 55–105 °C |
| 2.6 kW | 1.3 kW | 36–96 K | 60–120 °C |
| 3.5 kW | 1.8 kW | 45–121 K | 70–145 °C |
| 4.4 kW (power burner, full) | 2.4 kW | 54–147 K | 80–170 °C |

The lower figure in each range is the more conservative-entrainment correlation; the truth for an annular plume wrapped round a lid is probably in the upper half near the glass and lower away from it. Everyday experience agrees: a stainless lid knob over a high gas flame is too hot to hold, and AirHood forbids its cordless unit on gas for this reason (report R02).

What this means:

- Cartridge, fan and housing on the hot side should be designed for **110–130 °C continuous on gas**, or the product must be rated "electric and induction only", which gives away the differentiator R02 identified. [corrected by auditor: 110–130 °C covers make-up air up to about 100 °C. The table just above allows 145–170 °C at the module on a 3.5–4.4 kW burner, for which the same heat balance returns about 155–190 °C at the cartridge at 5 std L/s. A gas rating therefore needs a stated flame limit ("flame under the pan base") backed by a thermal cut-out, or a hot side good for more than 130 °C. Few small brushless fans are rated above 70–85 °C ambient, so on gas the fan, not the plastic, is likely to set the limit.]
- A battery in the knob sits in the same air. A single 18650 with 5 mm of good insulation in 100 °C surroundings warms at roughly 2.5 K per minute and passes 60 °C in about a quarter of an hour [LOW, calc]. This is the battery workstream's decision, but the thermal environment is set here.
- Where the make-up is drawn from and where the exhaust is thrown both change this. A make-up inlet at the base of the module sits in the attached hot layer. An inlet high on the module, with the incoming air passing over the cell and electronics first, may be cooler and would cool them. An exhaust thrown outward low over the glass would push the rising plume away but can disturb the flames at the rim if it still has more than about 1 m/s there. None of this can be settled on paper.

**First experiment of the whole programme** (one evening, about $40 of thermocouples and a reader [LOW on price]): put any 28–30 cm lid with a dummy module on a pan over a gas burner and log air temperature at three candidate inlet positions (module base, mid-height, top of knob) and at the knob core, at low, medium and high flame, with a 10 and a 12 inch pan.

[corrected by auditor: a passive dummy measures the wrong flow field. The real module draws 3.5–9 g/s of air at the inlet and throws 4–9 L/s of exhaust outward, and the burner plume passing the rim is only about 3–6 g/s before it entrains, so the fan's own suction and exhaust jet will rearrange the plume around the module in either direction. Run the survey twice: passive, and with any small blower fitted to the dummy that draws about 5 L/s at the planned inlet position and blows it out at the planned outlet position. Add a radiant or coil electric hob with a pan smaller than the heated zone, and induction, so that the "25 °C make-up" assumption for electric is tested as well.]

### Glass and tray temperatures

- Glass inner surface with the wash jet: 58–81 °C for a 200–230 °C pan, up to 95 °C over a bare 260 °C pan. Without the wash, in 120 °C dome gas: 81–124 °C [MED, calc]. The wash therefore cools the glass by 25–30 K. That matters for a polycarbonate prototype dome (usable to about 115–125 °C) and it is still a burn hazard to touch, like any pot lid.
- On gas the rim of the glass is bathed in 150–300 °C exhaust while the centre is washed at 60–100 °C. That gradient is an argument for borosilicate or properly tempered glass; it rules out annealed soda-lime [MED].
- The solid basket tray faces the pan directly. Single-wall stainless, cooled on top by the mixed stream, settles at about 120–160 °C [LOW–MED]. That is below the smoke point of most fats, so collected grease will not re-smoke the way Ninja's shield does, but it will slowly bake on. The tray shields the cartridge well: radiant load on the cartridge face is under 2 W.

## 3.5 Moisture: dew point, filter humidity and exhaust fog

Room air 25 °C at 50% relative humidity (9.9 g/kg, dew point 14 °C). Vapour added = evaporation rate ÷ dry-air mass flow [HIGH, psychrometrics; inputs from 2.6].

| Make-up | Evaporation | Humidity ratio | Dew point | Relative humidity at a 60 °C cartridge | at 70 °C |
|---|---|---|---|---|---|
| 3 std L/s | 0.3 g/s | 95 g/kg | 52 °C | 67% | 43% |
| 3 | 1.0 | 294 | 71 °C | condensing | condensing |
| 5 | 0.1 | 27 | 30 °C | 21% | 13% |
| **5** | **0.3** | **61** | **44 °C** | **45%** | **29%** |
| 5 | 0.5 | 95 | 52 °C | 67% | 43% |
| 5 | 1.0 | 181 | 63 °C | condensing | 72% |
| 7.5 | 0.3 | 44 | 38 °C | 33% | 21% |
| 7.5 | 1.0 | 124 | 56 °C | 84% | 53% |
| 15 | 0.3 | 27 | 30 °C | 21% | 13% |

Findings:

1. **Searing keeps the cartridge at about 44–49% relative humidity at every speed.** [corrected by auditor. The original text read "Searing at normal speed keeps the cartridge dry (45% at 60 °C) ... so 3 std L/s with 0.3 g/s is at the edge". That came from the fixed "60 °C cartridge" column above. Evaluated at the exhaust temperature that section 3.4 predicts for each speed (67 / 59 / 54 °C), 0.3 g/s gives 49% at 3, 47% at 5 and 44% at 7.5 std L/s, and 48% even at 2 std L/s (75 °C): less flow means a higher dew point but also a hotter cartridge, and the two nearly cancel. The fixed-temperature column overstates the lowest speed and understates boost.] Activated carbon loses much of its capacity for light compounds above about 60–70% [MED]. That is reached at about 0.5 g/s (60–65% at any speed) and passed at 1 g/s (82–90%), not at 0.3 g/s. What distinguishes the lowest speed is its higher dew point (52 °C), its lower exhaust-fog threshold (0.35 g/s, finding 3) and its smaller steam-burst reserve, not the humidity at the carbon.
2. **Wet cooking saturates the exhaust at any feasible flow.** At 1 g/s the dew point is 56–71 °C. The lid is a searing and frying tool; it will not keep a simmering sauce from wetting its own filter. A humidity sensor on the clean side (a part costing a few dollars) would let the firmware warn or boost; a temperature sensor alone cannot see this.
3. **Visible "steam" from the exhaust.** Warm, wet exhaust fogs when it mixes with room air if the mixing line crosses saturation. The threshold is about 0.35 g/s at 3 std L/s (exhaust 67 °C), 0.48 g/s at 5 std L/s (60 °C) and 0.6–0.7 g/s at 7.5 std L/s (54–60 °C) [MED, calc]. Above that the user will see a white plume leaving the module and may read it as smoke escaping. It is water. The manual and the marketing should say so.
4. **The glass fogs only at the start.** A lid at room temperature is below the dome dew point of 44–52 °C. Absorbing 0.6–2 kW/m² of pan radiation, 4 mm glass warms 20–30 K in 1.5–7 minutes [MED, calc]. The wash film removes this problem near the centre immediately, because the air next to the glass there has the room's dew point of 14 °C, and reduces it at the rim, where the film is about half room air and its dew point is about 35 °C at normal speed (41 °C at the lowest, 30 °C at boost). This is the air-wash's clearest benefit.
5. **Cold start wets the cartridge slightly.** A cartridge of about 30 J/K warming through 25 K condenses about 0.3 g of water. Harmless if the media tolerates wetting.
6. **Sear quality.** At 5 std L/s the dome dew point is 44 °C against 14 °C in open air. A fridge-cold steak top will collect a film of the order of 0.05 mm of condensate in three minutes [LOW, calc], less than the surface moisture of meat straight from the pack. I do not expect a sealed-but-swept dome to "steam" a steak, but this is a taste question and must be tested side by side with open-pan cooking (R02 raised the same point).

## 3.6 Steam bursts

**How much.** The pan's stored heat above 100 °C can boil off, with no help from the burner: 81 g of water for a 3.5 kg cast-iron skillet, 42 g for carbon steel, 39 g for tri-ply stainless, 34 g for a non-stick aluminium pan [HIGH, calc; pan masses MED]. Heat flux in the first seconds of deglazing, as the surface passes through film and transition boiling, is 100–1,000 kW/m² on the wetted area. A realistic 60–120 mL deglaze therefore flashes 20–40 g in the first 5–10 s: **2–8 g/s for a few seconds**, then settles to 0.25–0.8 g/s. Wet food dropped into hot oil gives 0.5–2 g/s for 10–20 s [MED].

**How the dome copes** [calc, MED]. Steam volume is 1.7 L/s per g/s; dome free volume about 5 L.

| Burst | Steam volume | At 5 std L/s | At 7.5 std L/s |
|---|---|---|---|
| 1 g/s | 1.7 L/s | Contained; the make-up share of the 6.0 L/s the fan moves falls to 4.3 L/s and the under-pressure halves | Contained |
| 2 g/s | 3.4 L/s | Contained; make-up share falls to 2.6 L/s; under-pressure falls by about four-fifths | Contained |
| 5 g/s | 8.5 L/s | Dome goes positive by about 1–2 Pa; about 2.5 L/s puffs out through the rim and backwards through the wash path | Just contained; under-pressure near zero |
| 10 g/s | 17 L/s | Positive by about 22–36 Pa; most of the burst vents | Positive by about 12–19 Pa |

- Nothing dangerous happens. A 0.9 kg lid needs 143 Pa to lift [HIGH].
- What escapes is mostly steam, with the dome's fume diluted into it: a few percent of a cook's emission at most.
- Each burst pushes 100 °C saturated gas into a 60 °C cartridge and condenses 1–2 g of water in it. The media must tolerate that.
- Boosting on a fast temperature or humidity rise helps only up to about 5 g/s.

**Design position:** do not claim containment during deglazing. Either tell users to deglaze with the lid tilted in boost, or accept the puff. Put a fast temperature sensor in the fume inlet, upstream of the cartridge, to trigger boost; a sensor after the cartridge lags by 10–15 s.

## 3.7 The air-wash wall jet

### Theory in brief

A jet blown along a wall is a wall jet. Its peak velocity u_m sits close to the wall; its thickness is measured by y½, the distance from the wall at which the outer velocity has fallen to half the peak.

| Result | Value | Conf. | Source (recalled) |
|---|---|---|---|
| Laminar radial wall jet, far field | u_m ∝ r^(−3/2), thickness ∝ r^(5/4) | HIGH | Glauert, J. Fluid Mech. 1 (1956) |
| Turbulent radial wall jet | u_m ∝ r^(−1.1), y½ ∝ r^(0.9 to 1.0) | MED–HIGH | Bakke 1957; Poreh, Tsuei and Cermak 1967 |
| Growth rate, plane turbulent wall jet | dy½/dx = 0.073 | HIGH | Launder and Rodi 1981, 1983 |
| Growth rate, radial turbulent wall jet | dy½/dr ≈ 0.09 | MED | same |
| Effect of a concave wall | Streamwise (Görtler) vortices in the inner layer; outer-layer growth probably equal to or slower than the plane value. [corrected by auditor: the original entry read "Faster growth, roughly 0.11–0.15". Those figures are, as I recall them, for convex (Coanda) walls. On a concave wall the fast fluid lies at the larger radius, which by Rayleigh's criterion stabilises the outer shear layer that sets the growth rate and destabilises only the thin inner layer] | LOW until checked | Launder and Rodi 1983; Kobayashi and Fujisawa 1983 (both recalled, see VERIFY-NEXT 6) |
| Potential core of a slot jet | about 6 slot heights | MED | |
| Onset of transition in a laminar wall jet | Within about 10–30 slot heights at slot Reynolds numbers of a few hundred | MED | Bajura and Catalano 1975 |
| Skin friction at these Reynolds numbers | c_f ≈ 0.010–0.015 | MED | |
| Velocity-profile integrals (Verhoff profile) | ∫f dη = 1.098; ∫f² dη = 0.754 | HIGH | Computed numerically |

**The slot Reynolds number is fixed by flow and radius, not by slot height:** Re_b = U0 b / ν = Q / (2π r0 ν). At r0 = 64 mm it is 256 / 385 / 641 / 962 for 1.6 / 2.4 / 4.0 / 6.0 L/s through the slot, and about a quarter lower once the air warms to 80 °C [HIGH, calc]. Classical turbulent wall-jet data are for Reynolds numbers above about 5,000. **The PanHalo wash jet is transitional**: probably laminar for the first 40–80 mm and breaking down after. Laminar means less mixing, which is good for the film; it also means the turbulent estimates below are conservative on dilution, and that a standard turbulence model will over-mix in CFD. [corrected by auditor: "conservative" is likely for the first part of the path and not guaranteed for the rest. A transitional wall jet rolls up into discrete vortices in its outer layer; these pair, and can lift the inner layer off the wall before breakdown (Bajura and Catalano 1975; Gogineni and Shih 1997, both as recalled). Over that stretch the local entrainment can match or exceed the fully turbulent value. The dome is also not quiescent: the pan plume and the jet-driven circulation feed disturbances into the jet from the start. Treat the laminar and turbulent results as brackets to be settled by the fog test, not as best and worst case. The Reynolds numbers quoted are for 25 °C and r0 = 64 mm; at the actual slot flows of 2.7 / 4.5 / 6.7 L/s and r0 = 66 mm they are about 420 / 700 / 1,050.]

### Integral model for the dome

Momentum is conserved along the glass apart from wall friction; thickness grows at 0.09 per unit path after a six-slot-height core. The path from a lip at r0 = 64 mm to the rim of the as-drawn dome is 111 mm (109 mm from 66 mm; 104 mm for a 55 mm rise).

Development along the glass, 4 mm slot, 4.0 L/s through the slot, U0 = 2.49 m/s [MED, calc]:

| Path from lip | Radius | Peak velocity | y½ | Flow carried ÷ slot flow | Room-air fraction at the glass |
|---|---|---|---|---|---|
| 0 mm | 64 mm | 2.49 m/s | — | 1.0 | 1.00 |
| 19 mm | 83 mm | 2.49 | 4.0 mm | 1.4 | about 1.00 |
| 29 mm | 92 mm | 2.29 | 4.1 mm | 1.5 | 0.93 |
| 38 mm | 101 mm | 1.97 | 5.0 mm | 1.7 | 0.81 |
| 57 mm | 117 mm | 1.56 | 6.7 mm | 2.1 | 0.66 |
| 76 mm | 129 mm | 1.32 | 8.4 mm | 2.5 | 0.57 |
| 93 mm | 137 mm | 1.16 | 10.0 mm | 2.7 | 0.51 |
| 111 mm (rim) | 140 mm | 1.06 | 11.5 mm | 3.0 | 0.47 |

At the rim, for other slots and flows (r0 = 64 mm):

| Slot | Slot flow | U0 | Peak velocity at rim | Room-air fraction at the glass at the rim | Richardson number at rim |
|---|---|---|---|---|---|
| 3 mm | 2.4 L/s | 2.0 m/s | 0.73 m/s | 0.41 | 0.017 |
| 3 mm | 4.0 | 3.3 | 1.22 | 0.41 | 0.006 |
| 4 mm | 2.4 | 1.5 | 0.64 | 0.47 | 0.027 |
| 4 mm | 4.0 | 2.5 | 1.06 | 0.47 | 0.010 |
| 4 mm | 6.0 | 3.7 | 1.59 | 0.47 | 0.004 |
| 5 mm | 2.4 | 1.2 | 0.57 | 0.52 | 0.037 |
| 6 mm | 2.4 | 1.0 | 0.52 | 0.57 | 0.048 |
| 6 mm | 4.0 | 1.7 | 0.87 | 0.57 | 0.017 |

Rules of thumb that fall out [MED]: the jet reaches the rim at **0.37–0.52 of its slot velocity**, **11–12 mm thick**, carrying **2.5–3.4 times its original flow**. Raising the growth rate to 0.12–0.15 lowers rim velocity to 0.36–0.39 U0 and the film fraction to about 0.4; lowering it to 0.06 raises them to 0.48 U0 and 0.54. [corrected by auditor: the original attributed 0.12–0.15 to the concave wall. Keep it as a pessimistic sensitivity for early transition and outside disturbance; the concave wall itself more probably pushes the other way (see the corrected table row).]

### Will the cold jet stay on the glass?

The wash air is cold and dense under a hot ceiling, which on a flat ceiling makes it want to fall away.

- **Local Richardson number** Ri = g′ y½ / u_m² compares that tendency with the jet's inertia. At the rim it is 0.003–0.010 at normal and boost and 0.02–0.05 at the lowest speed. Detachment needs something of the order of 0.05–0.2 [LOW].
- **Ventilation-engineering separation distance** for cold jets on flat ceilings (Grimitlyn-type, x_s ∝ √A0 / √Ar0; coefficients recalled [LOW]) gives 100 / 167 / 250 mm for a 4 mm slot at 2.4 / 4.0 / 6.0 L/s and 74 / 123 / 185 mm for a 6 mm slot, against a path of 111 mm.
- **The dome helps.** Seen from inside, the glass is concave: the wall curves into the jet's path and turns it. That is confinement, not Coanda attachment, which is about convex surfaces. The jet's centripetal acceleration u_m²/R on the 57–84 mm radius of the dome is 12–40 m/s² at 1–1.5 m/s and 3–4 m/s² even at 0.5 m/s, against a reduced gravity of about 2 m/s² [HIGH, calc]. Above about 0.4 m/s the jet cannot leave the curved glass.

**Design rule:** slot Archimedes number Ar_b = g′ b / U0² at or below about 0.004 at the lowest speed, i.e. U0 ≥ 1.4 m/s for a 4 mm slot and 1.7 m/s for 6 mm [LOW–MED]. A 3.5–4 mm slot meets it at 3 std L/s; a 6 mm slot does not (table in 3.3). **Thin slots are more robust than thick ones at the same flow.** [corrected by auditor: true for a rim leak of 2 cm² or less. With the 6.6 cm² rim a 4 mm slot gives 1.3 m/s at 3 std L/s and fails the rule; 3.5 mm gives 1.45 m/s and just passes. The rule is a velocity, so the slot height has to follow whichever flow ends up as "normal": about 3 mm if normal is 3–4 std L/s (2.1 m/s and 5.5 Pa at 3 std L/s), 4 mm if it is 5. The 0.004 threshold itself is calibrated only against a recalled separation formula and stays LOW.]

The price of the concave wall is instability: Görtler number of order 10 against a critical value below 1 [MED]. Expect the film to break into radial streaks, and expect dirty streaks downstream of every spacer in the slot. Keep spacers out of the slot; put them in the annulus where the air is slow.

### What the wash can and cannot keep off the glass

| Threat | Protection | Why |
|---|---|---|
| Fog (water condensing on cool glass) | Good everywhere after the first minute or two; immediate in the inner third | Film dew point 14 °C near the lip, about 30–41 °C at the rim, against 38–52 °C in the dome |
| Smoke film (sub-micron particles, vapour condensing) | Near-complete for the first 27–31 mm (to r ≈ 95 mm); about 70% at mid-path; about half at the rim | Deposition scales with the fume fraction at the wall |
| Fine grease aerosol, below about 10 µm | Mostly swept along | Stopping distance below 0.5 mm against a 5–11 mm film |
| Droplets of 30 µm | Marginal | Stopping distance about 4 mm at 2 m/s |
| Splatter above 50–100 µm | **None** | Stopping distance 12–50 mm and more |

So: **yes, a 3–5 L/s wash through a 3.5–4 mm slot at r = 64–68 mm will keep the dome see-through out to the rim. No, it will not keep it spotless.** After a bacon cook the glass will be clear of haze and dotted with splatter, mostly over the outer half. The dome must be quick to wipe and dishwasher-safe, and claims should say "fog-free" or "stays clear to see through".

[corrected by auditor, two qualifications to the table above. (1) The wash makes the glass a colder surface (58–81 °C against 81–124 °C without it, section 3.4), and a cold surface collects more of what does reach it. In the outer half, where the film is half dome gas, thermophoresis alone drives sub-micron smoke toward the glass at about 0.26 mm/s for a 40 K difference across a 5 mm layer, which is 4 mg/m² per 10-minute cook at 28 mg/m³ and 43 mg/m² at 278 mg/m³ before the film factor [LOW]; semi-volatile grease vapour (section 2.4) condenses on the same surface at a rate of the same order [LOW]. Expect a slow greasy film over the outer half that builds over several cooks, not a deposit-free glass. (2) In steady searing the glass does not fog with or without the film, because the through-flow already holds the dew point at 38–52 °C. What the film itself buys is the first minutes after a cold start near the centre, roughly half the smoke film, and a cooler dome. That is worth having, but it should be weighed against what the annulus, flange and 104–110 mm glass hole cost in size, parts and cleaning. Build the prototype so the slot can be blocked and the make-up taken through 15–20 cm² of rim notches instead, and compare view, exhaust temperature and noise on induction before the module is committed to the air-wash layout. On gas, rim make-up is ruled out by section 3.3 and the comparison is moot.]

### Risk of short-circuit from the slot to the fume band

The band, 20–35 mm below the slot, is a ring sink. At the flange lip, about 42 mm from the middle of the band, the sink-induced velocity is 0.16–0.32 m/s at normal flow [calc, MED], against a jet of 1.6–4.1 m/s. In dynamic pressure the sink is about 0.01–0.05 Pa against 1.5–10 Pa. The sink cannot bend the jet back.

- **With a flange that turns the wash radially and a lip beyond the band radius, direct short-circuit is not credible** above about 1.5 m/s.
- **Without a flange it is certain**: an annular jet running down the basket wall would flow straight into the band 30 mm below. The flange is essential. It should overhang the band by at least 15–20 mm and end in a sharp lip.
- All wash air does reach the band eventually, after running the glass, the pan wall and the food surface, about 0.35 m and 0.3–0.5 s, mixed with two to three times its volume of dome gas. The jet drives a single ring-shaped circulation: outward under the glass, down at the rim, inward over the food, up at the centre. That is the same sense as natural convection over a pan that is hottest in the middle, so the two reinforce each other.
- If some wash air did short-circuit, containment would not suffer, because containment depends on the under-pressure. The dome gas would simply run hotter and wetter.
- The flange has a second use. Because the band can hide in its shadow, the basket can be much shallower than 50 mm (section 6, item 8).

The jet's stagnation pressure where it meets the rim is 0.25 / 0.7 / 1.6 Pa at the three speeds, always about 8% of the dome under-pressure that drives it [calc, MED]. It cannot blow fume out through the rim.

### Precedents

| Precedent | Numbers | Lesson |
|---|---|---|
| Wood-stove glass air-wash | Slot 3–6 mm across the top of the door; driven by 10–25 Pa of chimney draught (12 Pa is the European test draught [HIGH]). A 6–8 kW stove burns 2.0–2.6 kg/h and draws 6–8 L/s of air, of which half to two-thirds goes through the air-wash: 3–6 L/s through 16–18 cm² at 1.8–3.6 m/s [MED, calc] | Close to PanHalo's operating point in flow, slot, velocity and pressure, over 250–350 mm of glass. It works at full burn and fails (glass blackens from the far edge inward) when the air is turned down to a third. Keep velocity up; expect the far edge to go first. [corrected by auditor: a partial analogy only. Stove air-wash air is preheated and the glass runs at several hundred degrees, hot enough to burn deposits off; blackening at turn-down is as much a cold-glass effect as a weak-film effect. PanHalo's glass at 60–80 °C cannot self-clean. The precedent supports the flow and slot scale, not a deposit-free result] |
| Microwave-oven door | Magnetron cooling air is routed across the inside of the door to stop fogging [MED] | Fog control by a dry air film is established consumer-appliance practice |
| Car windscreen demist | Slot jets of 3–5 m/s hold over 0.5–1 m [LOW] | Films persist tens of slot heights when the velocity is there |
| Air curtains | Deflection modulus 0.15–0.5 to hold against stack pressure [MED] | See 3.1: they seal against pressure but leak by entrainment |
| Film cooling of combustor walls | Wall protected for about 10 slot heights, then decays roughly as distance^(−0.8) [MED] | Same shape as the film table above |

### Slot design rules

1. Lip radius 64–68 mm, hidden under the module's footprint. Path to the rim about 105–110 mm, or 26–31 slot heights.
2. Exit height 3.5–4 mm. Make it adjustable with 3, 4 and 5 mm shims in the prototype.
3. The glass itself is the top wall of the slot, so there is no lip step. Set the height with three bumps registered on the glass, placed upstream of the slot.
4. Round the inner corner where the flow turns under the glass edge, radius at least 2.5–3 mm; the silicone grommet on the glass hole can provide it. As drawn the corner is sharp, the flow separates on the glass side and the slot is only three heights long, too short to recover.
5. Converge the slot by 15–25% in area from entry to lip, e.g. 5.5 mm at r = 55 mm to 4 mm at r = 66 mm, and give it at least 12 mm of length.
6. Annulus at least 30 cm² (hole radius 55 mm, basket 45 mm); inlet at least 30 cm². Keep the velocity upstream of the slot under half the slot velocity so the jet is even all round.
7. Because the slot is fed from a plenum, local velocity is set by the pressure and stays uniform even if glass tolerances make the height vary; only local flow varies.

## 3.8 Flow regime inside the dome and guidance for CFD

| Check | Value | Meaning |
|---|---|---|
| Buoyant velocity scale √(gβΔT H), H = 115 mm, ΔT = 100–130 K | 0.52–0.58 m/s | Same order as the jet-driven velocities at the rim (0.7–1.8 m/s) |
| Grashof number | 4–5 × 10⁶ (Rayleigh 3 × 10⁶) | Unsteady, transitional natural convection |
| Gr/Re² at circulation speeds of 0.3 / 0.6 / 1.0 m/s | 3–4 / 0.7–0.9 / 0.3 | Buoyancy-dominated at the lowest speed, mixed at normal, forced at boost |
| Slot Reynolds number | 350–950 | Transitional wall jet |
| Reynolds number in the band holes (3 mm, 1.8–3.6 m/s) | 280–570 | Laminar jets |
| Dome turnover | 8–19 L/s circulating in about 5 L | Mixing time about 0.3–0.6 s; treat the dome as well mixed apart from the wall film |

[HIGH for the arithmetic, MED for the interpretation.]

For the CFD workstream:

- Run the wash jet laminar and with a transition-capable model, and compare; a fully turbulent k-ω or k-ε run is the pessimistic bound for film quality and the optimistic bound for mixing.
- Run unsteady. A steady axisymmetric solution of this flow is indicative only.
- Include buoyancy with variable density, surface radiation, and water vapour as a species (it changes density by up to 13% at 0.3 g/s).
- Model the rim as a viscous gap or a set of discrete leaks, not a 0.75 mm uniform orifice; that default passes 1.4 L/s at 8 Pa and over-states rim make-up for a silicone seal.
- Add the three cases that decide the design: fan off, a 5 g/s burst, and make-up at 100 °C.
- Validate against fog-and-laser-sheet video and a dome pressure tap before trusting any contour plot.

## 3.9 Thermal plume, open-lid behaviour and why mesh lids fail

### Equations

- **Buoyancy flux** of a heat source: B = g Q_c / (ρ c_p T) = 2.76 × 10⁻⁵ m⁴/s³ per watt of convective heat at 25 °C [HIGH]. Steam is buoyant too: 0.3 g/s is worth 91 W and 1 g/s is worth 304 W of sensible heat [HIGH, calc].
- **Morton–Taylor–Turner point-source plume:** Q = C B^(1/3) z^(5/3), C = (6α/5)(9α/10)^(1/3) π^(2/3) = 0.115 / 0.164 / 0.198 for an entrainment coefficient α of 0.10 / 0.13 / 0.15 [HIGH].
- **Ventilation form** (Skistad; German kitchen-ventilation guideline VDI 2052): Q [m³/s] = 0.005 Q_c[W]^(1/3) (z + 1.7 D)^(5/3) [MED for the 1.7 D virtual origin; some texts use about 1.3 D or 1.5–2.3 D]. The 0.005 is the same as C = 0.165 [HIGH, calc].
- **Heskestad fire-plume form** [HIGH]: ṁ [kg/s] = 0.071 Q_c[kW]^(1/3) (z − z0)^(5/3) [1 + 0.026 Q_c^(2/3) (z − z0)^(−5/3)], z0 = −1.02 D + 0.083 Q^(2/5); centreline rise ΔT0 = 25 Q_c^(2/3) (z − z0)^(−5/3) K and velocity u0 = 1.03 Q_c^(1/3) (z − z0)^(−1/3) m/s. Equivalent to C = 0.198.
- Within one pan diameter of the source none of these is exact; treat the spread between them as the uncertainty.

### Convective power of an open pan

- Natural convection from the bare pan surface: h ≈ 9–10 W/m²K, i.e. 86 / 119 / 140 / 167 W at 180 / 230 / 260 / 300 °C for 28 cm [MED, calc].
- Pan wall about 50 W; steam equivalent 30–150 W.
- **Electric or induction with food: 200–350 W; design 250 W nominal, 400 W worst** [MED].
- **Gas: add (1 − efficiency) × about 0.85 of the burner input: 1.0 kW at a 2.0 kW flame, 1.3 kW at 2.6 kW, 2.4 kW at 4.4 kW** [MED].

### Plume flow above a 28 cm pan (L/s)

| Convective power | Correlation | z = 5 cm | 10 cm | 20 cm | 30 cm |
|---|---|---|---|---|---|
| 250 W (electric, nominal) | Ventilation form, 1.7 D | 10.8 | 12.6 | 16.4 | 20.6 |
| | Ventilation form, 1.26 D | 6.9 | 8.4 | 11.7 | 15.5 |
| | Heskestad | 5.8 | 7.3 | 10.6 | 14.5 |
| 400 W (electric, worst) | Ventilation form, 1.7 D | 12.6 | 14.7 | 19.2 | 24.1 |
| | Heskestad | 7.0 | 8.6 | 12.5 | 17.0 |
| 1,000 W (gas, 2 kW flame) | Ventilation form, 1.7 D | 17.1 | 19.9 | 26.0 | 32.8 |
| | Heskestad | 10.4 | 12.6 | 17.5 | 23.4 |
| 1,500 W | Ventilation form, 1.7 D | 19.6 | 22.8 | 29.8 | 37.5 |
| | Heskestad | 12.8 | 15.2 | 20.7 | 27.3 |
| 2,500 W (gas, power burner) | Ventilation form, 1.7 D | 23.3 | 27.1 | 35.3 | 44.5 |
| | Heskestad | 17.3 | 19.9 | 26.2 | 33.7 |

[MED; near-field ±50%.] For a 30 cm pan add about 10%. Mean temperature rise of the plume = Q_c / (ρ c_p Q): 19–41 K at 5 cm for 250 W, 49–110 K for 1 kW. Centreline velocity from the Heskestad form at 10 cm: 0.9 m/s at 250 W, 1.5 m/s at 1 kW, 2.2 m/s at 2.5 kW [LOW so close to the source; I would expect 0.3–0.6 m/s over an electric pan].

Check against Hemeon's low-canopy formula: it gives 20–23 L/s for a hood the diameter of the pan directly above a 200–260 °C surface, the same range as the 1.7 D ventilation form at 20–30 cm. [corrected by auditor: this is not an independent confirmation. The formula is meant for a hood 1 ft larger than the source, where it asks for 113–128 L/s (section 3.1). Using it at the pan diameter gives a number in the plume range by construction, not by agreement between two methods. The spread between the ventilation form and the Heskestad form in the table above remains the honest measure of uncertainty.]

### Why open mesh lids fail

A mesh screen passes the whole plume: 6–13 L/s on electric and 10–23 L/s on gas at rim height, spread over the full 28–38 cm. A fan in the handle draws 3–7 L/s through an opening about 100 mm across. Two things go wrong:

- **Flow:** the fan takes at most a quarter to a half of what rises.
- **Reach:** suction from an opening dies within one opening-width. For 5 L/s into a 100 mm opening the induced velocity is 0.64 m/s at the face, 0.15 m/s at 50 mm and 0.05 m/s at 100 mm (DallaValle's formula v = Q / (10x² + A)) [HIGH], against plume velocities of 0.3–1 m/s. The outer two-thirds of the mesh is beyond reach.

Expect an open mesh lid to capture roughly the central 10–30% of the plume [LOW]. This is the physical basis for the difference from Oilvent.

### Lid tilted to flip food: a boost mode worth building

When the lid is tilted or lifted but still over the pan, the dome is a small canopy hood. Hot gas fills it down to its lowest free edge and spills unless the fan removes at least what the plume delivers.

Tilt about the far rim, near edge lifted by h. Open area = π R h [HIGH, calc]:

| Lift of near edge | Open area | Velocity needed to stop outflow at the top of the opening, √(g′h) | Mean inflow at 7.5 std L/s |
|---|---|---|---|
| 20 mm | 88 cm² | 0.19 m/s | 0.85 m/s |
| 30 mm | 132 cm² | 0.23 m/s | 0.57 m/s |
| 40 mm | 176 cm² | 0.26 m/s | 0.43 m/s |
| 60 mm | 264 cm² | 0.32 m/s | 0.28 m/s |
| 80 mm | 352 cm² | 0.37 m/s | 0.21 m/s |

- Up to about 40 mm of lift, boost keeps the mean inflow at 0.4–0.6 m/s, above the buoyant outflow speed and inside the 0.25–0.5 m/s range used for enclosure openings. Beyond 60 mm it does not.
- The plume arriving at the spill edge, 8–10 cm above the pan floor, is 7–15 L/s on electric against 8.7 actual L/s of extraction.
- **Estimate: 50–90% capture at a 30–40 mm tilt on electric or induction, falling to about half when the lid is held flat 10–15 cm above the pan, and nothing once it is moved aside** [LOW]. On gas the burner plume rises mostly outside the dome footprint, so capture of food fume is similar, with more hot gas drawn in.
- In tilt, all the make-up comes through the big opening and the wash jet stops. That does not matter for a few seconds.

Implementation: a foot or hook on the rim that lets the lid rest tilted on the pan edge, a tilt switch or accelerometer to trigger boost, and a spatula-sized opening. This turns the worst moment of the cook, the flip, from 0% into roughly two-thirds captured. It is cheap, and Oilvent's "standing hood" mode cannot match it because that device is never above the plume.

## 3.10 Pressure-loss formulas and the system curve

### Formulas

| Element | Formula | Conf. |
|---|---|---|
| Orifice or slot | Δp = (ρ/2) (Q / (Cd A))² | HIGH |
| Thin perforated plate, open fraction σ, loss on approach velocity | ζ = [0.707 (1 − σ)^0.375 + 1 − σ]² / σ²: 52.6 / 19.3 / 8.8 / 4.4 / 2.3 at σ = 0.2 / 0.3 / 0.4 / 0.5 / 0.6 | MED–HIGH (Idelchik) |
| Woven wire screen, open fraction β, wire d | K = 6.5 [(1 − β)/β²] (U d / (β ν))^(−1/3), valid for wire Reynolds numbers of about 60–600; under-predicts below | MED (Wieghardt) |
| Sudden contraction | K = 0.5 (1 − A2/A1) on the downstream velocity; 0.05–0.1 with a bell-mouth | HIGH |
| Sudden expansion | K = (1 − A1/A2)² on the upstream velocity; a free exit loses one full velocity head | HIGH |
| 90° bend | Sharp 1.1–1.3; rounded inner corner, radius ≥ 0.75 width, 0.3–0.5; with area change, refer to the faster side | MED–HIGH |
| Slot or annulus friction | f L / D_h with D_h = 2 × gap; laminar f = 96 / Re; turbulent f ≈ 0.316 / Re^0.25 | HIGH |
| Packed granular bed (Ergun) | Δp/L = 150 μ (1 − ε)² v / (ε³ d²) + 1.75 ρ (1 − ε) v² / (ε³ d) | HIGH |
| Fibrous or pleated media | Δp ∝ μ × media face velocity, plus pleat-channel losses rising as velocity² | HIGH |
| Wire-mesh pad flooding (re-entrainment of collected liquid) | v_max = 0.107 √((ρ_liquid − ρ_gas)/ρ_gas) m/s = 3.1–3.3 m/s for oil in hot air | HIGH for the form; MED for 0.107; [corrected by auditor] LOW for applicability here: the constant is for knitted pads in vertical up-flow carrying a draining liquid load. In PanHalo the flow is horizontal through a vertical woven screen and the oil load is milligrams per minute, so flooding in this sense does not occur. Any re-entrainment would come from congealed grease bridging the 0.87 mm apertures and shedding, which this formula does not describe |
| Temperature correction at fixed mass flow | Inertial losses ∝ 1/ρ, i.e. ∝ T; viscous losses ∝ μ/ρ, i.e. about T^1.7. From 25 to 70 °C: +15% and +29% | HIGH |
| Fan at fixed speed in hot air | Pressure ∝ ρ: −13% at 70 °C, −24% at 120 °C | HIGH |

**Ergun worked for carbon beds at 60 °C** (bed porosity 0.40, bulk density 0.5 g/cm³) at 3.8 / 6.0 / 8.8 actual L/s [HIGH for the formula; a real bed varies ±30%]:

| Bed | Pressure drop | Contact time | Carbon mass |
|---|---|---|---|
| 55 cm² face × 10 mm, 3 mm pellets | 41 / 89 / 178 Pa | 14 / 9 / 6 ms | 27 g |
| 55 cm² × 8 mm, 3.4 mm pellets | 28 / 61 / 123 Pa | 12 / 7 / 5 ms | 22 g |
| 60 cm² × 8 mm, 2 mm granules | 49 / 103 / 199 Pa | 13 / 8 / 5.5 ms | 24 g |
| 100 cm² × 8 mm, 3 mm pellets | 12 / 26 / 49 Pa | 21 / 13 / 9 ms | 40 g |
| 150 cm² × 8 mm, 2 mm granules | 13 / 25 / 44 Pa | 32 / 20 / 14 ms | 60 g |
| 250 cm² × 6 mm, 1.5 mm granules | 8 / 15 / 24 Pa | 40 / 25 / 17 ms | 75 g |

A granular bed across the 84 mm cartridge face (55 cm²) costs 60–100 Pa at normal flow for under 10 ms of contact. For the same bed depth and pellet size, doubling the face area cuts the pressure to about a third and doubles the contact time; tripling it cuts the pressure to about a sixth and triples the contact time (8 mm of 3 mm pellets at 6 L/s: 72 Pa and 7 ms at 55 cm², 22 Pa and 15 ms at 110 cm², 12 Pa and 22 ms at 165 cm²). **Carbon face area, not carbon depth, is what the cartridge needs.** [corrected by auditor: face area fixes pressure, but contact times of 5–25 ms are well below the roughly 0.05–0.1 s usual for odour carbon, so single-pass removal of light aldehydes will be low whatever the face area [MED]. Capacity also matters: 22–40 g of carbon at an assumed 5–15% working capacity for heavy organics (less when hot and humid) holds 1–6 g, i.e. 20–100 nominal cooks or 2–12 worst-case cooks at the section 2.5 loads [LOW]. This sets the replacement interval and belongs in the filter workstream's brief.]

### System curve of the provisional architecture

Assumptions: 0.3 g/s vapour; exhaust temperatures from 3.4; rim leak 2 cm²; grease mesh taken as three layers of 20-mesh across the band; cartridge treated as a budget of 50, 70 or 110 Pa clean at 5 std L/s, split 65% viscous and 35% inertial; fan eye 45 mm; exhaust outlet 20 cm² as drawn, 32 cm² optimised. Pressures in Pa at 3 / 5 / 7.5 std L/s.

| Element | As drawn | Optimised |
|---|---|---|
| Actual flow at cartridge and fan | 3.9 / 6.0 / 8.7 L/s | same |
| Make-up path = dome under-pressure | 5.4 / 15.1 / 34.0 | 3.1 / 8.6 / 19.4 |
| Perforated band | 3.8 / 9.4 / 19.8 | 0.7 / 1.8 / 3.9 |
| Velocity in band holes | 2.3 / 3.6 / 5.1 m/s | 1.2 / 1.8 / 2.6 m/s |
| Grease mesh | 6.0 / 12.6 / 23.3 | 2.7 / 5.8 / 10.6 |
| Turn into cartridge face | 0.3 / 0.6 / 1.3 | same |
| Cartridge, clean (70 Pa budget) | 39.8 / 70.0 / 116.3 | same |
| Fan inlet contraction | 0.9 / 2.3 / 4.8 | same |
| Exhaust plenum and outlet | 2.9 / 7.2 / 15.2 | 1.2 / 2.8 / 6.0 |
| **Total, clean** | **59 / 117 / 215** | **49 / 92 / 162** |
| Total with a 50 Pa cartridge | 48 / 97 / 181 | 37 / 72 / 129 |
| Total with a 110 Pa cartridge | 82 / 157 / 281 | 71 / 132 / 229 |
| Total, loaded (viscous part of the 70 Pa cartridge doubled) | about 89 / 162 / 280 | 79 / 137 / 227 |
| Air power, clean to loaded (optimised) | — | 0.19–0.31 / 0.55–0.83 / 1.4–2.0 W |
| On gas, medium flame, optimised, 70 Pa cartridge | — | 57 / 106 / 186 |

[MED; the cartridge is a budget, not a prediction. The mesh term may be 20–40% low because wire Reynolds numbers are below the correlation's range.]

Reading it:

1. **The cartridge is 72–82% of the total in the optimised layout** (54–67% as drawn). Everything else, well designed, is about 22 Pa at normal flow.
2. **The as-drawn peripherals waste about 25 Pa at normal and 53 Pa at boost** compared with the optimised ones, mostly in the sharp slot entry, the small band and the small exhaust outlet.
3. **Band velocity as drawn at boost (2.0 m/s on gross area) is at about two-thirds of the mesh flooding velocity**, close enough that collected grease may be dragged off the mesh toward the cartridge. The 24 mm band has comfortable margin. [corrected by auditor: the flooding constant does not apply to a vertical woven screen carrying milligrams per minute (see the formula table), so this is not evidence of a grease-carryover risk. The as-drawn band is still too small, but on pressure-drop and hole-velocity grounds, not flooding. Carry-over by shedding of congealed grease must be checked by weighing mesh and cartridge after repeated cooks.]
4. **Hot operation costs about 15% more pressure on gas** for the same mass flow while the fan delivers 13–24% less. Size the fan hot.

### Fan duty and what it implies

| Speed | Actual flow | Pressure, clean to loaded | Air power | Electrical at 20–30% wire-to-air |
|---|---|---|---|---|
| Low | 3.9 L/s (8.2 CFM) | 49–79 Pa | 0.2–0.3 W | 0.6–1.6 W |
| Normal | 6.0 L/s (12.8 CFM) | 92–137 Pa | 0.55–0.83 W | 1.8–4.2 W |
| Boost | 8.7 L/s (18.4 CFM) | 162–227 Pa | 1.4–2.0 W | 4.7–9.9 W |

- This agrees with the provisional 2–5 W normal and about 8 W boost **only if the fan is 20–30% efficient wire-to-air**. The V1 blower's best possible point is about 0.26 W of air power for 3 W in, under 10% [MED, from its advertised 18.5 CFM and 121 Pa]. A blower of that class would need 6–9 W at normal.
- **The V1 blower cannot do this duty at all**: its shut-off pressure of 121 Pa is below the normal loaded point.
- A backward-curved wheel needs a tip speed of 15–18 m/s for 100 Pa and 22–29 m/s for 200–260 Pa (static pressure coefficient 0.6–0.8): 3,500–4,500 rpm at normal and 4,900–7,300 rpm at boost for 75–85 mm [MED, calc].
- For the prototype, a 97 × 33 mm class 12 V blower run on reduced duty is the safe off-the-shelf choice; 75 × 30 mm blowers generally run out of pressure near 6 L/s [LOW: recalled catalogue behaviour, no part number verified].

### Acoustic implication (hand-off to the acoustics workstream)

Fan sound power follows L_W ≈ L_s + 10 log Q + 20 log Δp (Q in m³/s, Δp in Pa) [HIGH for the scaling]. With a specific level L_s of 38–42 dB(A) for decent small blowers [LOW] and −8 dB from sound power to 1 m over a reflecting surface:

| Duty | Estimated level at 1 m |
|---|---|
| 3.9 L/s at 49 Pa | 40–44 dBA |
| 6.0 L/s at 92 Pa (normal, optimised, clean) | 47–51 dBA |
| 6.0 L/s at 137 Pa (loaded) | 51–55 dBA |
| 8.7 L/s at 162–227 Pa (boost) | 54–61 dBA |
| 6.0 L/s at 65 Pa | 44–48 dBA |
| 6.0 L/s at 45 Pa | 41–45 dBA |
| 4.9 L/s at 62 Pa (4 std L/s) | 43–47 dBA |

[LOW.] **On these estimates the 45 dBA target at normal speed is not met at 92 Pa; it needs roughly 45–65 Pa total at 6 L/s, i.e. a cartridge of about 25–45 Pa clean, or a normal set-point of 4 std L/s.** Halving system pressure at constant flow is worth 6 dB; dropping flow by 20% with its pressure is worth about 4.5 dB. Both point to the same decision: more cartridge face area. An 84 mm disc is too small to be both efficient and quiet. Measure a candidate fan at duty before believing any of these numbers.

### What V1 was doing

Sixteen 5 mm holes are 3.1 cm². Against the V1 blower's curve, with 1–8 cm² of rim leak and a filter stack of 30–70 Pa at 4 L/s, the solution is **2.7–5.4 L/s (nominal 4.1 L/s, 8.7 CFM), with the space under the lid at 20–80 Pa below ambient (nominal about 48 Pa) and jets of 6–12 m/s through the holes** [LOW–MED, calc]. So V1 delivered about half its advertised free-air flow, spent a third to a half of the blower's pressure on the intake holes, ran the blower near the top of its curve, and whistled air through the holes at 9 m/s. That accounts for much of the noise complaint. V2 should spend about a tenth of its pressure on make-up.

## 3.11 Safety-relevant airflow facts

1. **A ventilated dome feeds a pan fire.** Air at 3 / 5 / 7.5 std L/s carries enough oxygen for 11 / 18 / 27 kW (13.1 MJ per kg of oxygen) [HIGH]. A plain lid smothers a grease fire; this one, with the fan running, does not, and flame would be drawn through the cartridge. The over-temperature cut-out must stop the fan. Even stopped, the wash path lets in enough air by stack flow for a fire of the order of 1–3 kW [LOW].
2. **Metal mesh ahead of the cartridge doubles as a flame barrier** if its apertures are below about 0.5–0.6 mm (the Davy-lamp principle; 28–30 mesh or finer) [MED]. Twenty-mesh, with 0.87 mm apertures, is marginal. Finer mesh clogs with grease sooner, so this is a trade to make deliberately. [corrected by auditor: the Davy principle is for a premixed flame front meeting a cool gauze in still or slow gas. Here the fan forces 1–2 m/s through the mesh, a grease fire is a diffusion flame that heats the gauze, and the mesh is itself grease-loaded fuel. Davy gauzes are known to pass flame once heated or in a draught. Do not count the mesh as a flame arrester [LOW–MED]; the fan-stop on over-temperature (or on a rate-of-rise at the fume inlet) is the safety function, and a non-combustible cartridge frame and a test with a deliberate small oil fire are needed (VERIFY-NEXT 24).]
3. **Spirits under the lid on gas.** Deglazing with wine gives a vapour that is mostly steam and hard to ignite. Brandy or whisky gives a flammable mixture inside the dome, and the rim leaks flow inward past the burner flame. Instruct: no flambé and no spirits under the lid.
4. **A stalled fan is silent.** Detect it from the tachometer signal and show it.
5. **Exhaust at 60 °C and 2–3 m/s** decays to about 0.3 m/s and near room temperature 30 cm away [MED]. It is not a burn risk, but it carries whatever the filter passes straight to the cook's nose if it leaves all round. Bias the outlet to the rear 180–240° and give the product a clear front.

## 3.12 Home-lab test methods

Run them in this order. Each replaces a tagged estimate above with a measurement.

### Test 0 — Thermal survey on gas (first; decides the thermal architecture)

Thermocouples at candidate make-up inlet positions, knob core, rim seal, glass centre and edge, on a dummy lid over gas at three flame settings and on induction. See 3.4.

### Test 1 — Fan and cartridge on the bench

- Build a small plenum box with an auxiliary fan and a 3D-printed inlet nozzle of 30 mm throat. At 5 L/s the nozzle gives about 30 Pa (Q = Cd A √(2Δp/ρ), Cd about 0.97), easily read on a low-range differential sensor [calc, HIGH].
- Measure cartridge pressure drop against flow, and the fan curve at several duty cycles.
- Afterwards the cartridge is the flow meter: read its pressure drop in the assembled lid to know the installed flow. In production, fan speed against duty cycle does the same job with no extra sensor.

### Test 2 — Dome pressure and leak direction

- Tap a 1.5 mm hole near the dome top and another near the rim in a prototype shell; read the under-pressure at each speed with a 125 Pa or 500 Pa differential sensor. Target 3 / 9 / 20 Pa.
- Walk an incense stick or smoke pencil round the rim, the pour spouts and the module joint at each speed. Smoke must go in everywhere.
- Repeat with the lid deliberately mis-seated on a pan with an upswept handle and on cast iron with spouts.
- Repeat with the fan off, to see the chimney effect of 3.3.

### Test 3 — Wash-jet visualisation

- Clear prototype dome, darkened room, a green line laser fanned into a sheet through the dome axis, and glycol fog or incense released in the pan.
- Look for: the jet staying on the glass to the rim at the lowest speed; where the clean film ends; streaks; any fume crossing from the lip to the band; the circulation direction.
- Run with the pan cold, then at 200 °C on induction. Shim the slot to 3, 4 and 5 mm.
- **Simplest quantitative version:** simmer water in the pan at a fixed induction setting (a known vapour rate by weighing) and photograph the fogged zone of a cold dome at 10 s intervals. The radius of the clear zone against time, slot and flow is a direct measure of film effectiveness.

### Test 4 — Containment by CO2 tracer (the lid's version of ASTM E3087)

- Release CO2 at 2–3 L/min from a perforated copper ring lying in the heated, dry pan. At 5 L/s, 2 L/min gives a rise of about 6,700 ppm in the exhaust at full capture [calc, HIGH].
- Sample the exhaust after the fan, where it is well mixed, through a short cooling tube into an NDIR sensor with a 10,000–40,000 ppm range.
- Reference: inject the same CO2 flow directly into the basket. Then containment = (rise with CO2 in the pan) ÷ (rise with CO2 in the basket). No flow measurement is needed, and CO2 is not removed by the filter.
- Use it for lid down, mis-seated, tilted by 20 / 30 / 40 / 60 mm, lifted, during a water burst, and fan off.

### Test 5 — Whole-product PM2.5 reduction in a closed room

- Small closed room of known volume V (30–40 m³ is ideal), portable induction hob, two or three low-cost optical particle sensors at different positions logging every few seconds, a small fan stirring the room from far away so that it does not disturb the pan.
- Source: a fixed protocol, e.g. two 113 g 80/20 beef patties from the fridge in a preheated cast-iron pan at a fixed power for fixed times; or, more repeatable, 10 g of canola oil held at 250 °C for 3 minutes.
- Emitted mass by mass balance: M = V [ (C(T) − C_b) + L ∫₀ᵀ (C − C_b) dt ], where C_b is background, T is any time after the source stops, and L is the first-order loss rate (ventilation plus deposition, typically 0.5–2 per hour) fitted to the decay [HIGH for the method].
- Reduction = 1 − M(lid on) ÷ M(lid off). Cooking varies by 30–50% run to run, so do at least four or five runs each way in random order and clear the room below 10 µg/m³ in between.
- Caveats: optical sensors do not see particles below about 0.3 µm and their mass reading depends on the aerosol. The ratio is still meaningful, but a filter shifts the size distribution toward the invisible range, so the optical result flatters the filter. If a condensation particle counter can be borrowed from a university lab or safety office, record number concentration too. State the instrument in any published claim.

### Test 6 — Odour, last

Low-cost metal-oxide gas sensors give a relative total-VOC trace that is good for comparing lid on against lid off and for watching carbon breakthrough over repeated cooks. Nothing cheap measures acrolein or individual aldehydes. A blind "which room smells of bacon" comparison with five or six people is crude and persuasive. Leave formal odour testing to a laboratory once the hardware is stable.

### Instruments

| Item | Use | Approx. price | Conf. |
|---|---|---|---|
| Sensirion SDP810-125Pa (or SDP810-500Pa) differential pressure sensor | Dome under-pressure, cartridge drop, nozzle flow | $30–45 | MED |
| Plantower PMS5003 or Sensirion SPS30 particle sensor, two or three | Room PM2.5 | $15–55 each | MED |
| NDIR CO2 sensor with at least 10,000 ppm range (Sensirion SCD30 class, or an MH-Z19 class module) | Tracer containment | $20–60 | MED |
| Type K thermocouples and a 4-channel logger | Thermal survey | $70–130 | MED–LOW |
| Hot-wire anemometer (Testo 405i class) | Slot and exhaust velocities | $100–130 | MED |
| Small fog machine and a green line laser of a few mW | Visualisation | $35–50 and $10–25 | MED |
| CO2 cylinder (drinks carbonator or paintball), regulator, 0.5–5 L/min rotameter | Tracer source | $60–100 | MED–LOW |
| Portable induction hob, 1.8 kW | Repeatable heat source | $60–120 | MED |
| Humidity and temperature sensor (Sensirion SHT4x class) | Exhaust humidity | $6–13 | MED |
| Balance reading 0.01 g | Grease gain of mesh and cartridge, water evaporated | $15–25 | MED |
| Sound level meter, or a calibrated phone app with external microphone | Noise at 1 m | $25–150 | MED |

Prototype shells: a 12 inch stainless "basting cover" of about 70 mm rise ($13–25 [LOW–MED]) with its handle removed and the hole opened to 104–110 mm is the cheapest hot-capable dome for thermal, pressure and tracer tests. For visualisation, vacuum-form 1.5–2 mm polycarbonate or use a flat polycarbonate disc on a 60 mm ring. A stainless sink-strainer basket is close to the perforated-band-and-tray part [LOW on fit].

---

## 4. Formulas and design values sheet

| # | Formula | Worked value for PanHalo |
|---|---|---|
| 1 | Air density ρ = pM/(RT) | 1.184 / 1.060 / 1.029 / 0.946 / 0.898 kg/m³ at 25 / 60 / 70 / 100 / 120 °C. Kinematic viscosity 1.55 / 1.89 / 1.99 / 2.30 / 2.51 × 10⁻⁵ m²/s |
| 2 | Std to actual flow: V = Q_std (T/298) + ṁ_v R T / (M_w p) | 5 std L/s at 60 °C with 0.3 g/s: 5.59 + 0.46 = 6.0 L/s |
| 3 | Buoyancy head Δp_b = g H (ρ_a − ρ_i) | 65 mm, 100 °C: 0.15 Pa dry, 0.22 Pa with 30% steam |
| 4 | Orifice Q = Cd A √(2Δp/ρ) | 2 cm² at 9 Pa, Cd 0.65: 0.51 L/s |
| 5 | Thin gap Δp = 12 μ L v/h² + 1.5 ρ v²/2 | 0.3 mm × 5 mm long at 8 Pa: 0.62 m/s; 0.17 L/s round the rim |
| 6 | No counter-flow in a gap of height h if v > √(g′h), g′ = g Δρ/ρ ≈ 2 m/s² | 0.75 mm: 0.04 m/s. 5 mm: 0.10 m/s. 40 mm tilt: 0.26 m/s |
| 7 | Minimum under-pressure | ≥ 2.5–3 Pa at lowest speed; target 3 / 9 / 20 Pa |
| 8 | Fan-off stack flow ṁ = √(2Δp_b / (1/(ρ_i (CdA)_top²) + 1/(ρ_a (CdA)_rim²))) | 0.02–0.38 L/s unfiltered for 0.5–10 cm² of rim leak |
| 9 | Slot: U0 = Q/(2π r0 b); Re_b = Q/(2π r0 ν) | 4.5 L/s, r0 66 mm, b 4 mm: 2.7 m/s; Re 700 |
| 10 | Air-wash loss Δp = K_aw ρ U0²/2 | K_aw 2.1 (optimised) to 3.5–4.3 (as drawn) |
| 11 | Wall jet at the rim (turbulent estimate) | u_m ≈ 0.37–0.52 U0; y½ ≈ 11–12 mm; carried flow ≈ 2.5–3.4 × slot flow; room-air fraction at the glass ≈ 1.39 ÷ (carried flow ratio), capped at 1 |
| 12 | Slot Archimedes number Ar_b = g′ b / U0² ≤ 0.004 | U0 ≥ 1.4 m/s at 4 mm; ≥ 1.7 m/s at 6 mm |
| 13 | Concave-wall confinement u_m²/R ≫ g′ | u_m > 0.4 m/s on R = 57–84 mm |
| 14 | Plume Q = 0.005 Q_c^(1/3) (z + 1.7 D)^(5/3) (m³/s, W, m) | 250 W, 28 cm, z = 5 cm: 10.8 L/s (Heskestad 5.8) |
| 15 | Buoyancy flux B = 2.76 × 10⁻⁵ Q_c[W]; steam 0.3 g/s ≈ 91 W | |
| 16 | Steam volume | 1 g/s = 1.70 L/s at 100 °C |
| 17 | Humidity w = w_a + ṁ_v/ṁ_dry; p_v = w p/(0.622 + w) | 5 std L/s, 0.3 g/s: 61 g/kg, 9.05 kPa, dew point 44 °C |
| 18 | Exhaust temperature T = T_in + Q_pickup/(ṁ c_p) | 204 W into 5.92 g/s: +34 K, so 59 °C |
| 19 | Radiant emission ε σ T⁴ | 2.9 kW/m² at 230 °C (ε 0.8) |
| 20 | Perforated plate ζ(σ) | 8.8 at 40%; 4.4 at 50% |
| 21 | Ergun | 55 cm² × 8 mm of 3.4 mm pellets at 6 L/s: 61 Pa, 7 ms |
| 22 | Stokes number Stk = ρ_p d² U/(18 μ d_w) | 10 µm, 2 m/s, 0.4 mm wire: 1.2; about 68% per wire |
| 23 | Droplet stopping distance τ U, τ = ρ_p d²/(18 μ) | 30 µm at 2 m/s: 4.3 mm. 100 µm: 48 mm |
| 24 | Fan laws Q ∝ N, Δp ∝ ρ N², sound power ≈ +50 log N; L_W ≈ L_s + 10 log Q + 20 log Δp | Halving system pressure at constant flow: −6 dB |
| 25 | Tip speed u = √(2Δp/(ρ ψ)), ψ 0.6–0.8 | 100 Pa: 15–18 m/s. 200 Pa: 22–25 m/s |
| 26 | Oxygen-limited fire: 13.1 MJ per kg O2 | 5 std L/s supports 18 kW |
| 27 | Room mass balance M = V[ΔC(T) + L∫ΔC dt] | 100 mg in 100 m³: +1,000 µg/m³ |
| 28 | Tracer containment = rise(pan) ÷ rise(basket) | 2 L/min CO2 in 5 L/s: 6,700 ppm at 100% |
| 29 | Air-curtain deflection modulus D_m = ρ b u² / (g H² Δρ) ≥ 0.15–0.5 | For comparison only (3.1) |
| 30 | Tilt opening area π R h | 40 mm lift: 176 cm² |

---

## 5. Recommendations

### 5.1 Build and test now (prototype)

1. **Do Test 0 on a gas burner before anything else.** It decides materials, fan placement and where the battery can live.
2. **Hot test shell:** stainless basting cover, centre hole 104–110 mm; fit pressure taps and thermocouples. **Clear shell** for visualisation in polycarbonate.
3. **Air-wash parts:** hole radius 55 mm; basket 90 mm outside diameter; annulus 31 cm²; stainless flange with lip at r = 66 mm; slot set by shims to 3 / 4 / 5 mm; printed or silicone collar with a 3 mm inner radius; make-up inlet at least 30 cm².
4. **Fume inlet:** band 24 mm tall, about 50% open, 2.5–3 mm holes; solid tray; removable two-to-four-layer stainless mesh; try 20-mesh and 30-mesh.
5. **Fan:** start with a 97 × 33 mm class 12 V blower on a bench supply with speed control so that fan capacity is not the unknown. Measure the installed flow from the cartridge pressure drop.
6. **Rim:** soft silicone lip that conforms to spouts and waviness; target 2 cm² or less.
7. **Instrumentation built in:** dome pressure tap, thermocouples at fume inlet, exhaust, make-up inlet and knob, and a fan tachometer.
8. **Measure in this order:** thermal survey (Test 0), bench fan and cartridge (1), dome pressure and smoke-stick leak check (2), fog and laser (3), CO2 containment including tilt, burst and fan-off (4), room PM2.5 (5).
9. **Try the tilt mode early.** If a 30–40 mm tilt in boost captures half or more, it deserves a hinge foot and a tilt sensor in the design.

### 5.2 Design values to carry into production

| Parameter | Value |
|---|---|
| Set-points | 3 / 5 / 7.5 std L/s make-up (3.55 / 5.92 / 8.88 g/s). Treat the lowest as a gentle-cooking and run-on speed; consider 4 std L/s as the everyday quiet speed |
| Fan duty | 3.9 / 6.0 / 8.7 actual L/s at 49–79 / 92–137 / 162–227 Pa with a 70 Pa cartridge. Push the cartridge toward 25–45 Pa clean at normal to reach 45 dBA. [corrected by auditor: the 70 Pa cartridge is an unvalidated budget; the project system model gives about 200 / 323 / 493 Pa with the provisional E11 cartridge. Do not freeze fan, battery or noise target until a candidate cartridge is measured (Test 1).] |
| Dome under-pressure | 3 / 9 / 20 Pa; never below 2.5 Pa in use |
| Air-wash slot | 3.5–4 mm at r = 64–68 mm; slot velocity 1.6 / 2.7 / 4.1 m/s; converging; inner radius ≥ 2.5 mm; length ≥ 12 mm; no spacers in the slot |
| Flange | Overhangs the band by ≥ 15–20 mm; sharp lip |
| Fume band | ≥ 24 mm × 50% open; hole velocity ≤ 1.8 m/s at normal and ≤ 2.6 m/s at boost |
| Exhaust outlet | ≥ 32 cm²; ≤ 2 m/s at normal; biased to the rear; above and facing away from the make-up inlet |
| Rim seal | Soft; ≤ 2 cm² equivalent leak on a flat rim |
| Hot-side temperature rating | [corrected by auditor; originally "70 °C suffices for electric and induction", which section 3.4 contradicts] 85 °C continuous and 100 °C excursions for electric and induction (as K09); on gas, more than 130 °C or a stated flame limit with a thermal cut-out, since make-up at 145–170 °C gives 155–190 °C at the cartridge (pending Test 0). Check the fan's rated ambient, usually 70 °C |
| Controls | Fast temperature sensor in the fume inlet for burst detection and over-temperature; boost on rapid rise and on tilt; fan stop above a fire threshold; run-on until the exhaust cools; low-battery reserve of ≥ 15–20 min; fan-stall detection; optional clean-side humidity sensor |
| Claims | "Up to about 80–90% less smoke in the room for searing and frying" once measured; "fog-free view"; "much less cooking smell". Nothing about gas-burner pollutants, "odourless", "stays clean" or deglazing |

---

## 6. Challenges to the provisional architecture, ranked

1. **Gas-stove thermal environment is unaddressed and probably breaks the 70 °C assumption.** Make-up air at the module is burner plume, not room air. Measure first; then choose between a 110–130 °C hot side, a different inlet location, or an electric-and-induction-only rating. The battery in the knob shares this problem.
2. **Cartridge face area is too small for the noise target.** An 84 mm disc gives a system of roughly 90–140 Pa at normal flow and an estimated 47–55 dBA. Reaching 45 dBA needs about half that pressure. [corrected by auditor: 90–140 Pa rests on a 70 Pa cartridge budget; with the provisional E11 media the project system model gives about 323 Pa, so the gap to the noise target is larger than stated and this item is the top risk on electric hobs.] Look at a wider, flatter or annular cartridge before fixing the hole and module diameters.
3. **Under-pressure should be specified as 3 / 9 / 20 Pa, not "−5 to −15 Pa".** As drawn it is 5 / 15 / 34 Pa with a 2 cm² rim [corrected by auditor: about 3.2–3.7 / 9–10 / 20–23 Pa with the 6.6 cm² `phgeom.py` default rim]; the excess is wasted fan pressure and, on gas, extra burner exhaust through rim leaks.
4. **"Keeps the glass clear" over-promises.** The wash prevents fog and roughly halves smoke film toward the rim [corrected by auditor; originally "prevents fog and smoke film", which section 3.7 contradicts]; splatter goes through it. The film is half dome gas by the rim, and the cooler glass collects grease by thermophoresis and condensation.
5. **The wash jet is transitional (Reynolds 350–950).** Do not accept turbulence-model CFD as proof. Fog and laser first.
6. **Slot entry as drawn is poor**: sharp inner corner on the glass side, three slot heights long, diverging. Round, lengthen and converge it.
7. **Fume band as drawn is undersized**: 3.6 m/s in the holes and about 9 Pa at normal [corrected by auditor: "near mesh flooding at boost" removed; the flooding criterion does not apply here, section 3.10].
8. **Basket drop of 50 mm conflicts with the reason for the dome.** It leaves 15 mm (65 mm rise) or 5 mm (55 mm rise) above the rim plane at the centre, where a thick steak, a burger stack or bone-in chicken sits. Use the flange as a splitter and bring the band up into its shadow so the basket hangs no more than 25–30 mm; the cartridge then has to move up or out, which also helps item 2.
9. **Fan-off behaviour**: the air-wash path is an unfiltered chimney. Needs battery-reserve logic and honest messaging; optionally a backdraft film.
10. **Steam bursts exceed any feasible flow.** Accept and say so; trigger boost from a sensor upstream of the cartridge.
11. **Temperature-controlled fan speed is a weak loop**: about 2–4 K lower per extra L/s on electric, and no better on gas, where the starting point is 90–140 °C [corrected by auditor: up to about 155–190 °C on a 3.5–4.4 kW burner, section 3.4]. Use the sensor for protection and event detection.
12. **Lowest speed is marginal on four counts at once**: under-pressure near the floor, weakest jet, highest exhaust temperature and highest dew point. It is fine for gentle cooking, not for a sear.
13. **Flows should be defined by mass**, and the fan sized for 1.2–1.4 times the std volume.
14. **A 360° exhaust blows filter slip at the cook.** Bias it rearward.
15. **A fan-fed dome supports a pan fire of up to 18 kW at normal flow.** Fan-stop on over-temperature and a flame-arresting mesh are safety functions, not options. [corrected by auditor: the mesh cannot be relied on as a flame arrester under forced flow and grease loading (section 3.11, item 2); treat the fan-stop as the safety function and verify by a controlled oil-fire test.]
16. **Lid-open time, not containment, limits the product-level result** (8–50% of emission happens with the lid up). Tilt mode and a view good enough to avoid peeking are worth more than another percent of filter efficiency.

---

## 7. VERIFY-NEXT

Prioritised. Items 1–8 could change a design decision; 9–20 firm up numbers that will be quoted.

1. **Blower curves for the prototype and production fan class.** Datasheets for 75 × 30 mm and 97 × 33 mm 12 V blowers (e.g. Delta BFB0712 and BFB1012 series, Sunon 75 and 97 mm blowers, Sanyo Denki San Ace B76 / B97) and for 75–85 mm backward-curved wheels (ebm-papst RER class, Sanyo Denki centrifugal fans) [LOW: series names recalled, none verified; no specification is quoted from them in this report]. Need pressure at 6.0 and 8.7 L/s, power, noise and maximum ambient temperature. Search: "BFB1012EH datasheet P-Q curve", "97x33 blower 12V static pressure curve", "backward curved centrifugal fan 85 mm 24V datasheet".
2. **Maximum ambient temperature of small brushless fans** (commonly 70 °C; which series reach 85–105 °C). Search: "DC blower operating temperature 85C ball bearing".
3. **Gas-burner plume temperature around a lidded pan and at the lid knob.** Search: "temperature above pan gas burner flue gas rim measurement", "pot lid knob temperature gas stove", and the AirHood manual wording on gas. Then run Test 0 regardless.
4. **Specific sound power of small centrifugal fans** to firm up section 3.10. Sources: VDI 2081 fan sound formula; ASHRAE Handbook fan sound chapter. Search: "VDI 2081 specific sound power level centrifugal fan backward curved", "small fan noise scaling 10 log Q 20 log p".
5. **Cold-jet separation from ceilings**: the coefficient in the Grimitlyn-type formula and ASHRAE's separation-distance guidance. Search: "non-isothermal ceiling jet separation distance Archimedes number", "Kirkpatrick Elleson cold air distribution separation distance".
6. **Wall-jet constants**: Launder and Rodi (1983) spreading rates for radial and curved wall jets; Bajura and Catalano (1975) transition Reynolds number; Glauert (1956) radial similarity constants. Search: "Launder Rodi turbulent wall jet review radial spreading rate 0.09", "laminar wall jet transition Reynolds number slot".
7. **Wood-stove air-wash dimensions** as a like-for-like precedent: slot width, share of combustion air, and the 12 Pa test draught in EN 13240 / EN 16510. Search: "wood stove airwash slot width mm design", "EN 13240 flue draught 12 Pa".
8. **Vapour pressure of palmitic, stearic and oleic acid at 60–120 °C** to firm up semi-volatile pass-through. Search: "hexadecanoic acid vapor pressure temperature Antoine", "oleic acid vapor pressure 100 C".
9. **He, Morawska et al. 2004**, Atmos. Environ. 38: 3405 — the emission-rate table (frying 2.68, grilling 2.78 mg/min; number rates).
10. **Wallace, Emmerich and Howard-Reed 2004** (ES&T 38) and **Wallace and Ott 2011** — ultrafine source strengths per minute; **Buonanno, Morawska and Stabile 2009** — emission factors by food and temperature; **Dennekamp 2001** — peak concentrations.
11. **Olson and Burke 2006** (ES&T 40) — 36 / 60 / 173 / 470 mg/min; **O'Leary et al. 2019** (Indoor Air 29) — 0.54–3.7 mg/min; **Berkeley Lab event-mass distributions** (Chan et al. 2018).
12. **Abdullahi, Delgado-Saborit and Harrison 2013** (Atmos. Environ. 71) and **Torkmahalleh et al. 2012, 2017** — size modes and the temperature dependence of oil emissions.
13. **Commercial emission factors**: South Coast AQMD / UC Riverside charbroiler and griddle factors; ASHRAE research project 745 on grease particulate and vapour splits and size distribution.
14. **Nagata 2003 odour-threshold table** — confirm every threshold in section 2.5, and find a value for 2,4-decadienal. Search: "Nagata measurement of odor threshold by triangle odor bag method pdf".
15. **Aldehyde emission rates**: Seaman, Bennett and Cahill 2009 (acrolein); Fullana et al. 2004; Katragadda et al. 2010; Schauer et al. 1999 and 2002; Klein et al. 2016.
16. **Gas-burner emission factors**: Singer et al. 2017 (Building and Environment 122) and Lebel et al. 2022 for NO2 and CO in ng/J.
17. **Capture-efficiency standards**: ASTM E3087 method details; California Title 24 (2022) Table 150.0-G values; Lunden, Delp and Singer 2015; Rim et al. 2012.
18. **Plume formula constants**: VDI 2052 (k = 18 m^(4/3) W^(−1/3) h^(−1), virtual origin 1.7 × hydraulic diameter) and the ASHRAE kitchen-ventilation chapter form; Heskestad constants in the SFPE Handbook.
19. **ACGIH Industrial Ventilation manual**: low-canopy formula Q = 4.7 D^2.33 Δt^0.42; hot-enclosure leakage rule; push-pull 75 CFM/ft²; and **Idelchik** diagrams for perforated plates and screens; **Souders–Brown** K for mesh pads; **Hayes and Stoecker** deflection modulus.
20. **Instrument facts and prices**: Sensirion SDP810-125Pa accuracy and zero stability; lower size limit and oil-aerosol response of PMS5003 and SPS30; temperature range of SCD30 / SCD4x; smoke-point and autoignition tables from a food-science source; Korean Ministry of Environment 2016 cooking figures; current prices of everything in the instrument table.

Added by the independent audit (items 21–28 are design-relevant):

21. **Cartridge pressure drop at 5 std L/s, measured** (Test 1). Three in-project figures disagree: 70 Pa (this report's budget), about 110 Pa (K04 brief), about 280 Pa (system model, E11). Fan, battery and noise all hang on it.
22. **ACGIH low-canopy formula: is D the hood diameter (source + 1 ft)?** Decides whether 20–23 L/s or 113–128 L/s is the comparison figure in 3.1 and 3.9. Search: "ACGIH low canopy hood 4.7 Df 2.33 hood diameter source plus 1 foot".
23. **Concave versus convex wall-jet spreading rates** (Launder and Rodi 1983; Kobayashi and Fujisawa 1983). The original report had the concave wall growing faster; the audit reverses that from Rayleigh's criterion, unconfirmed.
24. **Wire-gauze flame arrest under forced flow and grease loading.** The Davy aperture rule is for premixed flames in still gas. Search: "wire gauze flame arrester velocity limit heated gauze flame transmission", "kitchen grease filter flame barrier UL 1046". Then a controlled small-oil-fire test with fan-stop.
25. **Silicone rim-seal continuous temperature in flue gas** (200–230 °C recalled) and the actual gas temperature at the rim on a high flame. Decides whether a soft seal survives on gas.
26. **Rated ambient temperature of candidate fans** against the corrected hot side (85 °C electric, up to 155–190 °C at the cartridge on a large gas burner). Overlaps item 2 but now at higher stakes.
27. **Carbon working capacity and minimum contact time for cooking aldehydes** at 60–90 °C and 45–90% RH; whether 5–25 ms gives useful single-pass removal.
28. **Re-ingestion of exhaust into the make-up inlet** and the warm annular plume from the pan wall on electric hobs: the make-up temperature is the largest single input to the exhaust temperature (0.76 K per K). Measure in Test 0 with a powered dummy.

---

*Calculation scripts: `/home/user/panhalo/analysis/k03_calcs/` — `props.py` (air and water properties), `c1_buoy_leak.py` (buoyancy, leaks, make-up split, fan-off), `c2_walljet.py` (wall-jet model, droplet response, mesh impaction), `c3_plume.py` (plume correlations, open-capture rules, tilt, gas-plume temperature), `c4_moist_thermal.py` (psychrometrics, fog, heat balance, glass, bursts, vapour pressure), `c5_system.py` (loss formulas, system curve, V1 estimate), `c6_final.py` (consolidated numbers quoted here).*

---

## Independent audit notes

Audit of 23 Nov 2026, without web access. Every calculation below was re-derived by hand from the formulas named; recalled facts were compared with the auditor's own recollection only, so "agree" on a recalled fact means "consistent with independent memory", not "verified". An earlier, interrupted audit pass had already placed many "[corrected by auditor]" notes in the body but had not written this section; those notes were re-checked and are kept, and this is the single audit section.

### Calculations re-derived

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| 1 | 5 std L/s = 5.92 g/s = 6.0 actual L/s at 59 °C with 0.3 g/s vapour | Agree | 5 × 332/298 = 5.57 L/s plus 0.3 g/s of vapour at 332 K = 0.45 L/s. 3 and 7.5 std L/s give 3.89 and 8.67 L/s. |
| 2 | Buoyancy head 0.10–0.25 Pa across a 55–65 mm dome | Agree | 65 mm, 100 °C: 9.81 × 0.065 × (1.184 − 0.946) = 0.15 Pa. Containment physics is sound. |
| 3 | Viscous rim gap: 0.3 mm gives 0.62 m/s and 0.17 L/s; 0.75 mm gives 2.1 m/s and 1.4 L/s at 8 Pa | Agree | Solved 12 μ L v / h² + 1.5 ρ v²/2 = 8 Pa directly. |
| 4 | Make-up split, as drawn 5.4 / 15.1 / 34 Pa; optimised 3.3 / 9.1 / 20.5 Pa | Agree for a 2 cm² rim; corrected for the as-drawn rim | Effective areas A_slot/√K_aw plus Cd × A_rim reproduce both. With the 6.6 cm² default rim: 3.2–3.7 / 9–10 / 20–23 Pa, matching the system model's 8.4 Pa. Bottom line item 5 and section 6 item 3 corrected. |
| 5 | ACGIH canopy 46–92 L/s at 15 cm, 185–370 L/s at 60 cm; Hemeon 20–23 L/s at pan diameter | Agree on arithmetic; doubtful on use | 1.4 × 0.88 × 0.15 × 0.25–0.5 m/s checks. Hemeon at D = 0.92 ft gives 43–49 CFM; at D = 1.92 ft gives 240–272 CFM. The earlier audit's note that D is the hood diameter matches my recollection but is unverified (VERIFY-NEXT 22). |
| 6 | Plume 10.8 L/s (ventilation form) and 5.8 L/s (Heskestad) at 5 cm for 250 W | Agree | Ventilation form gives 10.8 L/s exactly; Heskestad gives 5.1–5.5 L/s depending on density, within the stated ±50%. |
| 7 | Psychrometrics: 61 g/kg, 9.05 kPa, dew point 44 °C at 5 std L/s with 0.3 g/s; 63 °C at 1 g/s | Agree | Re-computed. The earlier audit's RH at the predicted exhaust temperatures (49 / 47 / 44%) also checks. |
| 8 | Exhaust temperature 59 °C (204 W into 5.92 g/s) | Agree on arithmetic; doubtful as a design value | The +34 K is correct, but it assumes 25 °C make-up and a 230 °C pan. Warm make-up, re-ingestion or a 300 °C pan give 67–90 °C. Section 5.2 still said "70 °C suffices" although section 0.5 announced it had been corrected; now corrected to 85 °C continuous and 100 °C excursions. |
| 9 | Gas make-up air 60–170 °C at the module and 90–140 °C at the cartridge | Doubtful (LOW, unmeasured) | The cartridge range covers only make-up up to about 100 °C. The report's own table runs to 170 °C, which gives 155–190 °C. Test 0 has to come first, with a powered dummy. |
| 10 | Ergun: 55 cm² × 8 mm of 3.4 mm pellets at 6 L/s gives 61 Pa and 7 ms; doubling the area gives about a third of the pressure | Agree | 1,590 Pa/m viscous plus 6,090 Pa/m inertial, × 8 mm = 61 Pa; at half the velocity, 0.30 of that. Added: contact time far below normal odour-carbon practice, plus a capacity estimate. |
| 11 | Cartridge 70 Pa budget giving a system of 49 / 92 / 162 Pa | Doubtful | The arithmetic is internally consistent, but the cartridge is a guess and the project system model gives about 280 Pa for the provisional E11 cartridge (confirmed in `analysis/model/README.md`: 200 / 323 / 493 Pa). This is the single most design-changing uncertainty. Caveats added in 1, 3.10, 5.2 and 6. |
| 12 | Perforated plate ζ = 8.8 at 40% and 4.4 at 50%; band 3.6 m/s and 9 Pa as drawn | Agree | Idelchik expression and band area (42.4 cm² gross) re-computed. |
| 13 | Mesh flooding at 3.1–3.3 m/s, band "near flooding" at boost | Corrected | Souders–Brown flooding applies to knitted pads in up-flow with draining liquid, not here (the earlier audit's correction to the formula row is right). The "near flooding" conclusions in 3.10 and section 6 item 7 were left uncorrected before and are now corrected. |
| 14 | Fan air power 0.55 W at normal; V1 best point 0.26 W; tip speeds 15–18 and 22–29 m/s; 3,500–7,300 rpm | Agree | Q × Δp; (Q_max × p_max)/4; u = √(2Δp/(ρψ)) re-computed. |
| 15 | Noise 47–51 dBA at 6 L/s and 92 Pa | Agree on arithmetic; doubtful on input | 17.1 dB + L_s 38–42 − 8 dB checks. The specific level for very small fans is probably at or above the top of 38–42 dB, and the 92 Pa duty is doubtful (item 11), so real noise is likely higher than tabulated. |
| 16 | Oxygen for 18 kW at 5 std L/s | Agree | 5.92 g/s × 0.232 × 13.1 MJ/kg = 18.0 kW. |
| 17 | 20-mesh or finer gauze as a flame barrier | Doubtful, corrected | Davy's rule is for premixed flames in still gas; forced flow, heating and grease fuel defeat it. VERIFY-NEXT 24. |
| 18 | Droplet settling and stopping distances; wire-impaction Stokes number 1.2 for 10 µm | Agree | Stokes values re-computed (2.4 mm/s, 0.48 mm, 4.3 mm, 48 mm). The earlier audit's finite-Reynolds corrections are plausible. |
| 19 | NO2 36 mg/h per kW; 2.6 kW for 15 min gives 230 µg/m³ (125 ppb) in 100 m³; WHO and EPA limits | Agree | Re-computed; the limits match recollection. |
| 20 | Nagata odour thresholds and mass-to-threshold column | Agree (recalled) | Every threshold matches my own recollection of the Nagata table; acrolein 0.83 mg and octanal 0.005 mg re-computed. Still recalled, not checked (VERIFY-NEXT 14). |
| 21 | Palmitic-acid saturation 5–50 mg/m³ at 60 °C and 190–650 mg/m³ at 100 °C | Doubtful | My estimate is 2–10 and 25–120 mg/m³. Added that even the low values are comparable with the nominal smoke loading. |
| 22 | Steam: 1 g/s = 1.70 L/s; a 0.9 kg lid lifts at 143 Pa; 81 g boiled off from a 3.5 kg skillet | Agree | All re-computed. |
| 23 | CADR equivalence 320–400 m³/h for 80% source removal | Agree | (L + k)/L = 5 gives k = 4 L V. The earlier audit's "time-integrated" wording is right. |
| 24 | Tilt opening π R h; DallaValle velocities 0.64 / 0.15 / 0.05 m/s | Agree | Integrating the crescent gap gives π R h exactly; DallaValle re-computed. |
| 25 | Wall-jet slot Reynolds 256–962; concave-wall spreading | Agree on Reynolds; the earlier concave-wall correction is supported | Re = Q/(2π r0 ν) re-computed. Rayleigh's criterion says a concave wall stabilises the outer layer, so the earlier correction stands, unverified (VERIFY-NEXT 23). The dome radius of 57–84 mm is consistent with `phgeom.py` (flat ceiling to r = 66 mm, then an arc). |

### Earlier audit edits re-checked

Kept as correct: bottom line items 6, 10 and 11; Stokes-to-Schiller–Naumann stopping distances; the CADR wording; rows 13 and 15 of the design table and the note under them; the Hemeon caveats in 3.1 and 3.9; the as-drawn rim note in 3.3; the seal-temperature and viscous-gap caveats; the fan-off exchange note; the corrected conclusion 1 in 3.4; the gas hot-side and powered-dummy notes; the RH finding in 3.5; the transitional-jet, growth-rate, slot-velocity, thermophoresis and wood-stove notes in 3.7; the flooding-applicability row in 3.10.

The four cross-report conflicts flagged in section 0.5 are resolved here:
1. **Cartridge pressure** (70 vs 110 vs 280 Pa): unresolved by analysis; measure first (VERIFY-NEXT 21).
2. **Hot-side rating**: K09's 85 °C continuous and 100 °C excursions adopted (5.2 corrected).
3. **V1 flow** (4.1 vs 1.7 L/s): both rest on unmeasured rim leak and filter resistance; neither should be used to calibrate V2.
4. **Noise at normal** (47–51 vs 36–43 dBA): both rest on the doubtful 92 Pa duty; the cartridge measurement settles both.

### Inconsistencies fixed in this pass

- Section 5.2 hot-side rating said 70 °C after section 0.5 claimed it had been corrected.
- Bottom line item 5 and section 6 item 3 used 5 / 15 / 34 Pa "as drawn" while section 0.4 defines "as drawn" with a 6.6 cm² rim.
- Section 6 item 4 still said the wash "prevents smoke film", contradicting the corrected bottom line item 6 and section 3.7.
- Section 3.10 reading item 3 and section 6 item 7 still cited mesh flooding after the formula row was downgraded.
- Section 6 item 11 still gave 90–140 °C as the gas starting point.
- Section 3.11 item 2 and section 6 item 15 relied on the mesh as a flame arrester.

### Missing failure modes and gaps

- Carbon contact time (5–25 ms) and capacity (roughly 20–100 nominal cooks) are not addressed; they set odour performance and the replacement interval.
- Exhaust re-ingestion and the warm pan-wall plume on electric hobs make "25 °C make-up" optimistic for every hob type, not only gas.
- Grease build-up on the band, mesh and slot over many cooks changes slot height and band open area. This is not in the system curve and should be part of the loaded-filter test.
- A fire inside the dome with the fan running is limited only by the fan-stop logic; this needs a defined sensor, threshold and test.

### Overall

The containment physics, psychrometrics and most worked arithmetic hold up. The design-critical weaknesses are the cartridge pressure (which drives fan, battery and noise), the hot-side temperature (now 85 °C on electric and still unbounded on gas), and safety claims resting on the mesh. Recalled literature values remain recalled; none was verified in this audit.
