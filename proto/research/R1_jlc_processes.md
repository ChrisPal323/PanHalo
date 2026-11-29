# R1: What JLC can make for prototype P1, and the process and material for each part

Date: 23 November 2026. Research step R1 of the P1 build package (brief: `proto/PROTO_BRIEF.md`). Nothing here has been ordered, quoted or measured. Every price is an estimate. Every JLC capability that was not seen in a search result is marked, and section 8 lists what you must check on JLC's site before you pay.

---

## 0. In plain words

**What JLC can and cannot make for P1:**
- **Almost every rigid part: yes.**
  - The housings come from JLC3DP as MJF nylon prints.
  - The precise plastic parts come from JLCCNC as machined parts.
  - The metal rings and flat parts come from JLCCNC as laser-cut sheet.
  - The basket comes from JLC3DP as a printed stainless part.
  - Both boards come from JLCPCB, assembled.
- **Anything rubbery that touches the pan: no.** No JLC process that this study could find makes a part that survives a pan rim. The rubber at the rim reaches about 154 °C on a normal sear and about 182 °C over a very hot pan, and the only flexible material found at JLC is a TPU filament. So the pan seal stays what the brief said: a bought food-grade silicone sheet, cut as one flat ring. You cut it by laying the JLC metal ring on the sheet and running a sharp knife round the ring's edges.
- **The clear dome: possible, but it is the hardest and dearest part of the order.** JLCCNC machines polycarbonate, and the dome fits their machine size. It needs a polycarbonate block about 300 × 300 × 80 mm. The finished dome will be clear enough to see smoke through, not glass-clear. Expect $250 to $800 (estimate). Get a quote before anything else, because the answer may change the plan.

**The process for each kind of part:**

| Part | Process at JLC | Why |
|---|---|---|
| Dome | Machined clear polycarbonate (JLCCNC) | Clear, and it survives the heat with the fan running |
| Rim ring, clamp rings, fan guard, plate | Laser-cut aluminium or stainless sheet (JLCCNC) | Cheap, flat, heat-proof |
| Hub, clamp nut, cartridge frame and chimney, drum (two halves), neck, head, top cap, button | MJF nylon PA12, black (JLC3DP) | Tough, heat-tolerant to about 100 to 110 °C long-term, every shape possible, a few dollars per part |
| Cartridge top cap (it sets the 2.0 mm air-wash nozzle) | Machined acetal, POM (JLCCNC) | MJF is ±0.3 mm and can bow; that is too loose for a 2.0 mm gap |
| Light ring | Machined clear acrylic, frosted (JLCCNC) | Even glow; well above the head's 50 to 64 °C |
| Basket | Laser-sintered 316L stainless (JLC3DP) | The only JLC route to a one-piece perforated metal basket. JLC advises 1.5 mm metal walls, so it weighs 200 to 300 g instead of 71 g |

**Seven things the CAD must change from V4, because JLC's processes are coarser than injection moulding (section 6):**
1. Moving parts printed in MJF need 0.6 mm of clearance per side. The V4 button gap of 0.3 mm and bayonet hook clearance of 0.25 mm are too small.
2. Machined plastic walls need to be 1.5 mm or more. The cap's 1.2 mm wall and 1.0 mm ribs grow.
3. The fine 1 mm thread between the hub and its clamp nut cannot be printed. It becomes a coarse thread or screws.
4. Printed metal walls are about 1.0 to 1.5 mm, not 0.35 mm.
5. Plastic grows several times more than steel when hot. On the Ø146 mm basket-to-cartridge joint that is about 0.3 mm of radius over a 50 K rise.
6. The flat seal stack under the dome edge is about 5 to 9 mm thick. It either lifts the lid on the pan or needs the dome trimmed by about 4 to 5 mm in radius.
7. Each critical air gap must be set inside one part, or by one locating fit, so that print tolerances do not add up.

**Cost (estimate, before shipping and import duty):**
- One complete set of JLC mechanical parts, with a spare set of the prints: about $600 to $1,800. The dome and the basket are most of it.
- Two assembled copies of each board: about $100 to $250.

**Lead time (estimate):** about 1.5 to 3 weeks door to door, if every part is in stock.

**Web searches used for this report: 10 of 10.** No pages could be opened; facts come from search-result text.

### How facts are tagged

| Tag | Meaning |
|---|---|
| **[web R1: site]** | Seen in a search result during this study (site named). Vendor pages change, so re-check before ordering. |
| **[P04], [K09], [K10], [K12]** | From an earlier research report in this project (`research/`); that report's own confidence applies. |
| **[CFD]**, **[E-B6]**, **[E-B7]**, **[M1.3]** | Temperatures from `analysis/cfd/fix/fix_final.md`, `docs/electronics.md` sections B6 and B7, `docs/materials_cleaning_assembly.md` table 1.3. All are model estimates, not measurements. |
| **[memory]** | Engineering knowledge, not confirmed in this study. Treat it as unconfirmed. |
| **(est.)** | An estimate or calculation made here. |

---

## 1. JLC3DP (3D printing)

### 1.1 Rules that apply to every JLC3DP process

| Rule | Value | Source |
|---|---|---|
| Recommended wall | SLA resin 0.8 mm; MJF and SLS nylon 1.0 mm; FDM 1.2 mm; metal (SLM laser sintering, BJ binder jetting) 1.5 mm. JLC calls these engineering recommendations "to reduce printing risk" (thinner may be accepted case by case). | [web R1: jlc3dp.com design guideline and wall-thickness blog] |
| Clearance between mating parts | SLA 0.2 mm (assembly) / 0.5 mm (moving); MJF nylon 0.2 to 0.4 mm (assembly) / 0.6 mm (moving). The capabilities page gives 0.2 / 0.5 mm in general. JLC notes these are minimums for simple shapes. | [web R1: jlc3dp.com help-center guideline, capabilities page] |
| Hole accuracy | ±0.3 mm | [web R1: jlc3dp.com capabilities page] |
| Escape holes (to empty resin or powder from a closed cavity) | 2.5 mm minimum (SLA; also given for metal) | [web R1: jlc3dp.com guideline] |
| General accuracy | MJF about ±0.3 mm up to 100 mm or ±0.3 % above; SLA about ±0.2 mm or ±0.2 % | [K12] for MJF; [memory] for both as JLC's stated figures |
| Lead time | Standard 48 to 120 h of production (service page); shipping on top | [web R1: jlc3dp.com capabilities page] |
| Food or skin contact | No JLC statement found for any material | Not found in this study |

### 1.2 Material families

| Family (JLC name) | What it is | Heat limit | Walls, holes, gaps | Accuracy | Max build | Colours, finish | Price | Use on P1 |
|---|---|---|---|---|---|---|---|---|
| **MJF PA12-HP** | HP Multi Jet Fusion nylon 12 | HDT 175 °C at 0.45 MPa, about 95 °C at 1.82 MPa; melts about 187 °C; keep long-term under about 100 to 110 °C [P04 citing JLC3DP and Materialise; K12] | wall 1.0 mm; moving gap 0.6 mm; holes ±0.3 mm [web R1] | ±0.3 mm or ±0.3 % [K12]. Flat faces over about 100 mm can bow 0.3 to 0.8 mm [K12] | **370 × 276 × 360 mm** [web R1: jlc3dp.com PA12-HP page] | Natural grey [web R1]. Dyed black offered [memory, check]. Matte, slightly grainy, about Ra 6 to 10 µm, porous; stains with grease unless sealed [K12] | "From $1.00" per part [web R1]. A puck-size part (30 to 60 cm³) about $10 to $30 [K10], $4 to $10 at 50 pieces [K12] | **Default for every housing** |
| **MJF PA12S-HP** | HP nylon 12 grade "S" | Not found; assume as PA12 until checked | as PA12 | as PA12 | 370 × 276 × 360 mm [web R1] | **Black** or grey [web R1] | not found | Same as PA12 if black is wanted without dyeing |
| **MJF PA11-HP** | HP nylon 11: tougher, more flexible | HDT about 185 °C at 0.45 MPa but only about 50 °C at 1.82 MPa [memory, HP data sheet] | as PA12 | as PA12 | not found | Black or natural grey [web R1] | not found | Snap-heavy small parts only; weaker than PA12 when warm and loaded |
| **MJF PAC-HP**, **3301PA nylon** | Material pages exist; properties not seen | unknown | – | – | – | – | – | Ask JLC whether either is a glass-bead or glass-filled grade. HP's glass-bead PA12 holds about 114 °C at 1.82 MPa [K09; memory] and would suit the drum top round the plate |
| **SLA "JLC Temp Resin"** | Heat-resistant photopolymer | **HDT 101 °C at 0.45 MPa (66 psi, ASTM D648); glass transition 130 °C** [web R1: jlc3dp.com JLC Temp Resin page] | wall 0.8 mm; gaps 0.2 / 0.5 mm [web R1] | about ±0.2 mm [memory] | not found | **Faint yellow**; yellows further with heat; not for UV or outdoor use [web R1] | not found | Small precise parts in warm air up to about 90 °C with no load (sensor clips, a seam-lip test ring). Brittle: no snaps, no threads under load [K10] |
| Other SLA resins (standard white, black, grey, clear or translucent, tough grades) | Photopolymers | Not found for JLC. Standard resins are typically about 45 to 70 °C HDT [memory; K10 "about 50 to 70 °C"] | as above | as above | not found | Clear and translucent grades exist [memory] | SLA is usually the cheapest JLC process per cm³ [memory] | Cold fit-check models only. **Not** near the exhaust, the cap or the head (the head reaches about 64 °C under its rim [E-B7]) |
| **FDM** | Filament printing | TPU 95A is listed [web R1]. Other filaments (PLA, PETG, ABS, ASA, carbon-filled nylons) [memory] | wall 1.2 mm [web R1] | coarser than MJF [memory] | not found | Layer lines | not found | Not used: MJF is better for everything here |
| **FDM TPU 95A** (the only flexible material found) | Thermoplastic polyurethane | "May soften under warmth and load"; heat resistance depends on the formulation [web R1: jlc3dp.com TPU pages]. TPU 95A typically softens from about 80 to 100 °C [memory] | 1.2 mm | – | – | – | – | **Not** for any seal on P1 (section 3) |
| **SLM 316L stainless** | Laser powder-bed fusion | No limit in this product (stainless) | **Recommended wall 1.5 mm** [web R1]. Minimum feature 5 × 5 × 5 mm or 10 × 2 × 2 mm; assembly gap 0.2 mm; escape hole 2.5 mm; internal empty features about -0.5 mm [web R1]. Overhangs under about 45° from horizontal need supports [memory] | Best ±0.2 mm (service page), "down to ±0.3 mm" (home page); holes ±0.3 mm [web R1] | The service page lists a 780 × 780 × 530 mm maximum; whether that is the metal machine is not clear [web R1] | As printed (grey, rough); bead blast [memory] | **"From $8.00"**, 3-day build [web R1]. A Ø148 basket about $60 to $200 (est.) | **Basket** (section 5, row 10) |
| **SLM titanium TC4** (Ti-6Al-4V) | Laser powder-bed fusion | No limit here | as 316L [memory] | as 316L | as 316L | Grey | dearer than 316L [memory] | Light fall-back basket: 113 g at 1.0 mm wall against 204 g in 316L (est.) |
| **BJ-316L** (binder jetting) | Printed, then sintered | – | Wall over 1.5 mm [web R1] | ±0.3 mm or ±0.4 % for parts of 50 mm or less [web R1] | **100 × 100 × 100 mm** [web R1] | – | From $5.00; 96 h [web R1] | Too small for the basket |
| **Aluminium (AlSi10Mg) printing** | – | – | – | – | – | – | – | **Not found at JLC3DP** [web R1: only 316L and TC4 listed]. Do not plan on it |
| **WJP full-colour resin** | Colour inkjet resin | – | – | ±0.2 mm; holes ±0.1 to ±0.2 mm [web R1] | 390 × 340 × 240 mm [web R1] | Full colour | – | Display models only |
| **Vacuum casting** (copies in polyurethane from a silicone mould) | – | Not found in this study. Cast polyurethanes are typically 70 to 120 °C HDT by grade [K12] | – | – | – | Clear, tinted and rubber-like grades exist in the trade [K12; memory] | – | Not needed for P1 |

**What this means for P1:**
- MJF PA12 is the workhorse. Every printed part on the hot side of P1 sees 37 to 80 °C in use, with peaks near 100 to 120 °C only at the aluminium plate and in fan-off soaks. PA12 survives that if no part is clamped hard while hot.
- JLC's standard resins are too soft for anything but cold mock-ups.
- JLC Temp Resin is the only resin with a published heat rating.

---

## 2. JLCCNC (machining and sheet metal)

### 2.1 Machining

| Item | Value | Source |
|---|---|---|
| Materials named | Polycarbonate (PC), acrylic (PMMA), POM (acetal), Bakelite. Aluminium and stainless are the usual metals | [web R1: jlccnc.com blogs and help pages] for the plastics; [memory] for the metal grades (6061, 7075, 304, 316 and others) |
| PEEK, PEI, PPS stock | Only mentioned in a vapour-polishing article ("PEEK is difficult to vapour polish") | [web R1]; whether PEEK is stocked: [memory, check] |
| Machines | Up to 5-axis milling for complex parts; turning [memory] | [web R1] |
| Maximum part size | **950 × 560 × 120 mm** for selected 3-axis set-ups (current capabilities page); older pages say 1,100 × 600 × 500 and 1,200 × 600 × 300 mm | [web R1: jlccnc.com capabilities page and help pages] |
| Minimum part size | 5 × 5 × 1 mm | [web R1] |
| Minimum wall | About **0.8 mm in metal, 1.5 mm in plastic** | [web R1: jlccnc.com design-limitations blog] |
| Tolerance | General tolerances to **ISO 2768-m**; ±0.1, ±0.05 and ±0.02 mm quoted as typical values; ±0.02 mm the tightest, geometry permitting | [web R1: jlccnc.com capabilities page] |
| What ISO 2768-m means in numbers | ±0.2 mm on 6 to 30 mm; ±0.3 mm on 30 to 120 mm; ±0.5 mm on 120 to 400 mm | [memory, the standard's table] |
| How to get tighter tolerances, threads and finishes made | Upload STEP plus a PDF drawing with the callouts | [memory] |
| Clear finishes | **Transparent polishing is offered for acrylic**. Cast acrylic polishes better than extruded. A JLCCNC article on vapour polishing exists. Polishing of polycarbonate is not confirmed. JLCCNC's own pages say that machined acrylic has haze and tool marks before polishing | [web R1: jlccnc.com acrylic polishing guide, PMMA machining guide, vapour-polishing article] |
| Vapour polishing of PC (general trade) | Gives "near-clear", not fully clear, results; sanding first matters | [web R1: fictiv.com] |
| Anodising, bead blasting, other finishes | Not seen in any search result | [memory]: anodising in clear, black and colours; bead blasting; brushing. **Check** |
| Price | Acrylic parts "from $1" (marketing) | [web R1] |
| Lead time | About 3 to 7 working days | [memory] |

### 2.2 The clear polycarbonate dome: can JLCCNC make it, and how clear will it be?

**The part.** Spherical cap: outer radius 172 mm; 280 mm across; 3.0 mm thick; Ø92 mm centre hole. Underside edge at z -71.1 mm and top at z 0 (from `cad/PARAMS_v4.md`), so about 71 mm tall overall. For P1 it also gets a flat clamping flange at the edge (section 3.3).

**Yes, in principle:**
- 280 mm (about 305 mm with the flange) × about 75 mm is inside the 950 × 560 × 120 mm envelope [web R1].
- The 3 mm wall is twice the 1.5 mm plastic minimum [web R1].
- PC is on JLCCNC's material list [web R1].

**What makes it hard (est.):**
1. **Stock.**
   - It must be cut from a solid PC block about 300 to 320 mm square and 80 mm thick: about 8 to 10 kg of PC for a 260 to 310 g dome. More than 97 % becomes chips.
   - PC plates that thick are not common stock.
   - Whether JLCCNC has one is the first question for the quote.
2. **A thin shell moves while it is cut.**
   - The usual sequence: rough both faces leaving 1 to 2 mm; anneal the PC to release stress (about 120 to 125 °C for a few hours [memory]); finish the outside; turn it over onto a matching support (a nest) and finish the inside.
   - The flange gives the machinist something to clamp.
   - Expect about ±0.2 to 0.3 mm on the wall and on the profile. That is good enough: the hub needs only its 1.25 mm radial clearance in the hole, and the nozzle is set by ribs touching the inside face.
3. **Clarity.**
   - A machined 3D surface comes off frosted, with fine scallops from the ball cutter.
   - To see smoke through it, both faces must be sanded and polished, or vapour polished.
   - JLCCNC confirms transparent polishing for acrylic only [web R1]. For PC it is unconfirmed.
   - Vapour-polished PC is "near-clear" [web R1: fictiv.com].
   - Realistic expectation: clear enough to film smoke and the air curtain, with faint rings or waviness, not glass optics (est.).
   - Solvent vapour leaves stress in the PC surface, which later crazes under heat and cooking oil [memory]. If vapour polishing is used, ask for an anneal afterwards, or prefer mechanical polishing.
4. **Price.** About $250 to $800 (est.: $35 to $80 of stock, several hours of 3D milling on both faces, a fixture, polishing).

**Does the PC survive?** Taking the glass dome's simulated temperatures as the basis:

| Case | Inner face, mean / hottest (°C) |
|---|---|
| Medium | 59.5 / 86.6 |
| Low | 65.0 / 91.6 |
| 260 °C pan | 69.6 / 104.2 |
| Warm air outside (sensitivity run) | 65.8 / 92.8 |

Source: [CFD]. With the fan off over a hot pan the dome reaches 120 to 140 °C [K09].

PC's limits [K09]:
- Heat-deflection temperature 137 to 142 °C at 0.45 MPa and 125 to 132 °C at 1.8 MPa.
- Usable to about 115 to 125 °C continuously in dry air, but only 60 to 70 °C in hot water, steam or detergent over long periods.

PC conducts heat about 5 times worse than glass, so the inside face runs somewhat warmer and the outside cooler than these numbers [memory] (lead decisions 12.5 item 14 already treats tests on a PC dome as indicative).

**Verdict.** The PC dome is fine with the fan running, on electric or induction, with the pan at 230 to 260 °C, for a test campaign of tens of hours. Rules for its use:
- Never leave it on a hot pan with the fan off.
- Never on gas.
- No dishwasher, no alkaline detergent: rinse by hand.

**Fall-backs, in order:**
1. **The same dome machined from cast acrylic (PMMA).**
   - Thick cast blocks are common, and JLCCNC confirms transparent polishing for acrylic [web R1], so it comes out clearer and probably cheaper.
   - Acrylic softens at about 95 °C [memory] and is brittle when hot. That is at the dome's hottest-point temperature at Medium.
   - So: fan on, pan at 230 °C or below, short runs, for watching the air only.
2. **The same dome in MJF PA12.**
   - Opaque grey or black, about 217 g.
   - It fits the 370 × 276 × 360 mm envelope only standing on its edge: 280 mm does not fit flat in 276 mm.
   - Fine for heat and airflow tests that need no view inside.
   - Large thin MJF shells can warp about 0.5 to 1.5 mm (est.).
3. **Off JLC: a bought or vacuum-formed PC dome** (`research/P04` rows 4 and 12).
   - Measure it against the R172 design first (lead decisions 12.5 item 14: indicative only if the inside height at r 100 is more than 5 mm off).
4. Later: a glass sample from a lid factory.

The fall-back ring of holes in the dome from lead decision 10.7 costs almost nothing to add to the CNC program, if the lead still wants it (section 9).

### 2.3 Sheet metal (laser cutting and bending)

| Item | Value | Source |
|---|---|---|
| Materials and thickness | **Aluminium 5052 and stainless 304, 0.5 to 6.0 mm** (stainless 201 also listed) | [web R1: jlccnc.com sheet-metal materials page] |
| Holes | **At least 1 mm, and at least half the sheet thickness** | [web R1] |
| Maximum length | 800 mm (the table layout was unclear) | [web R1] |
| Processes | Laser cutting, CNC turret punching, bending, forming, finishing | [web R1] |
| Bend radius, distance from hole to bend, tolerances | Not found. Common practice: inside bend radius at least the sheet thickness; flange at least 4 × thickness; hole at least 2 × thickness plus the bend radius from a bend; laser profile ±0.1 to 0.2 mm | [memory] |
| Deep drawing, spinning, rolling small cones | Not seen. Assume **flat parts and straight bends only** | [memory] |
| Finishes on sheet (anodising of 5052, powder coat, brushing) | Not seen | [memory, check] |

**What this means for P1:**
- Every flat ring and disc (rim ring, clamp rings, fan guard, plate, cutting templates) is a cheap laser-cut part.
- The basket's drawn shape (a Ø148 drum with a flange, cone and dish) cannot be made this way except as flat pieces formed by hand. That is the third fall-back in section 5, row 10.

---

## 3. Flexible and high-temperature seals

### 3.1 What each seal sees, and what JLC offers

| Seal on P1 | Temperature it sees | JLC option found | Verdict |
|---|---|---|---|
| **Pan-contact seal** (flat ring that sits on every pan from 10 to 12.5 in) | Silicone at the pan contact 153.8 °C at Low, Medium and High (12 in pan), 150.2 °C (10 in pan), **181.5 °C on a 260 °C pan** [CFD]. 150 to 250 °C on gas [K09, LOW] | None: TPU 95A softens under warmth [web R1]; rubber-like resins and cast polyurethanes are far below this [memory; K12 70 to 120 °C]; no silicone process found | **Bought silicone sheet: the brief's direction is confirmed.** 60A food-grade silicone sheet rated -80 to 450 °F (232 °C), 21 CFR 177.2600 [P04: Zoro 1/16 in, Global Industrial 1/8 in]. About 50 K of margin on a 260 °C pan; gas is not validated |
| Gaskets above and below the dome at the hub (G1, G2) | 40 to 60 °C; about 100 °C as steam with the fan off [M1.3] | TPU 95A at best (marginal at 100 °C) | Bought silicone sheet, 1.5 to 2 mm (lead decisions 9.8 asks for 1.5 to 2 mm), cut with a JLC template |
| Gasket between the PC dome flange and the metal rim ring | About the rim ring's temperature: 80 to 115 °C (est., section 3.3) | none | Bought silicone sheet |
| Small lip seals G3 (deck on the hub's well rim), G4 (chimney lip), G5 (bead on the cap skirt) | 37 to 80 °C in use, about 120 °C in a soak [M1.3] | TPU 95A, marginal | **Standard silicone O-rings or 1/8 in silicone cord** (70A, rated to 450 °F [P04]) in printed or machined grooves, in place of moulded lip seals |
| Frame on the basket ledge (G10) | 73 to 81 °C | – | Stays a hard contact, as in V4 (a flame-quenching joint, not a rubber seal; lead decisions 12.4 item 11) |

### 3.2 The founder's question: is there a JLC material for the silicone ring?

**Not one that survives the pan rim.**
- JLC's only flexible material found is TPU 95A, and JLC itself says it softens with heat [web R1].
- The seal sits at about 150 to 180 °C.

**Silicone sheet, then.**
- Food-grade 60A silicone sheet is cheap and rated to 232 °C [P04].
- It needs no tool.
- It is replaceable, which matters because silicone takes a set at 200 °C and darkens [K09].

**Correction for the bought-parts list.**
- The 12 × 12 in (305 mm) sheets in P04 are **too small**. The ring is about 330 mm across, so buy a sheet of at least 350 × 350 mm (for example 15 × 15 in or larger, or cut from a roll).
- Prefer **1/8 in (3.2 mm) over 1/16 in**. The thicker sheet follows pan rims that are not flat and insulates the metal ring better. The rough estimate in 3.3 is a rim ring about 14 K cooler with 3.2 mm than with 1.6 mm of silicone.

### 3.3 Proposed construction of the rim (for CAD to detail)

1. **The rigid seat ring.**
   - Laser-cut aluminium 5052, 3 mm, flat, about Ø332 outside and about Ø224 inside (est.).
   - Aluminium rather than stainless, because it spreads the heat from the pan contact line over the whole ring and so runs cooler at its hottest point (est.).
2. **The silicone sheet ring under it.**
   - Its underside is the one seat plane for all four pans.
   - It is held only at its inner and outer margins, by two narrow laser-cut clamp bands (about r 112 to 124 and r 163 to 168, est.).
   - Screws and nuts pass through bands, sheet and ring, all outside the pan-contact band r 125 to 162 (10 in seat r 128, 12.5 in seat r 158; `cad/PARAMS_v4.md`).
   - No screw head or band may touch a pan rim.
3. **The PC dome clamped by its flange, with no holes in the PC.**
   - The CNC dome gets a flat flange at its edge.
   - The flange sits on a silicone gasket on the seat ring, under a second gasket and a laser-cut clamp ring.
   - The screws pass outside the flange.
   - Reasons: PC cracks from bolt holes under heat and oil [memory]. And PC grows about 0.9 mm more than aluminium across Ø280 over a 75 K rise (est., 68 against 23 × 10⁻⁶/K), so the flange must be free to slide a little under the gaskets.
4. **Cut the silicone with the metal as the template.**
   - Clamp the sheet under the seat ring, run a sharp knife round the ring's inner and outer edges, and punch the screw holes through the ring's own holes with a leather punch.
   - The rubber ring then matches the metal exactly.
   - The gaskets for the hub can be cut the same way with a small laser-cut template.

**Two consequences for the lead (also in section 9):**
- **(a) Height of the stack under the dome edge.**
  - In V4 the glass underside at the edge is z -71.1 and the seat plane is z -73: only 1.9 mm apart.
  - Silicone (3.2 mm), gasket (1.5 mm) and ring (3 mm) add up to about 7.7 mm, so the seat drops about 6 mm.
  - Either accept that (the lid stands about 6 mm higher on the pan; the dome holds a little more air; food room grows; the CFD's rim region differs), or trim the PC dome's edge.
  - With the inner sphere R169 from `cad/PARAMS_v4.md`, the edge moves from r 140.0 to r 136.4 for a 5 mm stack, or to r 135.0 for a 7 mm stack (est.), and the seat plane stays at z -73.
- **(b) Heat at the dome flange.**
  - The ring was not modelled.
  - A rough fin balance (est.) uses: pan rim 180 to 210 °C, contact about 4 mm wide, silicone k = 0.2 W/m·K, the ring losing heat to air at about 60 to 70 °C.
  - It puts the ring and the PC flange at about **80 to 115 °C**: 3.2 mm of silicone gives the lower end, 1.6 mm and a 260 °C pan the upper end.
  - The upper end is at PC's continuous limit.
  - Rev A should carry a thermocouple on the ring.

---

## 4. JLCPCB: getting two assembled boards

What you need to know, in order.

1. **Quantity.**
   - The minimum assembled quantity is **2 boards** [web R1: jlcpcb.com prototype assembly page].
   - JLCPCB makes at least 5 bare boards of each design and assembles as many of them as you ask [memory]. You get the spare bare boards.
2. **Economic or Standard assembly.**
   - **Economic** is for 2 to 50 boards and places parts on one side only, both surface-mount and through-hole [web R1].
   - **Standard** places on one or both sides [web R1].
   - Setup fees seen [web R1]:

     | Assembly | Fee seen on the current page | Fee in an older help article |
     |---|---|---|
     | Economic | about $8.18 | $8 |
     | Standard, one side | $25.56 | $25 |
     | Standard, two sides | $51.12 | $50 |

   - Economic cannot use V-cut panels [web R1].
   - **Design both boards with all parts on the top side, so Economic works.**
3. **Basic and extended parts.**
   - Basic parts sit permanently on JLC's machines: no fee [memory].
   - Every unique **extended** part costs **$3** for loading its feeder.
   - **"Preferred extended" parts are free on Economic** [web R1: jlcpcb.com assembly FAQ].
   - The ESP32-C3 module, the USB-C socket, the charger and the connectors are likely to be extended [memory]. Budget about $3 × 10 to 15 = $30 to $45 per design.
   - Prefer parts with large stock (1,000 or more), and give each a second choice.
   - Check stock on the day you order: parts run out. Out-of-stock parts can be pre-ordered through JLC's sourcing, which adds days to weeks [memory].
4. **Through-hole parts.**
   - Supported on both tiers [web R1].
   - They are soldered by hand or by wave and are counted as extended parts. A community report says they do not carry the $3 fee and cost about $3.50 for the first part plus about $0.02 per joint [web R1: forum.pedalpcb.com, community source].
   - Use surface-mount connectors where a good one exists.
5. **Files.** You upload three things [memory]:

   | File | What it holds |
   |---|---|
   | Gerber and drill files, zipped | RS-274X Gerbers and Excellon drill files |
   | BOM, CSV or Excel | Columns: Comment, Designator, Footprint, LCSC part number (C-number) |
   | Pick-and-place ("CPL") file | Columns: Designator, Mid X, Mid Y, Layer, Rotation |

   - KiCad add-ons write all three in JLC's format.
   - **Always check the parts' rotations in JLC's online preview before paying.** Polarised parts (LEDs, diodes, ICs, the module) are the usual mistakes.
   - JLC's engineers review the order and email if something is wrong [memory]. Answer quickly, or the order waits.
6. **Board options to pick** [memory, check on the order page]:
   - FR-4, 1.0 or 1.6 mm, 2 layers (4 if the layout needs it), lead-free HASL or ENIG.
   - **For the power board at the foot of the neck, choose a high-glass-transition laminate (TG155 or higher) if the order page offers it.** Its plate runs 79 to 92 °C, up to about 108 °C in the pessimistic case, and 110 to 120 °C when the fan starts on a hot lid [E-B6].
   - The head board sits at about 50 to 56 °C [E-B7]; standard FR-4 is fine.
7. **Firmware.**
   - JLC does not load firmware [memory]. You flash it yourself over the board's USB-C socket, which the ESP32-C3's built-in USB allows.
   - Bring the boot and reset buttons (or pads) out to where you can reach them in the assembled head.
8. **Lead time and cost.**
   - Not confirmed.
   - Typical: bare boards 1 to 3 days, assembly 2 to 4 days once parts are in stock, DHL 3 to 7 days, so about 1.5 to 2 weeks in total [memory].
   - Two assembled copies of each of the two boards: about $100 to $250 including parts and fees, before shipping and import duty (est.).
9. **One order or several?** JLCPCB, JLC3DP and JLCCNC take separate orders. Whether they can ship together is not confirmed [memory, check]. Import duty on goods from China may apply at checkout or on delivery.

---

## 5. Recommendation table: one row per custom part of P1

How to read it:
- **"Fit"** is the tolerance to design fits with.
- **"Sees / survives"** compares the part's hottest normal-use temperature (sources as tagged) with what the material takes.
- Prices are for one part, an order-of-magnitude estimate before shipping (est.); confirm each by uploading the STEP file.
- P1's taller drum and bought blower are not in the simulations. Its drum and plate temperatures are taken as the V4 values (est.).

| # | Part | Process and material | Colour, finish | Design rules this part must respect | Fit | Sees / survives (°C) | Price (est.) | Risk | Fall-back |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Dome** Ø280 × 3, R172, Ø92 hole | **JLCCNC machining, clear polycarbonate**, from a block of about 310 × 310 × 80 mm | Clear; both faces polished transparent (ask for mechanical polish; vapour polish only with an anneal after) | Wall 3.0 (plastic minimum 1.5) [web R1]; fits 950 × 560 × 120 [web R1]; flat clamping flange at the edge, **no holes in the PC**; edges broken R0.5; send STEP plus PDF drawing; optional fall-back hole ring (lead decisions 10.7) | ISO 2768-m default (±0.5 on Ø280) [web R1; memory]; call out wall 3.0 ±0.2, hole Ø92 +0.2/0, flange flatness 0.3 (est. achievable) | Inner face 87 Medium, 92 Low, 104 on a 260 °C pan [CFD]; fan off 120 to 140 [K09] / PC 115 to 125 continuous in dry air, heat-deflection 137 to 142 [K09] | $250 to $800 | **Medium to high**: block stock, a thin shell moving, clarity, cost | Cast PMMA, same program (clearer; about 95 °C limit [memory]; fan on, pan ≤ 230 °C); MJF PA12 dome on its edge (opaque); bought or vacuum-formed PC (off JLC) |
| 2 | **Rim seat ring** (rigid ring on the silicone) | **JLCCNC sheet: aluminium 5052, 3.0 mm**, laser cut | Deburred; bead blast or anodise only if offered (unconfirmed) | 0.5 to 6.0 mm, holes ≥ 1 mm and ≥ ½ thickness, ≤ 800 mm [web R1] (use holes ≥ thickness: Ø3.4 for M3); screws on two circles outside r 125 to 162; one hole pattern shared by every ring in the stack | Laser profile ±0.1 to 0.2 [memory]; flatness about 0.5 over 330 (est.); the silicone takes it up | Not modelled: about 80 to 115 (est., 3.3) / aluminium: no limit here | $15 to $40 | Low for the part; medium for the dome next to it (heat, growth) | JLCCNC machined 6061 ring with a centring step and a gasket groove, $50 to $150 |
| 3 | **Seal clamp bands**, inner and outer | JLCCNC sheet: aluminium 5052, 1.5 to 2.0 mm | As row 2 | As row 2; screw heads and nuts never in the pan-contact band; outer band clear of the 12.5 in pan's outside wall | As row 2 | As row 2 (outer band cooler) | $5 to $15 each | Low | 304 sheet, same rules |
| 4 | **Dome clamp ring** (over the dome flange) | JLCCNC sheet: aluminium 5052, 2.0 mm | As row 2 | Inside edge 1 to 2 mm short of the dome's curved surface; gasket under it; screws outside the PC flange | As row 2 | As row 2 / – | $10 to $25 | Low | Machined 6061 with a recess for the flange |
| 5 | **Hub** (flange, lugs, sleeve, well with L-slots, 6 ribs) | **JLC3DP MJF PA12** (PA12S-HP black, or PA12-HP dyed black) | Black, matte | Walls ≥ 1.0 (sleeve 2.75, ribs 1.2 OK) [web R1]; **no fine thread**: coarse thread (pitch ≥ 3, depth ≥ 1.2, radial clearance 0.35) or a bayonet or screw clamp; L-slot depth 1.0 → ≥ 1.5 with 0.3 radial and 0.4 axial clearance; R3 rounds kept; no closed cavities | ±0.3 or ±0.3 % [K12]; static gaps 0.2 to 0.4, moving 0.6 [web R1] | Fresh side 37 to 41; well bore 72 to 80; about 100 as steam with the fan off [M1.3] / PA12 heat-deflection 175 at 0.45 MPa [P04], long-term ≤ 100 to 110 [K12] | $10 to $25 | Low to medium (thread and bayonet fits) | JLCCNC POM hub with a real fine thread (L-slots need a slot cutter), $60 to $150 |
| 6 | **Clamp nut with 6 posts** (roof of the air-wash slot) | JLC3DP MJF PA12 | Black | Posts ≥ Ø3; **post-to-cap clearance 0.4 → ≥ 0.7** so that print scatter never lets the posts land before the 12 ribs (lead decisions 12.4 item 10); thread or clamp to match row 5; a locking click, no glue | As row 5; slot height 6.5 ±0.5 over the stack (est.) | About 36; 100 as steam [M1.3] / as row 5 | $8 to $20 | Low | JLCCNC POM |
| 7 | **Cartridge top cap** (slot-floor cone, nozzle lip with 12 ribs, skirt with key ribs, seal groove, flared mouth) | **JLCCNC machining, POM (acetal copolymer)**, turned and milled | Black or natural | Walls **≥ 1.5** [web R1] (V4 1.2: thicken downward, keep the slot-floor surface); ribs 1.0 → **1.5 wide** (nozzle area 9.25 → about 9.13 cm², est.); inside corners R ≥ 0.5; the G5 bead becomes a groove for a bought O-ring; drawing calls out rib height above the lip crest 2.00 ±0.05 and the lip radius; a second cap with a 1.5 mm nozzle (lead decisions 12.5 item 11) | ±0.05 on callouts [web R1: typical]; ISO 2768-m elsewhere | Hottest point 86 Medium, 91 Low, 102 on a 260 °C pan [M1.3]; fan-off abuse 120 to 130 [K09] / POM heat-deflection about 100 to 110 at 1.8 MPa, long-term about 100, melts about 165 [memory]. **Grows about 0.8 mm across Ø146 per 50 K, against 0.12 mm for steel** (est.) | $30 to $90 | Medium (thermal growth against the basket; cost) | MJF PA12 caps with 1.5 / 2.0 / 2.5 mm nozzles (cheap, but ±0.3 and bowing); JLCCNC PEEK if stocked (heat-proof, dear) |
| 8 | **Chimney** with bayonet ears and magnet pocket (may merge into the machined cap) | JLC3DP MJF PA12 | Black | Ear engagement ≥ 1.5 (V4 1.0) with 0.3 to 0.4 clearance; magnet pocket with crush ribs (magnet bought); wall ≥ 1.0 round the carbon block | As row 5 | Filtered gas 72 to 80; about 120 in a soak [M1.3] / as row 5 | $5 to $12 | Low to medium (ear wear) | Turned in POM as one piece with the cap |
| 9 | **Cartridge frame** Ø146 with flange and comb ribs | JLC3DP MJF PA12 | Black | Flange 1.0 → 1.2 (minimum 1.0 [web R1]); comb ribs 1.4 OK; the lower edge is the G10 face (land 2.0, gap < 0.5): rib the ring so that it does not bow; filter-disc clamp per the filter research | ±0.3 / 0.3 %; bow 0.3 to 0.8 possible [K12] | Frame 73 to 81 [M1.3]; abuse 120 to 130 [K09] / as row 5 | $8 to $20 | Medium (flatness of the G10 joint) | Turned POM ring |
| 10 | **Basket**: drum with hem, flange, perforated cone (R1.5 T2.0), drip dish, ledge | **JLC3DP SLM 316L stainless, one piece** | Bead blast; passivate at home with citric acid [K09 5.3] | Wall **≥ 1.0** (JLC recommends 1.5 [web R1]; ask for both prices); same inside shape as V4 (thicken outward); holes modelled so that they land at 1.5 ±0.1 (accuracy ±0.3 [web R1]: order a test coupon or check with pin gauges); open area ≥ 12.0 cm² after printing and no hole over 2.0 mm (lead decisions 12.3 item 12); the cone (38° from horizontal) and the flange overhang, so **print hem down** to put supports on the dirty side, not the food side; mesh sleeve held mechanically (row 11); snap hem and ledge redrawn as printed features | ±0.2 best, holes ±0.3 [web R1] | Dish 92 / 100 Medium, 104 / 110 Low, 108 / 117 on a 260 °C pan, 127 / 128 with a leaky seat [CFD]; fan-off abuse 150 to 215 [K09] / 316L: no limit | $60 to $200 | **High**: holes on an overhang, **mass 204 g at 1.0 mm and 306 g at 1.5 mm against 71 g** (est.), which the cartridge snap and bayonet must carry | (1) SLM titanium TC4, 113 g at 1.0 mm (est.), dearer; (2) JLCCNC 6061 turned with holes drilled on a 4th axis ($150 to $400 est.; hand wash only [K09]); (3) JLCCNC 304 0.5 mm flat pieces with tabs, formed by hand (cone flat pattern: sector 284°, radii 52.0 to 63.3 mm, est.); least foolproof |
| 11 | **Mesh-sleeve retainer** (holds the bought 40-mesh cloth in the cone) | JLCCNC sheet: 304, 0.5 mm, laser-cut split ring, or clips printed into the basket | Natural | Holes and slots ≥ 1 mm and ≥ ½ thickness [web R1]; springs into a groove in the basket; no glue | ±0.1 to 0.2 [memory] | Cone wall 71 to 87 [M1.3] / 304: no limit | $3 to $10 | Low | Printed 316L clip ring with the basket |
| 12 | **Fan inlet guard** | JLCCNC sheet: 304, 0.5 mm, laser cut (Ø4 holes on a 4.8 mm hexagonal pitch, as V4) | Natural, deburred | Holes ≥ 1 mm and ≥ ½ thickness, webs 0.8 ≥ thickness [web R1]; fit to the bought blower's inlet ring | ±0.1 to 0.2 [memory] | Filtered gas 63 to 89; about 85 in a soak [M1.3] / 304: no limit | $3 to $15 | Low | MJF grille moulded into the lower drum (webs ≥ 1.0, holes about Ø3.8; recheck the open area) |
| 13 | **Lower drum** with the deck (blower mount, reed-switch pocket, skirt, seam lower lip, bayonet hooks) | JLC3DP MJF PA12 | Black, matte | Walls 1.5 to 2.0; rib the deck; captive-nut pockets for the blower; the hooks onto the hub lugs need 0.4 to 0.6 clearance (V4 0.25); **seam lower lip: MJF cannot hold the ≤ 0.2 mm edge radius** (about 0.3 to 0.5 mm as printed, est.; lead decisions 12.4 item 15); no closed cavities | ±0.3 / 0.3 % (±0.37 on Ø123, est.) | Exhaust 72 to 80, 89 worst; underside 37; soak 61 to 108 [M1.3; K09] / PA12 as row 5; metal spacers under screws near hot spots | $15 to $40 | Medium (bow, the lip edge, hook fit) | Separate seam-lip ring in machined POM or 6061, or in SLA JLC Temp Resin (heat-deflection 101 [web R1], no load) |
| 14 | **Drum top** (cap band): 30° seam upper wall, 4 struts, plate seat | JLC3DP MJF PA12 (a glass-bead grade if JLC has one) | Black, matte; seam walls as printed (dark, matte: lead decisions 12.3 item 11 satisfied) | Struts 1.2 ≥ 1.0 [web R1], recessed 2.0; seam 3.72 mm normal to the flow (±0.3 → about ±8 % of the area, est.): **set the seam width with one spigot fit and one stop face** between drum top and lower drum; plate on metal standoffs | ±0.3 / 0.3 % | Inside 72 to 80; skin outside 62 to 78; round the plate up to 108 (pessimistic) and 110 to 120 at a hot start [E-B6, E-B7] / PA12 long-term 100 to 110 [K12]: at its limit only round the plate | $12 to $35 | Medium | Machined POM seam ring; a glass-bead or glass-filled nylon from JLC if listed |
| 15 | **Aluminium plate** under the power board | JLCCNC machining 6061-T6 (or 5052 sheet, 1.5 mm, laser cut) | Anodised if offered, **but insulate with a gap pad and nylon washers anyway** (anodising is bare at holes and edges [memory]) | Board face flat; through holes or tapped M2.5 / M3 called out on the drawing; edges broken | ±0.05 on callouts [web R1] | Plate 79 to 92, pessimistic 108, hot start 110 to 120 [E-B6] / aluminium: no limit | $5 to $20 | Low | The 5052 sheet version |
| 16 | **Neck** Ø50 | JLC3DP MJF PA12 | Black | Walls 1.5; passage for the inter-board cable and its connector (connector size plus 1 mm); joined by screws into captive nuts or a bayonet with 0.6 clearance | ±0.3 | Neck air 50 to 80 [M1.3] / PA12 OK | $3 to $10 | Low | – |
| 17 | **Head shell** 74 × 23 | JLC3DP MJF PA12 (black) | Black, matte | Walls ≥ 1.5; USB-C opening = socket + 0.3 per side, the board located by bosses, not by the opening; cell-pack retention; captive-nut pockets | ±0.3; static 0.2 to 0.4 [web R1] | Head interior 50 to 56; under the rim up to 64 [E-B7] / PA12 OK | $6 to $15 | Low | – |
| 18 | **Service top cap** | JLC3DP MJF PA12 | Black | Thread pitch ≥ 2.5 to 3 with 0.35 to 0.4 radial clearance, or a bayonet with 0.6 clearance [web R1] | ±0.3 | As row 17 | $3 to $8 | Low | – |
| 19 | **Button cap** Ø44 | JLC3DP MJF PA12 | Black | **Gap 0.3 → ≥ 0.6 per side** (moving part [web R1]); a post onto the board's tactile switch; travel stop; any flexure 0.8 to 1.0 thick with strain ≤ 3 % (est.) | ±0.3 | As row 17 | $2 to $5 | Low | Cap floating on the switch alone |
| 20 | **Light ring** (3 segments on the 45° chamfer) | **JLCCNC machining, cast PMMA (clear)**, frosted | Frosted by bead blast, or left as machined (matte) and tested | Section ≥ 1.5 [web R1]; three segments or one ring with black MJF dividers; LED pockets; no sharp inside corners | ISO 2768-m; 0.2 to 0.3 clearance in the head | 50 to 64 [E-B7] / PMMA about 95 [memory]: about 30 K margin | $10 to $30 | Low to medium (look; light leaking between segments) | SLA JLC Temp Resin (faint yellow [web R1]) sanded; machined PC, frosted |
| 21 | **Small parts**: reed-switch carrier, magnet carrier, exhaust-probe clip, cable clips | JLC3DP MJF PA12; SLA JLC Temp Resin for tiny precise parts at ≤ 90 °C with no load | Black | MJF rules as row 5; resin parts: no snaps or threads under load [K10] | As process | 37 to 89 / PA12 or Temp Resin (101 [web R1]) | $1 to $5 each | Low | – |
| 22 | **Cutting templates**: filter disc, hub gaskets (the rim ring is its own template) | JLCCNC sheet: 5052, 1.5 to 2 mm, laser cut | Natural | Knife edges straight and burr-free; a hole for a punch | ±0.1 to 0.2 | Room / – | $5 to $15 | Low | MJF template (blunter edge) |
| 23 | **Head board** (ESP32-C3, USB-C, charger, LEDs, button) | JLCPCB fabrication and Economic assembly, 2 assembled (5 made) | FR-4 1.0 to 1.6 mm; HASL or ENIG | All parts on the top side; LCSC numbers; checked rotations (section 4) | – | 50 to 56 [E-B7] / parts rated 85 °C or more | $50 to $120 for 2 | Medium (stock on the day; rotations) | Standard assembly if a part must go underneath |
| 24 | **Power board** (12 V boost, blower plug, probe and thermostat terminals) | JLCPCB, as row 23; **TG155 or higher** if offered | As row 23 | As row 23; parts rated ≥ 105 to 125 °C | – | Plate 79 to 108, hot start 110 to 120 [E-B6] / FR-4 TG155 or higher; parts 125 °C | $50 to $130 for 2 | Medium (heat grade of the boost converter, lead decisions 12.6 item 10) | – |

**Notes on the rows:**
- **Row 1, why not glass now:** a holed glass dome can only come from a lid factory sample run [P04; K09], which is weeks to months away. The founder has said glass comes later.
- **Row 7, why machined POM:**
  - The 2.0 mm nozzle is the most sensitive dimension of the air path. A 1.5 mm nozzle left the glass dirty and a 3 mm one was worse on every count (lead decisions 12.2).
  - An MJF cap would hold the gap only to about ±0.3 mm (±15 %), and a 150 mm MJF disc can bow 0.3 to 0.8 mm [K12], which would make the jet uneven round the dome.
  - A machined POM cap holds about ±0.05 mm. It is a low-friction plastic that will not scratch the PC dome where its ribs touch it, and it is easy to machine [web R1: third-party machinability ranking].
  - Its weak point is thermal growth (row 7): the snap and the seals at Ø146 must be drawn for both 20 °C and 80 to 100 °C.
- **Row 10, the basket:**
  - Printed stainless is the only JLC route to a one-piece basket with this shape. Laser-cut sheet cannot be drawn into a cup [web R1: flat parts and bends only].
  - JLC's 1.5 mm advice for metal walls [web R1] triples or quadruples the mass, and the V4 hem snap (0.32 mm interference on a 0.35 mm sheet) was drawn for a 71 g basket.
  - The CAD step must redraw the hold for 200 to 300 g, and the lead should decide between 316L at 1.0 or 1.5 mm and titanium (section 9).
- **Rows 13 and 14, the seam lip:** P1 will have the printed edge of about 0.3 to 0.5 mm (est.). Lead decisions 12.4 item 15 already plans to compare 0.2 and 0.5 mm edges, so P1's seam smoke test (spec A7) doubles as that check. If capture is seen, the machined lip ring is the fix.

---

## 6. Design rules for the CAD step (by process)

### 6.1 MJF nylon (JLC3DP)

| Rule | Value | Source |
|---|---|---|
| Wall | ≥ 1.0 mm (use 1.5 to 2.0 on housings) | [web R1] |
| Clearance, static fit | 0.2 to 0.4 mm per side | [web R1] |
| Clearance, moving parts (button, bayonets, threads, hinges) | **0.6 mm per side** | [web R1] |
| Holes | ±0.3 mm. Model M3 clearance holes at Ø3.5 | [web R1]; (est.) |
| Accuracy | ±0.3 mm up to 100 mm, ±0.3 % above. Flat areas over about 100 mm can bow 0.3 to 0.8 mm: rib them; never make a printed flat face the only sealing face | [K12] |
| Captive nuts | Hex pocket = nut across-flats + 0.3 mm (M3: 5.8 mm across flats; depth = nut + 0.3) | (est.) |
| Screws | Thread-forming screws for plastics: M3 pilot hole about 2.5 to 2.7 mm, boss outside diameter ≥ 2.5 × the screw | [memory] |
| Heat-set inserts | None, per the brief | brief |
| Threads | Pitch ≥ 2.5 to 3 mm, 0.35 to 0.4 mm radial clearance. No threads under about M8 | (est.) |
| Snap fits | Design strain ≤ 3 % (PA12 elongation at break about 20 % [memory]) | (est.) |
| Closed cavities | None. Every cavity gets powder escape holes (≥ 2.5 mm; use 4 mm) | [web R1 for 2.5 mm] |
| Hot parts | Under clamping screws in parts that run over about 90 °C (drum top round the plate), use bought metal spacers or compression limiters, so the nylon is not crushed while hot | (est.) |
| Edges | The sharpest edge MJF prints is about 0.3 to 0.5 mm radius | (est.) |
| Size | Envelope 370 × 276 × 360 mm. Ø280 parts only on edge | [web R1] |

### 6.2 SLA resin (JLC3DP, JLC Temp Resin)

| Rule | Value | Source |
|---|---|---|
| Wall | ≥ 0.8 mm | [web R1] |
| Clearance | 0.2 mm static, 0.5 mm moving | [web R1] |
| Escape holes | ≥ 2.5 mm | [web R1] |
| Heat | Heat-deflection 101 °C at 0.45 MPa: use only below about 90 °C, unloaded | [web R1]; (est.) |
| Brittle | No snaps; no threads or press fits that carry load | [K10] |

### 6.3 Machined plastic and metal (JLCCNC)

| Rule | Value | Source |
|---|---|---|
| Wall | Plastic ≥ 1.5 mm; metal ≥ 0.8 mm | [web R1] |
| Size | 3-axis envelope 950 × 560 × 120 mm | [web R1] |
| Tolerance | Default ISO 2768-m. Put every critical dimension on a PDF drawing (±0.05 is routine, ±0.02 the best) | [web R1] |
| Inside corners | Radius ≥ the cutter radius: 0.5 mm minimum, 1 mm or more preferred; pockets no deeper than about 4 to 6 × their width | [memory] |
| Threads | Tapped holes M2.5 to M6 called out on the drawing | [memory] |
| Clear parts | Ask for transparent polishing (confirmed for acrylic only [web R1]); keep clear faces free of sharp inside corners the polisher cannot reach | (est.) |
| Thermal growth | Per 100 mm over a 50 K rise: POM about 0.55 mm (110 × 10⁻⁶/K), PC and PMMA about 0.35 mm (65 to 70), PA12 about 0.5 mm (about 100), aluminium 0.12 mm (23), 316L 0.08 mm (16) [memory]. Any plastic-to-metal fit over about Ø50 that must work hot and cold needs this allowance | [memory]; (est.) |

### 6.4 Laser-cut sheet (JLCCNC)

| Rule | Value | Source |
|---|---|---|
| Material | 5052 or 304, 0.5 to 6.0 mm | [web R1] |
| Holes | ≥ 1 mm and ≥ ½ thickness; use ≥ thickness | [web R1]; (est.) |
| Length | ≤ 800 mm | [web R1] |
| Bends (if any) | Inside radius ≥ thickness; flange ≥ 4 × thickness; holes ≥ 2 × thickness + radius from a bend | [memory] |
| Shape | Flat parts only, unless JLC confirms forming | (est.) |

### 6.5 Printed metal (JLC3DP SLM)

| Rule | Value | Source |
|---|---|---|
| Wall | 1.5 mm recommended (1.0 mm to be asked) | [web R1] |
| Accuracy | Best ±0.2 mm; holes ±0.3 mm; empty internal features about -0.5 mm | [web R1] |
| Overhangs | Under about 45° from horizontal need supports: orient so supports land on non-food faces | [memory] |
| Finish | Bead blast; passivate | [K09] |

### 6.6 Air path (applies to every process)

- Each critical gap must be set **inside one part**, or by **one locating fit plus one stop face**, never by two free printed surfaces. The four critical gaps and what sets each:

  | Gap | Set by |
  |---|---|
  | Nozzle 2.0 mm | The cap's ribs on the dome |
  | Seam 3.72 mm | A spigot fit between the two drum parts |
  | Slot inlet 6.5 mm | The hub's sleeve end and the cap, both located from the dome |
  | Shadow gap about 5 mm | The drum on the hub |

- Keep the flow areas of `cad/out_v4/checks.txt`. Where a P1 rule thickens a feature (cap ribs, nut posts, hub ribs), CAD reports the new area. Rough figures (est.):

  | Change | Flow area |
  |---|---|
  | Cap ribs 1.0 → 1.5 mm | Nozzle 9.25 → 9.13 cm² |
  | Nut posts Ø3 → Ø6 (only if screws pass through them) | Slot at the posts 21.98 → 20.84 cm², still over the 19.1 cm² spec |

---

## 7. What to order from where, and the rough total

All prices are estimates; upload each STEP file for a real quote.

| Order | Parts | Estimate |
|---|---|---|
| JLCCNC machining | PC dome (row 1); optional PMMA dome; 2 POM caps, 2.0 and 1.5 mm nozzles (row 7); PMMA light ring (row 20); aluminium plate (row 15) | $350 to $1,050 |
| JLCCNC sheet metal | Rim seat ring, 2 clamp bands, dome clamp ring, fan guard, mesh retainer, templates (rows 2 to 4, 11, 12, 22) | $50 to $150 |
| JLC3DP | MJF set (hub, nut, chimney, frame, both drum parts, neck, head, top cap, button, small parts), ordered twice for spares; SLM 316L basket | MJF set $70 to $200 per copy; basket $60 to $200 |
| JLCPCB | Two boards, 2 assembled each (5 bare made) | $100 to $250 |
| **Total** | | **About $700 to $2,000** before shipping and duty; the PC dome and the basket are most of the spread |

**Before paying, upload every STEP file to the instant quotes and read JLC's design-check warnings.** For the dome, the basket and the cap, add a note asking the engineer to confirm in writing:
- the stock (PC block thickness);
- the wall they will accept (316L at 1.0 mm);
- the finish (transparent polish on PC).

---

## 8. Unconfirmed: what you must check on JLC's site before ordering

JLC3DP:
1. MJF: is PA12-HP offered dyed black, and what is PA12S-HP? (Black and grey were seen.) What are PAC-HP and 3301PA, and is any of them glass-bead or glass-filled, with a heat-deflection figure?
2. MJF and SLA price for each part: upload the STEP files. No per-cm³ price was found; "from $1.00" is only the starting price.
3. SLA maximum build size and the heat-deflection figure of every resin other than JLC Temp Resin (101 °C).
4. SLM 316L:
   - will JLC print 1.0 mm walls over a Ø148 part, or only 1.5 mm?
   - smallest hole it guarantees, and whether 1.5 mm holes on a 38° slope come out open;
   - its build envelope (is the 780 × 780 × 530 mm figure for metal?);
   - price at 1.0 and 1.5 mm;
   - bead-blast option.
5. SLM titanium TC4: price and wall for the same basket.
6. Is there any aluminium printing? (Not found.)
7. Is there vacuum casting, and in what materials? (Not found; not needed for P1.)
8. Any food-contact or skin-contact statement for any material. (None found.)
9. Post-processing on offer: dyeing, sanding, vapour smoothing of nylon, painting.

JLCCNC:

10. Polycarbonate:
    - largest block in stock (needs about 310 × 310 × 80 mm);
    - whether "transparent polishing" or vapour polishing is offered on PC (only confirmed for acrylic);
    - the price of the dome.
11. Cast acrylic block of the same size, and the price of the PMMA dome.
12. POM bar of Ø160 mm or more for the cap; whether PEEK is stocked.
13. Finishes: anodising (colours, thickness), bead blasting, on machined and on sheet parts.
14. Sheet metal:
    - the thickness steps (1.5, 2.0, 3.0 mm in 5052; 0.5 mm in 304);
    - flatness of a 332 mm ring;
    - deburring;
    - the 800 mm limit;
    - minimum order value.
15. How to send a PDF drawing with tolerances and threads with the order.

JLCPCB:

16. Today's setup fees and the $3 extended-part fee.
17. Basic, extended or preferred status and stock of every part on the day of ordering.
18. Through-hole pricing.
19. Laminate options (TG155 / TG170) for the power board.
20. Whether conformal coating is offered.
21. Lead time.

All three:

22. Whether the three JLC sites can ship together, and the import duty and shipping cost to you.

---

## 9. Issues for the lead

1. **Seal stack under the dome edge (brief direction 6).**
   - The flat silicone sheet, gasket and metal ring add about 5 to 9 mm under the dome edge, which sits only 1.9 mm above the V4 seat plane.
   - Choose:
     - (a) accept a seat about 6 mm lower: the lid stands higher on the pan; the CFD's rim region differs; or
     - (b) trim the PC dome's edge from r 140 to about r 135 to 136.4 (est.) to keep z -73.
   - Also confirm the rim seal construction of 3.3: sheet held at its margins only; dome clamped by a flange with no holes in the PC.
2. **Heat at the PC dome's edge.**
   - The metal ring above the pan rims was not simulated.
   - A rough estimate puts it at about 80 to 115 °C, at PC's continuous limit on a 260 °C pan.
   - Ask for a quick check, a thermocouple on the ring in Rev A, and a rule that the PC dome is never left on a hot pan with the fan off.
3. **The basket's mass and hold.**
   - JLC recommends 1.5 mm walls for printed metal. That gives a basket of about 204 g at 1.0 mm or 306 g at 1.5 mm (316L), against 71 g.
   - The V4 hem snap and the cartridge bayonet were drawn for 71 g.
   - Decide between 316L at 1.0 or 1.5 mm and titanium (about 113 g at 1.0 mm, dearer), and have CAD redraw the hold.
   - Also: the hole accuracy is ±0.3 mm on 1.5 mm holes, so the 12.0 cm² open-area floor (lead decisions 12.3 item 12) needs an acceptance check on the part.
4. **Tolerance rules that change V4 features:**
   - MJF moving clearance 0.6 mm (button gap 0.3, hook gap 0.25, the 1.0 mm L-slot ears);
   - machined-plastic minimum wall 1.5 mm (cap wall 1.2, ribs 1.0);
   - the fine hub thread.
   - None changes the air path by more than about 1 % of an area (6.6), but CAD must report each.
5. **Seam lip edge:** printed nylon gives about 0.3 to 0.5 mm, not ≤ 0.2 mm. The proposal is to accept it for P1 and let the seam smoke test (spec A7) double as the 0.2 against 0.5 mm comparison of lead decisions 12.4 item 15, with a machined lip ring as the fix.
6. **Thermal growth of plastic against steel at Ø146:** about 0.3 mm of radius over a 50 K rise. The P1 snap between the basket and the cartridge, and the G10 ledge joint, must be drawn to work both cold and hot. In production, glass-filled PP grows much less.
7. **The bought blower's ambient rating.**
   - Typical 75 mm blowers are rated to about 70 °C ambient [memory].
   - The fan-chamber gas is 72 °C at Medium, 80 °C at Low and 89 °C over a 260 °C pan at Low [M1.3].
   - The bought-parts research should check this. It may rule out some blowers or call for a high-temperature grade.
8. **Food safety of P1.**
   - None of its JLC materials has a food-contact statement: printed nylon, printed 316L, machined PC of unknown grade, POM of unknown grade.
   - Decide whether food cooked under P1 is eaten, and say so in the assembly guide.
9. **Lighter dome.**
   - The PC dome weighs about 260 to 310 g against 537 g of glass, so the lid presses about 30 % less on the seal.
   - The seated-rim leak assumed in the CFD (0.10 L/s) may be exceeded.
   - Rev A should check the seat by smoke, and a ballast ring may be needed.
10. **Fall-back hole ring in the dome (lead decisions 10.7).** It is cheap to machine into the PC dome, taped shut. Confirm whether P1 keeps it.
11. **Silicone sheet size:** at least 350 × 350 mm, preferably 3.2 mm thick (3.2). The 12 × 12 in sheets in P04 are too small.

---

## 10. Sources

Search results seen in this study (10 searches; no pages fetched):
- JLC3DP JLC Temp Resin: [jlc3dp.com/help/article/jlc-temp-resin](https://jlc3dp.com/help/article/jlc-temp-resin)
- JLC3DP design guideline: [jlc3dp.com/help/article/3D-Printing-Design-Guideline](https://jlc3dp.com/help/article/3D-Printing-Design-Guideline), [jlc3dp.com/help/article/212-3D-Printing-Design-Guideline](https://jlc3dp.com/help/article/212-3D-Printing-Design-Guideline)
- JLC3DP wall thickness: [jlc3dp.com/blog/3d-print-wall-thickness](https://jlc3dp.com/blog/3d-print-wall-thickness)
- JLC3DP capabilities: [jlc3dp.com/capabilities/3d-printing-service](https://jlc3dp.com/capabilities/3d-printing-service), [jlc3dp.com](https://jlc3dp.com/)
- WJP guideline: [jlc3dp.com/help/article/wjp-products-design-guidelines](https://jlc3dp.com/help/article/wjp-products-design-guidelines)
- BJ-316L: [jlc3dp.com/blog/bj316l-metal-3d-printing-now-available-at-jlc3dp](https://jlc3dp.com/blog/bj316l-metal-3d-printing-now-available-at-jlc3dp), [jlc3dp.com/help/article/bj-316l-stainless-steel](https://jlc3dp.com/help/article/bj-316l-stainless-steel)
- SLS against SLM: [jlc3dp.com/blog/sls-vs-slm](https://jlc3dp.com/blog/sls-vs-slm)
- MJF materials: [jlc3dp.com/help/article/PA12-HP-Nylon](https://jlc3dp.com/help/article/PA12-HP-Nylon), [jlc3dp.com/help/article/pa12s-hp-nylon](https://jlc3dp.com/help/article/pa12s-hp-nylon), [jlc3dp.com/help/article/PA11-HP-Nylon](https://jlc3dp.com/help/article/PA11-HP-Nylon), [jlc3dp.com/help/article/pac-hp-nylon](https://jlc3dp.com/help/article/pac-hp-nylon), [jlc3dp.com/help/article/3301pa-nylon](https://jlc3dp.com/help/article/3301pa-nylon)
- TPU: [jlc3dp.com/blog/tpu-vs-pla](https://jlc3dp.com/blog/tpu-vs-pla), [jlc3dp.com/blog/flexible-3d-printing-filament](https://jlc3dp.com/blog/flexible-3d-printing-filament)
- JLCCNC plastics and polishing: [jlccnc.com/blog/polycarbonate-cnc-machining](https://jlccnc.com/blog/polycarbonate-cnc-machining), [jlccnc.com/help/article/polycarbonate-pc-cnc-machining](https://jlccnc.com/help/article/polycarbonate-pc-cnc-machining), [jlccnc.com/blog/vapor-polishing-cnc-plastics](https://jlccnc.com/blog/vapor-polishing-cnc-plastics), [jlccnc.com/blog/acrylic-polishing-guide](https://jlccnc.com/blog/acrylic-polishing-guide), [jlccnc.com/blog/acrylic-and-pmma-cnc-machining](https://jlccnc.com/blog/acrylic-and-pmma-cnc-machining), [jlccnc.com/help/article/POM-CNC-Machining](https://jlccnc.com/help/article/POM-CNC-Machining)
- JLCCNC capabilities: [jlccnc.com/capabilities/cnc-machining-service](https://jlccnc.com/capabilities/cnc-machining-service), [jlccnc.com/help/article/what-are-the-maximum-and-minimum-processing-sizes-for-cnc](https://jlccnc.com/help/article/what-are-the-maximum-and-minimum-processing-sizes-for-cnc), [jlccnc.com/blog/cnc-machining-design-limitations](https://jlccnc.com/blog/cnc-machining-design-limitations)
- JLCCNC sheet metal: [jlccnc.com/capabilities/sheet-metal-fabrication](https://jlccnc.com/capabilities/sheet-metal-fabrication), [jlccnc.com/help/article/materials-supported-in-sheet-metal-fabrication](https://jlccnc.com/help/article/materials-supported-in-sheet-metal-fabrication)
- JLCPCB assembly: [jlcpcb.com/solutions/pcb-prototype-assembly](https://jlcpcb.com/solutions/pcb-prototype-assembly), [jlcpcb.com/help/article/PCB-assembly-faqs](https://jlcpcb.com/help/article/PCB-assembly-faqs), [jlcpcb.com/help/article/pcb-assembly-price](https://jlcpcb.com/help/article/pcb-assembly-price), [jlcpcb.com/capabilities/pcb-assembly-capabilities](https://jlcpcb.com/capabilities/pcb-assembly-capabilities); community: [forum.pedalpcb.com](https://forum.pedalpcb.com/posts/350180)
- Vapour polishing of PC (general): [fictiv.com vapour against manual polishing](https://www.fictiv.com/articles/vapor-polishing-versus-manual-polishing-plastics-vaporizing-the-mystery)
- For comparison only: [formlabs.com High Temp Resin](https://formlabs.com/store/high-temp-resin/)

Project files used: `proto/PROTO_BRIEF.md`; `cad/PARAMS_v4.md`; `cad/out_v4/checks.txt` and `parts.json`; `docs/V2_lead_decisions.md` sections 10 to 12; `docs/electronics.md` B6, B7; `docs/materials_cleaning_assembly.md` 1.1 and 1.3; `analysis/cfd/fix/fix_final.md`; `research/P04`, `K09`, `K10`, `K12`.
