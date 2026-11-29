# K14 - Industrial design brief: a Ninja-grade fan puck on a glass dome

**Project:** PanHalo V2 | **Workstream:** K14 industrial design, ergonomics, UI, CMF | **Date:** 23 Nov 2026
**Status:** written without web access, from design and ergonomics knowledge plus the sibling reports (K04, K09, K12) and the V2 CAD (`cad/README.md`, `cad/PARAMS.md`, renders). Nothing here has been checked against a live product page, datasheet or anthropometric table.

**Confidence tags.** [HIGH] = standard, well-established value. [MED] = recalled from catalogs, standards or handbooks; plausible but verify. [LOW] = uncertain; verify before using. Untagged scores and judgements are design opinion.

**Coordinates used throughout.** `r` = radius from the lid axis (mm). `z` = height (mm) above the **outer glass surface at the edge of the central hole** (z = 0). The glass falls away outward at about 15 to 18 degrees at the hole (CAD: 17.6 deg), so at r = 63 the glass is about 2.3 to 2.7 mm below z = 0.

---

## 0. Executive summary

1. **Design for a 1.2 kg lid, not 0.9 kg.** The CAD weighs the whole lid at 1,191 g (glass 373 g, but on a 250 mm glass edge with a wide silicone brim out to 330 mm; silicone rim 284 g; module 219 g; basket and cartridge 136 g). With the brief's 300 mm glass at 3.2 mm, the glass alone is 586 g (K09), and K09 puts the lid at 1.15 to 1.3 kg. Every grip decision below uses 1.2 kg (11.8 N). Getting it to 1.1 kg means cutting the rim (a slimmer stepped rim saves 120 to 180 g); the module is not where the weight is. **[corrected by auditor]** The listed parts sum to only 1,012 g; the CAD dome assembly (836 g) also carries about 179 g of collar, clamp ring and gaskets. With 300 mm, 3.2 mm glass and the CAD rim the lid would be about 586 + 284 + 179 + 219 + 136 = **1,404 g**; with a slim rim (saving 120 to 180 g) it is about **1.22 to 1.28 kg**. A slim rim alone does **not** reach 1.1 kg: another 120 to 180 g must come out of the collar/clamp, module or basket (or thinner glass). Design the grip for 1.3 kg (12.8 N) to be safe.
2. **The V2 draft still looks stacked.** In side view the draft shows five horizontal bands: puck, exhaust slot, cap, halo, pill. The cure is a rule: **no more than three horizontal bands visible in elevation** (shadow line, body, grip). Use one continuous surface and put each part line inside a slot or under an overhang.
3. **A 120 to 126 mm puck is a platform, not a grip.** A small hand cannot grasp a disc that size securely. The grip must be a separate element of 55 to 70 mm with a real undercut (9 to 11 mm radial, at least 12 to 14 mm of finger clearance under it), or a bridge. [auditor note: the recommended D3 has only 8.5 mm undercut and 10.5 mm clearance at r 31, so it does not meet this rule as written; see section 7.3 and the audit notes.] Grease takes friction down to about 0.3, and lifting 11.8 N by friction alone needs about 20 N of pinch, about a third to two fifths of a small woman's maximum lateral pinch [corrected by auditor: 19.6 / 50 to 60 N = 33 to 39 %, not half]. **The geometry has to carry the load (a hook under a lip), not friction.**
4. **Recommended direction: D3 "Lantern".** One flared revolve: a skirt that floats over a shadow-gap intake, a hidden exhaust slot, a concave trumpet waist, and a 68 mm grip head with the halo ring on its top face. Height 63.5 mm above the glass. D1 "Crown" (puck plus knob) is the low-risk fallback and shares about 90 % of the internals. D2 "Arc" (bridge handle) has the best bare-hand grip, but it is the hardest to build and does not take an oven mitt.
5. **The halo goes on the top face.** The cook looks down at about 45 to 55 degrees (section 4.1). A vertical band tucked under a cap, as in the draft, is hidden from that angle. Use an 8-LED ring about 54 mm in diameter in an opal light pipe, white and amber only, with arc length (not colour) carrying the state.
6. **No rotating dial.** The module twists off, so a dial invites people to unscrew the fan module from the glass. Use one press button, Auto as the default, and a **push-and-twist** bayonet that the lid's own weight locks.
7. **Exhaust low and outward (z 11 to 17), grip high (z 45 and up).** Then the hand never sits in the 57 to 63 C exhaust (K09). The exhaust slot doubles as the main part line.
8. **CMF:** warm graphite (not deep matte black, which shows greasy polish marks), bead-blasted 304, opal-white light, glass. One accent colour, reserved for the consumable (the cartridge frame), as Shark and Brita do.
9. **The glass gets a ceramic frit band** on the outer surface: about 14 mm round the hole and about 10 mm at the rim. It hides gaskets and clamp rings and makes the lid look finished. The basket is detailed like a tea strainer: bead-blasted, rolled lips, plain bands framing the perforated band.
10. **The lid must sit flat rim-down on a counter.** The lowest point of the basket must stay at least 5 mm above the plane the rim sits on. Otherwise every time the cook sets the lid down, it rests on a 100 C greasy tray.

---

## 1. Visual language of the reference brands

### 1.1 SharkNinja: what "Ninja-grade" actually means

Product facts below are from memory, so the product-level details are [LOW] to [MED]. The patterns are what matter, and they are consistent across the range [MED].

| Product | What is relevant to PanHalo | Conf. |
|---|---|---|
| **Ninja Crispi** (2025): glass containers plus a "PowerPod" heater/fan unit that docks on top | **The closest formal analogue**: a powered pod docking on glass. Lessons: (1) the pod is a calm, rounded, slightly tapered form, and the glass does the visual work; (2) the vessel is plain glass (the "it's just a dish" message), and all the technology is in one removable unit; (3) the controls are concentrated on the pod's top face; (4) the pod's base has a deliberate dark band where it meets the glass; (5) muted colour options. | Concept [MED]; exact dims and controls [LOW] |
| **Ninja Thirsti** | Colour-coded consumable pods; consumables are the colourful, branded part; the appliance stays neutral | [MED] |
| **Ninja Creami** | Tall, simple form, a handful of buttons with program names, a single-motion twist-lock bowl with a clear click. Teaches "lock = click plus visual alignment" | [MED] |
| **Ninja Sizzle / Foodi SmartLid** | Named mechanisms (SmartLid slider); one large physical control that changes the mode; features named on the box | [MED] |
| **Ninja FlexFlame** | Outdoor line; robust, outdoor CMF. Little relevance | [LOW] |
| **Shark FlexBreeze / TurboBlade** | Cordless fans: a matte body, one ring or bar of indicator LEDs, a few large buttons, and named features ("TurboBlade") | [LOW to MED] |
| **Shark NeverChange** (air purifier) | Turns the filter story into the headline ("never change the filter for 5 years"); washable pre-filter; a light that shows the filter state | [MED] |

**The SharkNinja formula, distilled:**
- **Mass-premium, not luxury.** Satin-to-matte plastics in grey or graphite, one metallic accent (brushed or chrome-look on the hero part), an occasional muted colour SKU. No exotic materials.
- **Every feature has a name** and appears on the box as a pictogram with two words. PanHalo should do the same: AirWash, Halo, AutoSense and so on (section 10).
- **Single obvious UI.** One dial or a few big buttons, LED arcs or bars for progress, a beep for confirmation.
- **Consumables and attachments are one-motion and tactile:** they click, they are keyed, and they are often colour-coded.
- **The product reads as "a tool that works" in a 3/4 hero shot:** a clear silhouette, a dominant mass, one detail that glows.

### 1.2 Reference brands: one transferable lesson each

| Brand | Transferable lesson for PanHalo |
|---|---|
| **Dyson** | Exposed engineering as ornament (the stainless basket seen through the glass is PanHalo's "cyclone"); airflow slots as the hero line (the Air Multiplier aperture); a strong colour pair (iron/nickel plus one accent). Do not copy the multi-colour plastics. |
| **Breville** | Brushed stainless with large, tactile controls; crisp radii; dials with clear detents and a premium feel. |
| **Balmuda** | Restraint: one material, one light, soft corners; the light is warm and dim. |
| **OXO** | Ergonomics first (Good Grips). Grips sized for arthritic hands; colour used for function. |
| **Joseph Joseph** | Colour-coded functions; clever nesting and storage. |
| **Our Place / Caraway** | Muted, food-styled palettes (sage, cream, terracotta); **packaging that becomes storage** (Caraway's magnetic rack and lid holder); a strong unboxing. |
| **HexClad / Made In** | Glass lids with stainless rim bands and stainless loop handles; "pro kitchen" vocabulary. |
| **Staub / Le Creuset** | The knob as a signature: a solid, heavy-looking, well-proportioned knob with a strong undercut (roughly 45 to 55 mm across [LOW]). Le Creuset's black phenolic versus stainless knob options show that a dark, heat-safe polymer knob reads as premium when its proportions are right. |
| **Fellow** | Matte black with one tactile dial and very small, precise light/LCD details; strict alignment. |
| **Muji** | Reduction; no visible fasteners; the product explains itself. |
| **Xiaomi / Mijia** | White or grey, one LED dot or ring, a perfectly centred circle. Very cheap to make and still reads as premium; consistent tooling quality is the reason. |

### 1.3 The Crispi analogy, and where PanHalo differs

Crispi: the pod sits **on top of** a vessel and blows down. PanHalo: the module sits **in a hole in** a dome, pulls up, and also has to be a lifting handle. So PanHalo needs (a) a grip the Crispi pod does not need and (b) a reason for the dark band at the base (it is the intake). The lesson to copy: **the module is visually one object, the glass is the hero, and the joint between them is a dark, deliberate shadow.**

---

## 2. Lids: premium detailing and ergonomics

### 2.1 How premium lids are detailed

| Detail | Common practice | PanHalo recommendation |
|---|---|---|
| Rim | **Stainless rim band** (rolled 0.4 to 0.5 mm 304 or 201 over a tempered glass edge) on fitted lids [MED]. **Silicone rim** on universal lids, stepped for several pan sizes | Keep silicone (the seal is a function), but slim the profile: a 2-step hollow rim about 12 to 16 mm wide, not the 40 mm brim in the CAD (which droops 2.3 mm and weighs 284 g). Option for production: a thin bead-blasted stainless band crimped on the glass edge, carrying a slim silicone step underneath. More premium, and the steel takes the gas-rim heat |
| Knob | 40 to 60 mm across, 25 to 40 mm tall, on a stainless stand-off or screwed through a 6 to 10 mm hole with a silicone washer [MED] | A 66 to 68 mm grip head, 14 mm or more of finger clearance under the lip |
| Steam vent | A 4 to 6 mm hole near the rim, or a notch in the rim band [MED] | **None.** The fan is the vent. Any vent breaks the inward-leak principle. Tell the user so in the manual. |
| Glass edge | Ground and arrissed (C-edge or pencil edge) | Pencil-edge the central hole and polish it; it is visible from above |
| Printed decoration | Logos screen-printed in ceramic enamel and fired during tempering [MED] | Frit band round the hole and the rim (section 9) |

### 2.2 Anthropometric inputs (all [MED] unless noted; ranges reflect population tables recalled from Pheasant "Bodyspace", ANSUR II and DINED)

| Quantity | 5th %ile female | 95th %ile male | Use |
|---|---|---|---|
| Hand breadth at the knuckles (metacarpal) | about 69 to 72 mm | about 92 to 97 mm | Bridge tunnel length of 88 mm or more |
| Hand length | about 160 to 165 mm | about 200 to 205 mm | Grasp span |
| Finger depth at the middle joint (PIP) | about 15 to 17 mm | about 21 to 24 mm | Clearance under a bridge |
| Fingertip depth (distal phalanx) | about 10 to 12 mm | about 14 to 16 mm | Clearance under a knob lip |
| Comfortable disc-grasp (claw from above) diameter | about 45 to 75 mm comfortable; above about 85 to 90 mm the grasp weakens fast for small hands [LOW] | | Grip head Ø 55 to 70 mm |
| Optimal power-grip (cylinder) diameter | 30 to 40 mm (range 25 to 50) [MED] | | Bridge bar section |
| Lateral (key) pinch strength | about 50 to 60 N | about 100 to 120 N | Friction check |
| Tip pinch strength | about 30 to 40 N | about 70 to 80 N | |
| Oven-mitt thickness per layer | about 6 to 12 mm [LOW] | | Clearance under the grip with a mitt: 25 to 35 mm |
| Eye height, standing | about 1.42 m | about 1.75 m | Halo viewing angle |

### 2.3 Lift check for a 1.2 kg lid

- **Weight:** W = 1.2 kg x 9.81 m/s2 = **11.8 N** [HIGH, arithmetic].
- **Friction-only grasp:** a two-sided pinch with a greasy friction coefficient mu of about 0.3 [LOW] needs F = W / (2 mu) = 11.8 / 0.6 = **19.6 N**, about 33 to 39 % of a small woman's maximum lateral pinch [corrected by auditor: 19.6 / 60 = 33 %, 19.6 / 50 = 39 %]. Too much for comfortable repeated use over a hot pan. With dry skin on a textured polymer (mu about 0.6) it would be 9.8 N, which is fine, but kitchen fingers are not dry.
- **Hook grasp (fingertips under a lip):** the fingers carry 11.8 N in bending, about 3 N per finger. Trivial. **Conclusion:** an undercut of 8 mm or more, radial, is mandatory. A smooth pebble or a straight-sided puck is not acceptable as the only grip [HIGH as a principle].
- **Centre of gravity:** glass 586 g at z about -27 (mid-rise), rim 150 to 280 g at about -57, basket and cartridge 136 g at -30, module 220 g at +25. Weighted CG about z = -21 mm. With the grip centred at z about +52, the lever arm is d of about 70 mm [MED, estimate].
- **Tilt moment** (the cook tilts the lid to let condensate run back into the pan, or holds it up as a shield): M = W d sin(theta) = 11.8 x 0.070 x sin 45 = **0.58 N·m**; 0.83 N·m when held vertical. On a 66 mm head the finger couple is F = M / D = 0.83 / 0.066 = **12.6 N**. Easy. On a 40 mm knob it would be 21 N. **A large head cuts the effort by about 40 %** [corrected by auditor: 12.6 vs 20.7 N is a 39 % reduction, not a halving].
- **Bayonet design load:** static 11.8 N; a hurried shake at 3 to 5 g gives 35 to 60 N; the tilt moment acts on the lugs as well. **Design the bayonet and the head joint for 200 N axial pull and 3 N·m bending without damage** (a safety factor of about 3 over the worst plausible use) [MED, engineering judgement]. The worst failure mode in this product is the glass dropping off the module over a hot pan.
- **One-hand lift comfort:** 1.2 kg at arm's length is comfortable for occasional lifting. Cast-iron lids of 2 to 2.5 kg are routinely lifted by knobs [MED]. It does not need two hands. **Target 1.1 kg** for comfort and shipping, mostly by slimming the rim.

### 2.4 Temperatures at the hand (from K09)

- Grip and knob: 30 to 37 C in use; 43 to 46 C after an hour of fan-off abuse; about 59 C in the gas abuse case (K09, model). The grasp limit for plastic is about 70 to 75 C, and for metal 55 C (UL 1026 type [MED]). **Grip in polymer. No exposed metal on any surface the hand holds.**
- Module top/shoulder (where the fingers rest under the head): 40 to 60 C; up to 80 C in gas abuse. Polymer, never stainless.
- Exhaust air: 57 to 63 C normal, up to 80 to 100 C on gas, humid (dew point 31 to 47 C, so it can condense on skin). **Keep the exhaust at least 25 to 30 mm below the finger zone and aim it outward and slightly up,** so that the plume rises outside the hand. With a 15 deg upward jet leaving at r = 63, z = 14, the plume reaches z = 45 only at r of about 63 + 31 / tan 15 = **180 mm**, far outside a hand gripping at r of 35 mm or less [MED, geometry]. [auditor note: D3 angles the slot at 12 deg, giving r of about 63 + 31 / tan 12 = 209 mm. This is a straight-line idealisation: a 4 mm slot jet at about 4 m/s loses its momentum within roughly 0.1 to 0.2 m and the 60 C humid air then rises by buoyancy, and the 88 to 103 C glass itself drives a convective plume that converges on the module. Measure air temperature and humidity at the grip, do not rely on the geometry.]
- Glass: 88 to 103 C. The fingers under the head must land on the module top, never on the glass. That means the module top must extend at least about 15 mm radially beyond the grip's undercut. All three directions meet this (module Ø 126 against grip Ø 66 to 68).

---

## 3. Vents, part lines and surfaces

### 3.1 Required areas and what they mean visually

| Opening | Requirement | Dimension at the module edge | Air speed |
|---|---|---|---|
| Intake shadow gap (360 deg) | 18 cm2 or more net | Throat at r = 59, 5.5 mm high, 6 struts x 4 mm: (2 pi x 59 - 24) x 5.5 = **19.1 cm2** | 5 L/s / 19.1 cm2 = 2.6 m/s; boost 3.9 m/s |
| Exhaust slot (360 deg) | 12 cm2 or more net | r = 63, 4 mm high, 8 struts x 3 mm: (2 pi x 63 - 24) x 4 = **14.9 cm2** [corrected by auditor: the D1/D3 profiles put the slot at r = 59 (inset), giving (2 pi x 59 - 24) x 4 = 13.9 cm2, and about 13.6 cm2 normal to a 12 deg up-angled flow; still above 12 cm2] | about 5.5 L/s at 60 C / 14.9 cm2 = 3.7 m/s; boost about 5.6 m/s [auditor: at 13.6 to 13.9 cm2 it is about 4.0 m/s, boost about 6 m/s] |

[HIGH as arithmetic.] A 5.5 mm intake is far bigger than a cosmetic shadow gap (0.6 to 1 mm). It has to be **designed as a "float line"**: the skirt overhangs, so the opening faces down at the glass and reads as a dark band of shadow under the module. The module then appears to hover over the glass, the Dyson/Balmuda floating effect. Do not let the user see into it: the skirt lip should sit about 2 to 3 mm lower than the throat roof, and the struts should be set back at least 4 mm from the lip.

**Re-ingestion of exhaust into the intake is harmless.** The exhaust is post-filter air. If 10 to 20 % of it is re-ingested, the make-up air rises a few kelvin in temperature and the dome flow is unchanged. Keep at least 5 to 6 mm of vertical separation, a downward-facing intake and an upward/outward-angled exhaust, and do not spend design effort on it beyond that.

### 3.2 Vent styles compared

| Style | Looks | Cleans | Pressure loss | Verdict |
|---|---|---|---|---|
| **Continuous 360 deg slot** with recessed struts | Most premium if the slot is uniform (gap tolerance +/-0.15 mm or better) and the struts are invisible | Wipe; nothing to trap grease | Lowest (K = about 1.5 on the slot speed, per the model) | **Use for both intake and exhaust** |
| Micro-perforated metal band (0.8 to 1.5 mm holes, 20 to 35 % open) | Premium (B&O, Bose, Dyson) | Holes trap grease; wipe-only module | For 12 cm2 net at 30 % open: 40 cm2 gross, a 10 mm tall band all the way round; higher loss and a risk of whistle | Only as decoration; no. And stainless on the module fails the casual-contact temperature limit in abuse (K09) |
| Radial slots in the top face | Reads as a hair dryer or a cheap fan grille | Collects spills from above | | **Avoid** |
| Directional (rear) exhaust | Hides the vent | | | Round lid, random orientation: no real "rear". Avoid unless the bridge (D2) defines an orientation |

### 3.3 Part lines and shadow gaps (moulded-part practice [MED])

- **Flush part line:** gap 0.1 to 0.2 mm, step 0.05 mm or less. Hard to hold at a 120 mm diameter across two tools and two materials. Use only inside one tool's family.
- **Deliberate shadow gap:** 0.6 to 1.0 mm wide, at least twice as deep as wide. It hides tolerance and colour mismatch, and it **reads as intentional**. Use it wherever two materials meet (PPS base to PBT body, body to light pipe).
- **Best of all: hide the part line in a functional opening** (the exhaust slot) or **under an overhang** (the head's underside). The recommended direction does both, so only the halo ring is a visible joint.
- **Gap consistency matters more than gap size.** A gap that changes from 0.6 mm to 1.2 mm round a circle is the most visible defect in round products. Concentricity tolerance is about 0.1 to 0.15 mm on the diameters that form gaps.

### 3.4 Draft angles

| Surface | Minimum draft [MED] | Design consequence |
|---|---|---|
| Polished / SPI-A2 | 0.5 deg | |
| Light texture (VDI 3400 ref. 21 to 24, MT-11000 class) | 1 to 1.5 deg | |
| Medium texture (VDI 27 to 30) | 2 to 3 deg | |
| Rule of thumb | 1 deg plus 1 deg per 0.025 mm of texture depth | |

**Design the draft into the form.** A "cylindrical" body with 1.5 deg of draft looks slightly conical and accidental. A body with a deliberate 4 to 6 deg taper hides it completely. Every direction below uses a taper or a concave flare, so the draft disappears. **Vertical flutes on the grip** (parallel to the draw direction) cost no side actions. Knurling or diamond patterns would need side actions or unscrewing cores.

### 3.5 Fingerprints and kitchen grease

- **Deep matte black (VDI 30 and up) shows greasy fingers as glossy patches** ("burnishing"), and it gets worse with use. Gloss black shows every fingerprint and every swirl. **Mid-dark warm graphite with a fine texture (VDI 24 to 27) hides both best** [MED].
- **Soft-touch paint** turns sticky with kitchen oils (K09 also says this). **SEBS-based TPE overmoulds swell with cooking oils** [MED]. Liquid silicone rubber (LSR) is oil-tolerant but picks up lint. So: **hard textured PBT on the grip, with geometry (flutes, undercut) doing the work.**
- **Stainless:** bead-blasted or brushed #4 hides fingerprints. Mirror finishes show everything. An anti-fingerprint clear coat is common on appliances, but check its dishwasher durability before relying on it [LOW].
- **Glass-filled PBT** can show fibre "bloom" on the surface. For cosmetic shells use unfilled or low-fill (15 % or less) FR-PBT, or a PC/PBT blend, with a texture that hides flow lines [MED]. PPS-GF only comes in natural or black [MED], so **put PPS only where it reads as shadow** (the base ring inside the float line).

---

## 4. Halo ring: the light UI

### 4.1 Where the eye is

Hob surface about 0.90 m, plus pan and lid about 0.12 m, puts the top of the module at about 1.02 m. Eye height is about 1.42 to 1.75 m (5th female to 95th male), so the eye is 0.40 to 0.73 m above the module. Standing 0.35 to 0.55 m from the hob centre gives a **viewing depression angle of about 36 to 64 deg, 50 deg typical** [MED, geometry]. [corrected by auditor: pan wall (about 0.05 m) + dome rise (0.055 m) + module (0.064 m), plus a gas grate, put the module top nearer 1.07 to 1.10 m, so the eye is 0.32 to 0.68 m above it and the range is about 30 to 63 deg; on a back burner 0.6 to 0.75 m away it falls to about 25 deg. The top-face conclusion still holds.] The top face of the grip is the most visible surface on the lid. A vertical band low on the side is foreshortened, and an overhang hides it. (Check: at 50 deg, a waist point recessed 8 mm under a head edge would need the line of sight to clear 9.5 mm of rise, so it is hidden.)

**Conclusion: put the halo on the top face of the grip (D1, D3) or on the module's top deck around the bridge feet (D2).** The draft's halo under the cap must move.

### 4.2 Construction

| Item | Spec | Conf. |
|---|---|---|
| Ring diameter | 52 to 56 mm mean on a 66 to 68 mm head (6 to 7 mm land outside it, so an inverted lid rests on hard plastic, not on the light pipe) | design. [auditor: the D1/D3 profiles start the R5/R6 top-edge radius at r 27.5 to 28, so at Ø 54 the halo sits right on the edge tangent and there is no flat land; see section 9] |
| Visible width | 2.0 to 2.5 mm | design |
| Light pipe | Opal or diffuse PC (an LED diffusion grade, for example of the Makrolon "LED" family), 3 to 4 mm wide, 6 to 8 mm from LED to exit face; inner surface textured, top face lightly textured | [MED] family; grade [LOW] |
| LED count | Circumference about 170 mm; pitch at most 3 to 4 x the pipe depth gives 21 mm, so **8 LEDs** (12 for a premium feel or for arc animation) | [MED] rule of thumb. [corrected by auditor: use **12** as the baseline. The state table needs 1/3 and 2/3 arcs, which 8 LEDs cannot show (2.67 and 5.33 LEDs), and a pitch of 3 x depth in a 3 to 4 mm wide pipe is unlikely to reach 70 % uniformity; about 2 x depth (14 mm pitch, 12 LEDs) is safer. Doubtful, verify on a mock-up] |
| Uniformity target | min/max at least 70 % round the ring; no visible hot spots from the 50 deg view | [MED] |
| LEDs, prototype | Addressable RGB(W) side- or top-emitting: WS2812B-2020 (2.0 x 2.0 mm) or SK6812-mini-E; a custom ring PCB 58 mm OD / 46 mm ID from JLCPCB, or an off-the-shelf ring (NeoPixel 16-ring about 44.5 mm OD; 24-ring about 65.6 mm OD) | Parts [MED]; ring dims [LOW] |
| LEDs, production | Discrete white (3,000 to 4,000 K) plus amber, about 8 + 4 parts, driven by the MCU through a small LED driver or GPIO with PWM | [MED] |
| Brightness | 2 levels driven by an ambient light sensor (optional): about 300 to 600 cd/m2 in a bright kitchen, about 50 to 100 at night. Average LED power 30 mW or less in normal mode (K04 budgets 0.25 W for all electronics and LEDs) | [LOW] numbers; principle [MED]. [auditor: addressable WS2812-type LEDs draw roughly 0.5 to 1 mA each even when dark (recalled, verify); 8 to 12 of them idle near 20 to 50 mW, so power-gate the ring. They also want 3.7 V or more, at or above a single Li cell's mid-discharge voltage, so feed them from a boost rail or accept colour shift] |
| Light sealing | Black (opaque) PBT walls on both sides of the pipe; a 0.6 mm shadow gap each side; no light bleed into the shell | [HIGH] as practice |
| Temperature | The grip head is below 45 C in use, so PC is comfortable (HDT about 130 C) | [HIGH] |

**Dead-front icons** (invisible until lit) for **battery** and **filter**, 4 to 5 mm high, laser-etched through dark paint on a 0.6 to 0.8 mm translucent window, or micro-perforated. Two icons remove the need to encode those states in colour. Prototype: a laser-etched painted acrylic insert.

### 4.3 States: colour plus pattern (never colour alone)

Colour-vision deficiency affects about 8 % of men (mostly red-green) [HIGH]. **State is carried by arc length and motion first, colour second.** Use only white and amber, plus red-orange for faults. All blinking at 2 Hz or slower (the flash limit is 3 flashes per second, from WCAG 2.3.1 [HIGH]). Every transition fades over 300 to 600 ms with ease-in/out; hard on/off looks cheap.

| State | Light | Sound (optional piezo, mutable) |
|---|---|---|
| Off / asleep | Dark | |
| Wake (button tap) | White sweep once round the ring (0.6 s), then the current mode | Soft tick |
| **Auto** (default) | White arc whose length tracks the current fan speed; a very slow breathe (4 s period, 60 to 100 % brightness) means "thinking for you" | |
| Low / Normal | Steady white arc, 1/3 / 2/3 of the ring | |
| Boost | Full white ring, brighter; the arc counts down the boost time-out (for example 5 min) | Double tick |
| Cool-down run-on | White arc retracting slowly (a countdown), dimmer | |
| HeatGuard (fan woke by itself because the lid is hot) | Slow white pulse, full ring | |
| Charging | Amber arc filling to the state of charge, with the leading segment gently pulsing | |
| Charged | Full white ring for 10 s, then off | |
| Low battery (under 15 %) | Battery icon amber, plus 2 slow amber pulses every 10 s | |
| Critical battery (under 5 %) | Battery icon blinks amber at 1 Hz; the fan drops to Low | 3 beeps once |
| Filter due | Filter icon amber steady at each wake; 3 amber pulses of the ring on wake | 1 beep on wake |
| No cartridge detected | Filter icon blinks amber; the fan will not go above Low | |
| Fault / over-temperature | Red-orange (about 610 to 620 nm), 2 Hz blink of the whole ring; the fan goes to its safe state | Repeating triple beep |

**Controls:** one button under the centre of the top face (the cap is the button, about 30 to 34 mm, with a snap dome of 250 to 350 gf and 0.3 mm travel [MED]). Tap = wake / cycle Auto, Low, Normal, Boost. Hold 2 s = off. Hold 5 s with the module just reinstalled = "new filter" reset. Recess the button 0.8 mm below the outer land, so an inverted lid resting on its grip does not press it, and also ignore presses while the accelerometer (if fitted, under $0.50 [LOW]) reports the lid inverted.

**Do not use a rotating dial.** The module twists off, so a dial would teach the user that twisting is normal on this product.

---

## 5. Filter swap

The current design: twist off the module, lift out the cartridge from the top of the basket, drop in a new one, refit the module. Make each step a "moment".

1. **Release: push-and-twist bayonet** (the medicine-cap principle). Three lugs; when the module is fitted, the lid's own weight (and a wave spring or the gasket's compression of 1.5 to 2.5 mm) pulls the lugs up into **notches**, so it **cannot rotate under load**. To release, push the module down 2 mm and turn it 30 deg. Detent click at both ends. Release torque 0.5 to 1.0 N·m. This makes it impossible to unlock the glass by twisting while lifting, which is the single most important safety detail in the ID [MED, engineering judgement].
2. **Alignment marks:** a small engraved dot on the module skirt and a matching frit dot at the glass hole. Lock = dot to dot. A second "open" dot 30 deg away.
3. **Cartridge:** round, so not keyed; it drops in either way round. A fold-flat **pull ring** or two finger notches on its top rim. An integrated silicone lip on the top edge seals when the module presses on it (axial compression seal), so **fitting the module completes the seal** and there is no separate step.
4. **Colour cue:** the cartridge frame is the **only coloured part** in the product (the palette accent, section 8). Seeing "the colour" = seeing the filter. A printed "replace by" box on the frame for a date.
5. **Presence detection:** a small magnet (for example Ø 6 x 2 mm N42) in the cartridge frame, a Hall sensor in the module above it [MED]. No cartridge means amber icon and fan capped at Low. **Life reset:** after the module is refitted (Hall on the bayonet, or on the cartridge magnet going away and coming back), the filter icon lights amber for 10 s: hold the button 5 s = new filter; do nothing = same filter. No NFC chips and no DRM: they cost goodwill, and NFC works poorly next to a stainless basket [MED].
6. **Packaging of refills:** each cartridge sealed in a resealable foil or metallised bag (carbon adsorbs odours from cardboard), 2- or 3-packs in a flat box shaped like the product box.
7. **Temperature:** the cartridge can be at 60 to 85 C straight after cooking (K09). The run-on cool-down plus a manual note: "swap when the halo is dark".

---

## 6. What makes hardware look cheap (and the fix)

| Cheap signal | Fix for PanHalo |
|---|---|
| Stacked layers of different diameters (V1 and the V2 draft) | One continuous profile, three bands at most |
| Every edge with the same big fillet ("blobby") | Mix crisp 0.5 to 1 mm edges on the planes with soft 5 to 8 mm radii on the grip; G2-continuous hero surfaces |
| Visible screws, stickers, moulded-in warnings on hero faces | Screws under the head or inside the bayonet; regulatory marks on the underside of the module (dark on dark) |
| Mismatched blacks (PPS, PBT, PC from different suppliers, different textures) | Different resins only across shadow gaps; one master colour plaque; the same texture on all body parts from one tool shop |
| Sink marks over ribs and bosses, knit lines, gate marks on visible faces | Ribs at 50 to 60 % of the wall, 2.0 to 2.5 mm walls; gates hidden in the slot or under the head [MED] |
| Uneven gaps round a circle | Concentric datums; tolerance stacks checked at 0.1 to 0.15 mm |
| LED hot spots, light bleed, harsh blue LEDs, blink-on/blink-off | Section 4 |
| Rattles, a module that wobbles on the glass, a hollow click | Gasket preload so the module is rock-solid; a damped, heavy-sounding snap dome |
| Chrome-plated plastic, fake metal | Real stainless where metal appears; otherwise honest plastic |
| Floppy silicone | A slim, stiff, hollow rim; no 40 mm brim |
| Too many lights, too many buttons, a mode wheel | One button, one ring, two icons |
| A plastic dome (scratches, yellows) | Tempered glass (K09) |

---

## 7. Three silhouette directions

### 7.0 Common internal stack (all three directions)

| z (mm) | What | Notes |
|---|---|---|
| -50 to -34 | Basket tray (solid) and perforated band, 16 mm tall plenum below the cartridge | Tray bottom at **z -50 or higher**. The rim seating plane is about z -55 to -60, so the lid can stand rim-down on a counter. About 55 mm above the floor of a 50 mm-deep pan |
| -32 to -6 | Cartridge Ø 92 x 26 mm (88 to 96 x 25 to 28 allowed), sits on the basket hem | Grease mesh on the inside of the band |
| -8 to +2.4 | Stainless collar and gaskets in the Ø 106 to 110 hole; air-wash annulus r 53.3 to 57 | per CAD |
| 0 to 6 | Intake channel from the float line at r 59 to 63, inward to the annulus | 19.1 cm2 throat |
| 0 to 2 | Fan deck (PPS-GF), with a bell-mouth over the cartridge, stepped up to z 7 at r 52 to roof the intake channel | |
| 1 to 19 | Fan: Ø 80 x 18 mm (75 to 85 x 15 to 20), scroll-less backward-curved impeller discharging into an annular plenum r 41 to 60, z 7 to 20 | |
| 11 to 17 | 360 deg exhaust slot (4 mm, 14.9 cm2), angled up about 10 to 15 deg | Part line hidden in the slot |
| 20 to 24 | Top of the fan chamber; PCB 30 x 45 can sit here (D2, D3) | |
| Above 24 | Grip, cell, halo, button: differs by direction | |

Cell choice: an **18650 does not fit a grip head of reasonable size laid horizontally** (65 mm long plus walls needs a 72 mm or larger head). All three directions therefore use the **flat prismatic cell (10 x 34 x 50 mm)** in the grip. Its diagonal is 60.5 mm, so it fits inside a 64 mm inner diameter. [corrected by auditor: tag lowered to doubtful. The D3 head is not a 64 x 16 mm cylinder: with a 2.2 mm wall, the inner diameter is 63.6 mm only at z 48 and is 60.5 mm or more over only about z 47.5 to 59 (about 11 mm), because the underside and the R6 top edge pull in. The 10 mm cell fits that window with almost nothing to spare, and the LED board, snap dome and cell holder (stacked at 16 mm in the text) do not fit above it. Check in CAD with the real inner profile, cell tolerance and swelling allowance.] Keep the 18650 for the prototype only if the prismatic cell's protection circuit and charging profile cannot be sourced in time (K08).

### 7.1 D1 "Crown": low puck plus centred mushroom knob

**Idea:** the grammar of a classic lid knob, enlarged and made exact. A calm tapered drum with a floating base, carrying a substantial knob on a slim neck.

**Revolve profile (r, z), from the glass up:**

| Point | r | z | Note |
|---|---|---|---|
| P1 | 63.0 | 6.0 | Skirt lip, R1.0 edge; the float line under it |
| P2 | 63.0 | 11.0 | Lower band (PPS base ring, dark) |
| P3 | 59.0 | 11.0 to 15.0 | Exhaust slot (inset 4 mm, 4 mm tall) |
| P4 | 63.0 | 15.0 | Body starts (PBT shell) |
| P5 | 61.5 | 25.0 | 5 deg taper |
| P6 | 55.0 | 28.0 | Shoulder, R6 |
| P7 | 26.0 | 30.0 | Top deck, rising 4 deg inward (sheds spills outward) |
| P8 | 22.0 | 32.0 | Concave R4 into the neck |
| P9 | 22.0 | 42.0 | Neck Ø 44 |
| P10 | 31.0 | 44.0 | Head underside, R3 |
| P11 | 33.0 | 47.0 | Head maximum Ø 66 |
| P12 | 32.5 | 57.0 | Head side, 2 deg draft, 64 vertical flutes 0.4 mm deep |
| P13 | 27.5 | 61.5 | Top edge R5 |
| P14 | 0.0 | 62.5 | Top face, 1 mm crown; button Ø 32 recessed 0.8 mm; halo Ø 54 |

**Height above the glass 62.5 mm.** Undercut 11 mm radial; finger clearance under the head 14 mm (z 30 to 44).

- **Components:** fan and plenum in the drum; PCB 30 x 45 flat in the drum top (z 20 to 26) or in the head; prismatic cell in the head (inner Ø 62 x 17 mm: cell 10, PCB/LED board 5, clearance 2); USB-C in the neck side, facing outward and down, with a silicone flap, or on the head's underside (hidden).
- **Grip:** claw grasp of the Ø 66 head; fingertips hook under a 3 mm-radius underside; oven mitt works (a claw grab of the head).
- **Vents:** float-line intake; slot exhaust at z 11 to 15.
- **Halo:** top face, Ø 54.
- **Parts and part lines:** (1) PPS-GF base ring and fan deck (dark, hidden in the float line and slot); (2) PBT body shell from the slot top to the neck; (3) PBT head (two halves joined under the lip, the joint invisible from above); (4) top cap = button plus light pipe plus icon window. Visible lines: slot (functional), halo (deliberate). That is 3 bands in elevation: float line, drum, knob.
- **CMF:** graphite drum, graphite head with flutes, opal halo.
- **Risks:** it still reads as "drum plus knob" (two stacked forms), less distinctive, and closest to the V1/V2 critique. The neck catches grease (R4 minimum fillet, wipe-able).

### 7.2 D2 "Arc": low puck plus slim bridge handle

**Idea:** a flat glowing disc with a single arched handle across it. Graphic, and the most secure grip.

**Puck revolve (r, z):** P1 (63, 6.0) lip; P2 (63, 11.0); slot r 59, z 11 to 15; P4 (63, 15.0); P5 (62, 21.0) 10 deg taper; P6 (56, 24.0) R5 shoulder; P7 (0, 24.5) almost flat top with a 0.5 mm crown. Halo ring Ø 100 to 104 in the top deck, 2.5 mm wide.

**Bridge (section along its axis x; width y):**

| Element | Dimension |
|---|---|
| Legs | at x = +/-44 to +/-54; 26 mm wide (y); rise from z 24 to 50 with R10 inner fillets |
| Tunnel (clear) | x -44 to +44 (**88 mm**), z 24 to 50 (**26 mm**) |
| Bar | z 50 to 64 (14 mm) x 38 mm wide (y), super-elliptical section, R6 edges; overall length 108 mm; top arched +1.5 mm at the centre |

**Height above the glass 65.5 mm** (at the upper limit). The prismatic cell sits in the bar (inner 34.4 x 10.4 mm). The PCB lies flat under the puck's top (z 20 to 24); wiring runs through one leg. USB-C at the end of one leg, facing outward.

- **Grip:** a 4-finger power grip through the tunnel; the bar acts as a strap. 26 mm clear fits a 95th-percentile male finger (21 to 24 mm) **only with bare hands**. An oven mitt needs 35 mm or more, which would take the height to 75 mm.
- **Vents:** as D1.
- **Halo:** a Ø 100 ring on the deck, framing the bridge's feet. Most visible and most dramatic, but partly shadowed by the bar from some angles.
- **Parts:** base ring; puck shell; top deck with the light pipe; bridge in 2 halves (PBT) with a stainless or GF insert for stiffness (bar span 88 mm; 60 N lift plus a pry load if the lid is lifted by one end of the bar).
- **CMF:** graphite puck, bridge in graphite or bead-blasted stainless-look *cover* over a PBT core. Stainless on the bar itself is only acceptable with a polymer grip face (K09: metal grasp limit 55 C, gas abuse about 59 C).
- **Risks:** not axisymmetric (more tooling, more parts, the cell wiring crosses a joint); it defines an orientation that conflicts with the twist-off (the bridge rotates 30 deg at each swap); the bar is the obvious lever and puts bending and pry loads into the bayonet; a mitt does not fit; tallest of the three. Distinctive, and the best bare-hand grip.

### 7.3 D3 "Lantern": one flared form (recommended)

**Idea:** a single continuous revolve, like a chess pawn or a lantern. A skirt floating on a shadow, a concave trumpet that hides the exhaust in its base, and a generous grip head whose top face holds the halo. No visible stacking: the eye reads one object rising out of the glass.

**Revolve profile (r, z), from the glass up:**

| Point | r | z | Note |
|---|---|---|---|
| P1 | 64.0 | 5.5 | Skirt lip, R1.5 (float line under it: 5.5 to 8 mm of shadow on the sloping glass) |
| P2 | 64.0 | 11.0 | Skirt band, vertical (dark PPS base ring) |
| P3 | 59.0 | 11.0 to 15.0 | Exhaust slot, inset 5 mm, angled up 12 deg |
| P4 | 63.5 | 15.0 | Trumpet starts (PBT); G2 blend |
| P5 | 60.0 | 21.0 | |
| P6 | 50.0 | 26.5 | |
| P7 | 40.0 | 30.0 | Finger saddle |
| P8 | 31.0 | 34.5 | |
| P9 | 25.5 | 40.0 | Waist, minimum Ø 51 (R14 concave in section) |
| P10 | 26.0 | 43.0 | Head underside starts; part line hidden here |
| P11 | 31.0 | 45.0 | R3 |
| P12 | 34.0 | 48.0 | Head maximum Ø 68 |
| P13 | 33.6 | 57.0 | Head side: 2.5 deg, 72 vertical micro-flutes (0.4 mm deep, pitch 3 mm) from z 48 to 57 |
| P14 | 28.0 | 62.5 | Top edge R6 |
| P15 | 0.0 | 63.5 | Top face, 1 mm crown; button Ø 32 recessed 0.8 mm; halo Ø 54 |

**Height above the glass 63.5 mm.** Undercut 8.5 mm radial (head Ø 68 against waist Ø 51). Finger clearance from the saddle surface to the head underside: 10 to 16 mm (at r 31 the trumpet is at z 34.5 and the head underside at about 45, so 10.5 mm; at r 26 it is 14 to 16 mm). [corrected by auditor: at r 26 the trumpet is at about z 39.5 and the head underside at z 43, so the gap is only about **3.5 mm**. About 15 mm is reached only at the head edge (r 34: trumpet about z 33, head z 48). The pocket is a wedge narrowing from 15 mm to 3.5 mm, so the fingertip gets about 3 to 5 mm of hook under the head, against 10 to 16 mm of fingertip depth (section 2.2). This misses the 12 to 14 mm clearance and 9 to 11 mm undercut set in the summary; D1 (11 mm undercut, 14 mm clearance) meets them.] If testing shows small fingers want more, drop P7 and P8 by 2 to 3 mm; this costs nothing in height.

Proportions: total-module height / skirt diameter = 63.5 / 128 = 0.50; head / skirt diameter = 68 / 128 = 0.53; skirt / dome diameter = 128 / 300 = 0.43. Seen from the side, the module is about as tall as the dome rises (55 mm), which balances the silhouette.

- **Components:** fan in the base; the trumpet interior (z 20 to 40, r up to 55) is the **exhaust/acoustic plenum** and holds the PCB 30 x 45 flat at z 22 to 27 (its 54 mm diagonal fits inside r 27 or more). The trumpet volume can carry a thin acoustic liner (K04: a lined exhaust is worth 3 to 6 dB). The prismatic cell sits in the head (inner Ø 64, z 45 to 61 = 16 mm: cell 10 + LED board 1.6 + snap dome and clearances 4). USB-C on the head's underside, pointing down and outward under the overhang: invisible from above, plugged in at the counter.
- **Grip:** claw grasp of the Ø 68 head, fingertips under the head; the trumpet's concave surface is a natural saddle for the finger pads (polymer, 40 to 60 C). Mitt: claw grasp of the head works. [auditor: unproven. Section 2.2 asks for 25 to 35 mm of clearance under the grip with a mitt, and D3 offers 3.5 to 15 mm, so a mitt grasp is friction-only, which section 2.3 calls unacceptable. Also, the saddle is 40 to 60 C in use but up to 80 C in gas abuse (section 2.4), above the 70 to 75 C polymer limit used here. Test it.] The hand is at z 40 to 65, r 35 or less; the exhaust plume at r over 63 rises outward and clears it (section 2.4).
- **Vents:** float-line intake; the exhaust slot sits in the dark skirt band, almost invisible.
- **Halo:** top face, Ø 54. Optional "dome glow": a second ring of 4 to 6 LEDs on the underside of the fan deck pointing down the air-wash annulus, lighting the glass from inside along the deflector. A delight feature, but the LEDs would sit on the warm side (60 to 85 C); test LED life and hold it in reserve [LOW].
- **Parts and part lines:** (1) PPS-GF base ring and fan deck, dark (all of it in the shadow band); (2) PBT trumpet, one moulding from the slot top to the waist, gated inside the slot; (3) PBT head lower shell joined at P10 (hidden under the head); (4) top cap = PC light pipe plus button plus icon window, with 0.6 mm shadow gaps either side of the halo. Visible lines from the cook's position: **one** (the halo). Bands in elevation: three (float line plus dark skirt, trumpet, head).
- **Draft:** the trumpet's flare is self-drafting (at least 20 deg everywhere except at the waist, where the concave section is moulded in a two-plate split at P10). The head side has 2.5 deg. No side actions needed. The trumpet is a single pull. [MED]
- **CMF:** palette A (section 8).
- **Risks:** the concave waist collects splashes (R14 section, wipe-able; no crevices); the head joint must take 200 N and 3 N·m (screw bosses inside, on the axis, plus a snap ring); the large concave surface shows sink and flow lines if the wall is uneven (keep 2.2 mm +/-0.2 everywhere); colour match across the trumpet and head (same resin, same tool shop).

### 7.4 Ranking

Scores 1 to 5, design judgement.

| Criterion | D1 Crown | D2 Arc | D3 Lantern |
|---|---|---|---|
| Elegance (one object, not stacked; 3/4 silhouette) | 3.5 | 3.5 | **4.5** |
| Ergonomics (1.2 kg lift, small hands, mitt, hand out of the exhaust) | 4.0 | 4.5 bare / 2.5 mitt, so 3.5 | **4.0** |
| Manufacturability (axisymmetric, part count, tolerances, tooling) | **4.5** | 2.5 | 4.0 |
| Brand distinctiveness (a silhouette you could recognise in black) | 2.5 | 4.0 | **4.5** |
| Fit with the twist-off and the halo | 4.0 | 2.5 | **4.5** |
| **Total (25)** | 18.5 | 16.0 | **21.5** |

**Recommendation: D3 "Lantern"**, with D1's head and neck as the fallback if testing shows small hands need more finger clearance. The two directions share the base, fan, plenum, bayonet and head internals, so the founder can print both on the same internals and choose with users. Drop D2 unless user tests show the claw grip fails.

---

## 8. CMF palettes

(RAL and Pantone references are approximate descriptions to start colour development; they are not matched values [LOW].)

| | Palette A "Graphite & Steel" (hero, launch) | Palette B "Stone" | Palette C "Deep Sage" |
|---|---|---|---|
| Body (trumpet, head) | Warm graphite, about RAL 7021 Black grey / Pantone Black 7 C territory, VDI 24 to 27 texture | Warm light grey, about RAL 7044 Silk grey / Pantone Warm Gray 2 C; head in graphite | Muted deep sage, about Pantone 5605 C / 5615 C territory; head graphite |
| Base ring (in shadow) | Black PPS | Black PPS | Black PPS |
| Metal | Bead-blasted 304 collar and basket | Brushed #4 304 | Bead-blasted 304 (champagne PVD on the visible collar ring as a premium SKU only, if its dishwasher durability is proven [LOW]) |
| Halo | Opal white, 3,500 to 4,000 K | Opal white | Warm white 3,000 K |
| Glass frit band | Graphite | Warm grey | Graphite |
| Accent = cartridge frame | Ember orange (about Pantone 1655 C) | Graphite with an orange pull tab | Cream (about Pantone 9224 C) |
| Notes | Hides grease best; matches cookware and most hobs | Light polymers can yellow with heat and with smoke over time: put light colours only on parts that stay below about 50 C, and do a 500 h, 85 C colour-shift test [MED] | The "Our Place / Caraway" market; good second SKU |

---

## 9. Dome, rim and the visible basket

**Dome:**
- Tempered soda-lime, 3.2 mm (K09), pencil-edged and polished central hole.
- **Ceramic frit band, on the outer surface** (no food-contact question; fired during tempering, as on oven doors and car glass [MED]): about 14 mm round the hole (hides the top gasket, clamp ring and collar flange from above and through the glass), and about 10 mm at the outer edge (hides the silicone overlap). Optionally a dot-gradient fade at its inner edge (the automotive look). Frit lowers the strength of the printed surface noticeably (roughly 30 to 50 % in some sources [LOW]). Check the impact-test margin with the glass supplier.
- Small frit alignment dot at the hole (for the bayonet "lock" mark) and the brand mark in a single small word near the rim, not a logo panel.
- **Rim:** slim, hollow, two-step silicone (12 to 16 mm visible), in graphite or dark grey, not black-black (which shows white mineral residue from dishwashers). Production upgrade: bead-blasted stainless band on the glass edge with the slim silicone step beneath it.

**Visible basket (seen through the glass at about 50 deg):**
- Bead-blasted or electropolished 304; never mirror (it shows baked oil and heat tint).
- The perforated band framed by two plain bands about 3 mm tall; holes on a precise hexagonal pitch, rows aligned with the axis (straight vertical rows read as intentional; staggered random looks like a strainer from a dollar store).
- Rolled 2 mm bead on the tray lip; seams clinched or laser-welded on the inside, no spot-weld marks facing out.
- Cartridge hidden inside the basket (only the mesh is seen). The tray's underside is the most visible surface from a low angle: plain, domed slightly downward (sheds condensate to its centre and stiffens it).
- **Rim-down rule:** tray bottom at least 5 mm above the rim seating plane, so the lid can stand rim-down on a counter. Second rest position: inverted on the grip (the 6 to 7 mm hard land outside the halo, a 68 mm head; stable to about 17 deg tilt before the rim touches the counter [MED, geometry]). [corrected by auditor: the D3 profile has no flat land outside the halo. The R6 top edge starts at r 28, which is the halo's outer edge, and the 1 mm crown makes the highest ring the area just outside the button recess (r about 16 to 17). Inverted, the CG is about 85 mm above the counter (63.5 + about 21), so the tipping angle is about atan(17 / 85) = 11 deg (about 22 deg even with a full 34 mm radius land). The rim would only reach the counter at about 45 deg, so the lid tips over first. Either give the head a flat or raised outer land and check the tipping angle, or do not offer inverted-on-grip as a rest position.] **Stepped rims:** on a universal stepped rim, the lowest point is usually the innermost (smallest-pan) step, so measure the 5 mm rule from that step, not from the outer seat [auditor].

---

## 10. Feature names

Candidates, in the SharkNinja manner of two-word pictogram callouts. **All need trademark clearance; "Halo" and "AirWash" are common words and may well be registered in kitchen-appliance or air-treatment classes** [LOW].

| Feature | Name ideas |
|---|---|
| Make-up air curtain on the glass | **AirWash**, ClearView Curtain |
| Light ring UI | **Halo**, Halo Ring |
| NTC auto speed | **AutoSense**, SmokeSense |
| Run-on after cooking | CoolDown |
| Wake on heat | **HeatGuard** |
| Staged filter | **3-Stage SmokeStop Filter**, FreshStack |
| Push-twist bayonet | **TwistLock** |
| Module | the HaloCore / the Lantern (avoid "Pod", which is Ninja's "PowerPod" territory) |
| Universal rim | FlexFit Rim (check: "Flex" is used across Shark's range) |

---

## 11. Unboxing at $79 to $99

- **Box:** a printed retail box (hero shot of a steak searing under a clear dome, no smoke) that is also the shipper (Amazon "ships in own container"), about 345 x 345 x 140 mm. Moulded-pulp tray, no EPS. Must pass ISTA 3A / Amazon SIOC drop testing with 3.2 mm glass [MED]. Box cost about $2.5 to $4 at 1,000 [LOW] (K12 owns the number).
- **Contents:** lid fully assembled with the module fitted; **the first cartridge sealed in its own foil bag**, so the first act of ownership is the filter ritual and the user learns the swap on day one; USB-C to USB-C cable (no charger, acceptable at this price if the box says so); a quick-start card with 3 pictograms; a small "Sear without smoke" recipe card set (steak, salmon skin, smash burgers, bacon, stir-fry), the Ninja "inspiration guide" move.
- **A spare cartridge in the box** costs about $2 to $3 landed [LOW] and lifts perceived value more than any packaging finish. Recommended at $79 and above.
- **First power-on:** shipped at a part charge (K11 sets the shipping state of charge [LOW]); halo welcome sweep on first button press.
- **Feel at first touch:** module rock-solid on the glass, no rattle; button with a crisp, damped click; detents on the bayonet you can feel and hear.

---

## 12. Prototype and production recommendations

**Prototype (now, hand-built):**
1. Print **D3 and D1** on the same internals: base ring and fan deck in PPS-CF or another high-temperature filament per K09 (or machined); trumpet and head in MJF PA12 (dyed black, vapour-smoothed) for works-like; SLA plus primer plus 2K satin graphite paint (or Cerakote, thin and heat-tolerant) for looks-like [MED].
2. Halo: a custom Ø 58 / 46 mm ring PCB with 8 to 12 WS2812B-2020 or SK6812-mini-E, light pipe laser-cut from 3 mm opal acrylic (the head runs below 45 C) or printed in clear resin and bead-blasted.
3. Basket: laser-cut and rolled 304 (online sheet-metal service), bead-blasted.
4. Glass: use the dome source K09/K12 identify. Tempered glass cannot be drilled after tempering [HIGH], so a store-bought lid cannot simply be enlarged.
5. **User test with 8 to 10 people, including at least 3 with small hands, with greasy fingers (a film of oil) and with an oven mitt:** lift, tilt to 90 deg, set down, invert. Measure lift success, self-reported comfort, and whether anyone touches the glass or the exhaust.
6. Measure: gap uniformity, LED uniformity from 50 deg, temperature of the head and saddle after 30 minutes of searing.

**Production:**
- D3 in 4 cosmetic tools (base ring PPS-GF in hardened inserts; trumpet; head lower; top cap/button) plus a polished-insert tool for the light pipe (K12 tool classes).
- Single colour master and texture plaque before tooling; gaps checked on T1 shots.
- Frit band on the glass at the glass supplier.

---

## 13. VERIFY-NEXT (prioritised, for the follow-up web pass)

1. **Ninja Crispi PowerPod:** dimensions, materials, controls, how it docks and locks onto the glass, colour SKUs. Queries: "Ninja Crispi PowerPod dimensions", "Ninja Crispi review PowerPod controls", "Ninja Crispi colors".
2. **Anthropometrics:** hand breadth, finger depth, fingertip depth, pinch strengths (5th female / 95th male). Sources: ANSUR II hand tables; DINED (TU Delft) hand dimensions; Pheasant "Bodyspace" grip and pinch tables. Query: "ANSUR II hand breadth percentile", "lateral pinch strength 5th percentile female newtons".
3. **Disc-grasp / knob diameter ergonomics:** "optimal knob diameter grasp ergonomics", "cylindrical grip diameter optimal 5th percentile".
4. **Touch temperature limits:** UL 1026 handle limits; IEC 60335-1 Table 3; ISO 13732-1 contact burn thresholds; EN 12983-1 handle test (all [MED] here; K09 also lists them).
5. **Mould-Tech / VDI 3400 draft tables:** "VDI 3400 texture draft angle table", "Mold-Tech MT-11010 draft".
6. **LED parts:** WS2812B-2020 and SK6812-mini-E datasheets (size, current, temperature rating); "Adafruit NeoPixel Ring 16 dimensions", "NeoPixel Ring 24 outer diameter".
7. **Light-pipe material:** "Makrolon LED diffusion grade opal", "Covestro LED2245"; PMMA opal transmission figures.
8. **WCAG 2.3.1 three-flashes rule; colour-vision deficiency prevalence** (8 % men).
9. **Ceramic frit on tempered cookware lids:** "ceramic frit printing tempered glass lid manufacturer", "frit strength reduction tempered glass percent".
10. **Trademark clearance (USPTO TESS / EUIPO):** "AirWash" (classes 11 and 21), "Halo" in classes 11/21, "HeatGuard", "AutoSense", "TwistLock", "PanHalo".
11. **Shark NeverChange and FlexBreeze UI** (LED indicators and naming) for comparison of indicator patterns.
12. **Le Creuset / Staub knob dimensions** ("Le Creuset signature knob diameter", "Staub knob size mm").
13. **TPE (SEBS) resistance to cooking oils; soft-touch paint grease resistance; anti-fingerprint coating dishwasher resistance on stainless.**
14. **FR-PBT colourability and glass-fibre bloom**; PPS colour options ("PPS colored grades available").
15. **ISTA 3A / Amazon SIOC requirements for glass items**; IATA lithium state-of-charge rules for cells packed with or contained in equipment (2026 changes) (with K11).
16. **N42 Ø 6 x 2 mm magnet pull force; small Hall sensors (e.g., DRV5032)** for presence detection.
17. **[auditor] Items an independent check found doubtful:** (a) D3 head inner profile against the 10 x 34 x 50 cell plus LED board and snap dome (CAD section check); (b) LED pitch and uniformity with 8 vs 12 LEDs in a 3 to 4 mm opal pipe (mock-up); (c) WS2812B-2020 / SK6812-mini-E idle current and minimum VDD (datasheets); (d) grip-zone air temperature and humidity with the real exhaust and the hot dome plume (thermocouple test); (e) oven-mitt (cotton and silicone) grasp of a 68 mm fluted head with the D3 wedge pocket; (f) inverted-on-grip tipping angle with the real top profile; (g) whether 1.1 kg is reachable (collar/clamp 179 g and module mass reductions, not rim alone); (h) IEC 60335-1 Table 3 handle limits (recalled: held briefly, metal 35 K / moulded 60 K rise; held continuously, metal 30 K / moulded 50 K over 25 C ambient) to confirm which class a lid grip falls in, and the 80 C gas-abuse saddle temperature against it; (i) 5th-percentile female lateral pinch (recalled about 45 to 55 N from Mathiowetz-type norms) and 95th-percentile male (recalled nearer 120 to 140 N than 100 to 120 N); (j) whether the 0.5 to 1.0 N·m bayonet release torque can be applied with greasy hands while the other hand steadies a hot glass rim.

---

## Independent audit notes

Auditor: an independent engineering review, 23 Nov 2026, with no web access. Every number was re-derived by hand. Recalled values are flagged as recalled; nothing here counts as verified. Corrections in the body are marked "[corrected by auditor]" or "[auditor]".

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| 1 | Lid 1.15 to 1.3 kg; glass 586 g; 11.8 N; 1.1 kg reachable via a slimmer rim | Corrected | Glass area (spherical zone, R about 212 mm) is about 0.073 m2, x 3.2 mm x 2.5 g/cm3 = 586 g: agree. The CAD line items (373 + 284 + 219 + 136 = 1,012 g) leave out about 179 g of collar, clamp and gaskets that sit inside the 836 g dome assembly. With 300 mm glass: about 1.40 kg with the CAD rim and 1.22 to 1.28 kg with a slim rim. 1.1 kg needs cuts beyond the rim. Design the grip for 1.3 kg. |
| 2 | Pinch F = W/(2 mu) = 19.6 N, which is 40 to 50 % of a 50 to 60 N pinch | Corrected | The formula and the 19.6 N are right. 19.6 / 50 to 60 = 33 to 39 %, and the summary's "half" overstates it. The conclusion (a hook or undercut is required) still stands. Pinch norms are recalled and plausible. |
| 3 | CG about -21 mm, lever about 70 mm, M = 0.58 / 0.83 N·m, 12.6 N vs 21 N | Agree, minor correction | With a rim of 150 to 280 g the CG is -21 to -25 mm (the 179 g collar at about -3 moves it about 1 mm up). The lever is 73 to 77 mm, so M is about 0.87 to 0.9 N·m vertical. The finger-couple model (F = M / D) is crude but fine for comparing options. "Halves the effort" corrected to about 40 %. |
| 4 | Bayonet 200 N axial and 3 N·m without damage | Agree | 3 to 5 g x 11.8 N = 35 to 59 N; 200 N is about 3.4x that. 3 N·m is about 3.5x the vertical-hold moment. This is a reasonable judgement. Missing: the load path through the collar clamp into the tempered-glass hole edge, and the case of a dropped lid landing on the module. Add both to the test plan. |
| 5 | Head Ø 55 to 70, undercut at least 8.5 to 11, clearance 10 to 14 | Doubtful / internal contradiction | The summary asks for a 9 to 11 mm undercut and 12 to 14 mm clearance, and section 2.1 asks for at least 14 mm. The recommended D3 has 8.5 mm undercut and a wedge pocket of 15 mm at r 34 narrowing to 3.5 mm at r 26 (the report's "14 to 16 mm at r 26" was a geometry error, now corrected). D1 meets the rule; D3 does not. |
| 6 | Bridge tunnel 88 mm, 26 mm clear, mitt needs 35 mm | Agree | 95th-percentile male hand breadth about 95 mm fits a 4-finger power grip through 88 mm, since the little finger rarely needs the full width. The 21 to 24 mm PIP depth matches recall. A mitt at about 2 x 6 to 12 mm plus a finger gives 35 mm or more: plausible. |
| 7 | Intake throat 19.1 cm2, 2.6 m/s | Agree | (2 pi x 59 - 24) x 5.5 = 1,907 mm2. 5 L/s / 19.07 cm2 = 2.62 m/s. |
| 8 | Exhaust 14.9 cm2, 3.7 m/s | Corrected | The arithmetic at r 63 is right, but the D1/D3 profiles put the slot at r 59: 13.9 cm2, or about 13.6 cm2 normal to a 12 deg flow, giving about 4.0 m/s. 5 L/s at 20 C is 5.7 L/s at 60 C. Still at least 12 cm2. |
| 9 | Plume reaches z 45 only at r 180 | Doubtful | The trig is right for 15 deg, but D3 uses 12 deg (r about 209). The bigger problem is that a straight-jet model ignores buoyancy, jet decay and the dome's own convective plume converging on the module. Needs measurement. |
| 10 | Viewing angle 36 to 64 deg | Corrected (minor) | The stack height is under-counted: the module top is about 1.07 to 1.10 m, giving about 30 to 63 deg, and about 25 deg on a back burner. The conclusion (halo on the top face) is unchanged. |
| 11 | Halo Ø 54, 8 LEDs, uniformity 70 % or better, 30 mW or less | Doubtful | 8 LEDs cannot draw the 1/3 and 2/3 arcs the state table specifies; 12 can. A pitch of 3x depth in a narrow pipe is optimistic for 70 % uniformity. Addressable-LED idle current (recalled about 0.5 to 1 mA each) can use up the 30 mW alone, and their VDD minimum is about 3.7 V, against a cell that discharges to about 3.0 V. There is also no flat land outside the halo on the drawn profile. |
| 12 | 8 % of men colour-deficient; 3 flashes/s limit; blink 2 Hz or slower | Agree | WCAG 2.3.1 "Three Flashes or Below Threshold" matches recall. The 8 % figure applies to men of Northern-European ancestry; other populations are lower. Amber and red-orange are close to indistinguishable for protan/deutan viewers, but the fault state also differs by pattern (2 Hz), so the design is sound. |
| 13 | D3 dimensions, H/D 0.50, skirt/dome 0.43 | Agree with one caveat | 63.5 / 128 = 0.496; 68 / 128 = 0.53; 128 / 300 = 0.427. Caveat: the head side (drafted upward) and the head underside (drafted downward) meet at the Ø 68 maximum, so a two-plate tool leaves a parting witness line at the most visible silhouette edge. "One visible line" is optimistic. |
| 14 | Scores 21.5 / 18.5 / 16.0 | Agree (arithmetic), doubtful (weighting) | The sums check. D3 scores ergonomics 4.0, equal to D1, although D3 misses the report's own undercut and clearance rule and D1 meets it. On the report's own evidence D3 should be about 3.0 to 3.5 for ergonomics (total about 20.5 to 21), and the "mitt works" claim is untested. The ranking probably holds, but the margin is smaller than it looks. |
| 15 | 18650 needs a head of 72 mm or more; prismatic cell (60.5 mm diagonal) fits a 64 mm head [HIGH] | Doubtful (over-confident tag) | The diagonal is correct (sqrt(34^2 + 50^2) = 60.46). But the head's inner diameter is 64 mm only at one height; the window at 60.5 mm or more is about 11 mm tall, so the 16 mm stack does not fit as drawn. Needs a CAD section check. |
| 16 | Grip 30 to 37 C / 59 C abuse; metal limit 55 C, plastic 70 to 75 C | Agree with note | These match the recalled IEC 60335-1 Table 3 "held continuously" limits over 25 C ambient (metal 55 C, moulded 75 C), so they are conservative. Missed: the D3 finger saddle is a hand-contact surface and reaches about 80 C in gas abuse, which exceeds the stated polymer limit. |
| 17 | Draft 0.5 / 1 to 1.5 / 2 to 3 deg; vertical flutes need no side actions | Agree | This matches recalled VDI/Mold-Tech guidance, slightly conservative. Flutes parallel to the pull are fine. The common rule of thumb is often 1.5 deg per 0.025 mm of texture depth, so 1 deg per 0.025 mm is the lenient end. |
| 18 | Shadow gap 0.6 to 1.0 mm, flush 0.1 to 0.2, concentricity 0.1 to 0.15 | Agree | This is normal moulded-consumer-product practice. A concentricity of 0.1 to 0.15 mm across a PPS-GF ring and a PBT shell from different tools is achievable but tight, so tolerance-stack it. |
| 19 | Tray at least 5 mm above the rim seating plane | Agree with caveat | -50 against -55 to -60 gives 5 to 10 mm. On a stepped universal rim the innermost step is the lowest point; measure from it. |
| 20 | Bayonet push 2 mm / twist 30 deg / 0.5 to 1.0 N·m; weight seats the lugs | Agree with caveats | When the lid is lifted by the module, the weight loads the lugs into their notches: correct. When the lid is held vertical or tilted, the weight is off-axis, so the notches are held only by the spring preload. While the lid sits on the pan, pushing down on the grip plus a twist can unlock it, and the next lift would pull the module off and leave the glass behind (a fume release, not a drop). Release requires the second hand on a hot glass rim. 0.5 to 1.0 N·m is plausible on a fluted 68 mm head with greasy hands, but should be tested. |
| A | Inverted rest "stable to about 17 deg" | Corrected | The CG is about 85 mm above the support. The tipping angle is about 11 deg on the drawn crowned top (contact near r 17) and about 22 deg with a full-radius land. The rim reaches the counter only at about 45 deg, so the lid tips over before that. |

**Over-confident tags:** the cell packaging ([HIGH] should be [MED], doubtful) and the exhaust area at r 63 ([HIGH] arithmetic on the wrong radius).
**Recommendations not supported by the evidence:** "1.1 kg mostly by slimming the rim"; "mitt works" for D1/D3; D3 ergonomics scored equal to D1.
**Missing failure modes:** the saddle exceeds the polymer touch limit in gas abuse; the module unlocks while sitting on the pan (push plus twist) and then lifts off without the glass; an inverted lid tips over; addressable-LED idle drain and brown-out at low cell voltage; drop or impact on the module, loading the glass hole edge; a burst of steam over the hand when the lid is lifted off a hot pan.
