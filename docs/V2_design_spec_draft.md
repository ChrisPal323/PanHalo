# PanHalo V2: Design Specification, Draft D1

Document V2-SPEC-D1. Date: 23 November 2026. Author role: chief engineer, V2 programme. Status: **draft for the lead engineer's review**. Nothing in it has been measured yet.

**Basis.**
- The five shoot-out concepts (`docs/concepts/C1` to `C5`) and the three judges' verdicts.
- The lead engineer's notes 1 to 8.
- The research reports: R01, R02, K03, K04, K06, K08, K09, K10, K11, K12, K14, and the web-checked parts reports P01 to P04.
- The axisymmetric CFD runs (`analysis/cfd/results.json`, 4 cases).
- The project 1-D model (`analysis/model`).
- The provisional CAD (`cad/out_v2`, renders `v2b_*`).

All new numbers in this draft come from one sizing script that reuses the 1-D model's element functions with the V2 geometry: `analysis/spec_v2/v2_spec_sizing.py`, `v2_spec_report.py` and `v2_mass_cost.py`. Appendix B describes the scripts.

**Confidence.**
- Numbers marked *(est.)* are calculations on representative or recalled inputs.
- *[WEB]* marks a part datum from the P-reports.
- *[CFD]* marks a number taken from the existing CFD runs, which used a slightly different geometry (Appendix B).

---

## 0. Summary of decisions

**Base concept: C2 "Mono" (score 61.1) is the lid platform.** On top of it sits a C1-type puck, and the filtration is rebuilt following C3/C4 and the lead's notes 4 and 7. The concept is "C2's lid with a C1 puck on it", as the engineering judge proposed. It is changed in four ways the judges did not foresee.

1. **The consumable loads from below, inside the basket, so the glass hole no longer limits filter area.**
   - The particulate stage is a radial pleated cylinder of oil-proof mechanical glass media, OD 124 / ID 62 / 26 mm net pleat height, 77 vertical pleats, 0.118 m².
   - It sits under the glass in a Ø129 stainless basket, and the pleats drain grease to the tray.
   - Because the hole carries only the make-up annulus and a clean duct, the glass can shrink to **Ø280 mm with a Ø92 mm hole**. That is inside the one-third rule, and the glass is 80 g lighter than a Ø300 dome.
2. **Carbon is a laminar-channel honeycomb plug (Ø66 × 22 mm, 200 cpsi) in a chimney on the same cartridge.**
   - There is one consumable, and the bypass-critical boundary between dirty and clean air lies entirely inside it.
   - The granular carbon ring around the wheel that the judges proposed (10 mm of 6×12 at r 47 to 57) would cost about 60 Pa at Normal by Ergun: two-thirds of the whole noise budget. It is rejected (section 10).
3. **The duty is cut to Quiet 3.0 / Normal 4.0 / Boost 6.0 L/s**, with a 2.5 L/s Simmer floor.
   - Normal needs **94 Pa clean, including hot-gas correction**, and the dome sits at −14 Pa.
   - A Ø80 mm scroll-less backward-curved wheel at 4,330 rpm gives an estimated **44.6 dBA at 1 m with no installation credit**.
4. **Auto is a temperature-scheduled flow, not a thermostat loop.** The CFD heat-pickup trend and K03 §1.9 agree that exhaust temperature falls only about 3.5 K per extra L/s, so a set-point loop would sit in Boost during every sear.
   - A hard fire stop is added: a firmware rate and level trip plus a 170 °C hardware thermostat in the motor supply.
   - A silicone check-skirt closes the make-up path when the fan stops, so the lid then smothers a pan fire and sends fan-off fumes through the filters.

**Headline estimates.**

| | |
|---|---|
| Height | 65 mm above the glass, 45 mm below |
| Puck | Ø123 pebble with one 5 mm exhaust reveal |
| Knob | Ø74 head floating on a lit halo, on a Ø50 neck |
| Mass | **944 g** with 3.0 mm glass; 976 g with 3.2 mm glass |
| Cooks per charge | 10 typical cooks per charge of one 18650 (8 at end of cell life) |
| Filtration | Mechanical particulate stage, about 65 to 85 % single-pass by smoke mass and durable under oil; carbon about 48 % initial single-pass at Normal |
| Cartridge life | About 30 cooks |
| Ex-works cost | **$46 at 1k units, $32 at 10k units** (Plan basis, contract-manufacturer overhead included) |

The lead's target of $25 to 28 landed is not reachable at launch volumes for any concept in the shoot-out; section 4.3 gives the honest route.

---

## 1. Product definition and requirements

### 1.1 Definition

PanHalo V2 is a universal, see-through, sealed lid for 26, 28 and 30 cm frying pans and sauté pans. A battery fan module draws fumes from under the dome through three stages:
- a washable stainless grease and flame stage;
- a pleated mechanical particulate filter;
- an activated-carbon stage.

It returns filtered air to the room. Clean room air enters from above the module and is blown as a wall jet under the glass ("air-wash"). This keeps every rim gap flowing inward and the glass fog-free.

The product is not an air purifier or a range-hood replacement, and it is not "smokeless". It is rated for electric, induction and gas hobs. On gas, the flame must stay within the pan base.

Four user-separable parts:

| # | Part | User action | Cleaning |
|---|---|---|---|
| 1 | **Dome assembly** (glass, rim, hub, nut, gaskets, check-skirt), permanent | none | Dishwasher |
| 2 | **Basket** (stainless cup with a welded flame-trap sleeve and solid tray) | twist off from below with the cartridge | Dishwasher |
| 3 | **Cartridge** (pleated particulate cylinder, carbon honeycomb chimney, top cap that forms the air-wash slot floor) | replace about every 30 cooks | Never washed |
| 4 | **Power puck** (puck, neck, knob: fan, cell, electronics, halo) | push-and-twist off | Wipe only (IPX4) |

### 1.2 Operating modes

All flows are referred to room air at 25 °C (a mass flow in disguise). "Hot" flow is the actual volume at the fan.

| Mode | Flow L/s (CFM) | Hot flow at fan L/s | When |
|---|---|---|---|
| Simmer | 2.5 (5.3) | 3.5 | Auto only, after 3 min with exhaust below 50 °C |
| Quiet | 3.0 (6.4) | 4.05 | Auto floor; gentle cooking; run-on |
| **Normal** | **4.0 (8.5)** | **5.17** | Auto default; reference duty for noise |
| Boost | 6.0 (12.7) | 7.37 | Button, tilt, steam burst, exhaust above 85 °C |

### 1.3 Requirements

The design column is the estimate for this specification (clean cartridge, 230 °C empty pan, electric or induction) unless stated otherwise. "V" in the last column refers to the test IDs in section 9.

| ID | Requirement | Target (must / goal) | Design estimate | Verify |
|---|---|---|---|---|
| R1 | Through-flow, delivered within ±10 % until "filter due" | 3.0 / 4.0 / 6.0 L/s | Constant-flow control (5.3.4) | A1 |
| R2 | System pressure at Normal, clean, hot | ≤ 95 Pa (goal ≤ 90) | 94 Pa | A1 |
| R3 | Dome under-pressure | ≥ 5 Pa at Quiet; 8 to 15 Pa at Normal | 8.8 / 14.0 Pa | A1, A2 |
| R4 | Containment, lid seated | No visible smoke escape at Quiet to Boost on 26/28/30 cm pans; inflow at every rim gap | CFD: 100 % capture at 3 to 7.5 L/s [CFD] | A2, CFD-1 |
| R5 | Noise at 1 m (free-field equivalent), clean | Quiet ≤ 41, **Normal ≤ 45**, Boost ≤ 52 dBA; no tone more than 6 dB above the adjacent third-octaves | 41.0 / 44.6 / 50.2 dBA, bare-fan basis, **no installation credit** | A5 |
| R6 | Noise at Normal when filter is due | ≤ 48 dBA | 47.2 dBA (media ×1.6) | A5 + F3 |
| R7 | Particulate, single pass, after oil/IPA discharge | PM2.5 by mass ≥ 65 % (goal 75 %); PM1 ≥ 55 % | 65 to 85 % by smoke mass; MPPS 50 to 75 % | F1 |
| R8 | Odour stage, initial single-pass for a well-adsorbed probe (toluene) at Normal | ≥ 45 % | 48 % (58 % at Quiet) | F2 |
| R9 | Cartridge life to "filter due" | ≥ 25 typical cooks (goal 35) | 20 to 40 (grease-limited); carbon 18 to 36 | F3 |
| R10 | Consumable | Cost of goods (COGS) ≤ $2.5 at 1k, ≤ $1.8 at 10k; retail ≤ $10 each, ≤ $0.35 per cook | $2.3 / $1.7 | 4.3 |
| R11 | Exhaust temperature at Normal, 230 °C pan, electric/induction | ≤ 75 °C | 74 °C (84 °C with a 260 °C pan) | A3 |
| R12 | Hot-side rating (fan, wheel, cartridge, hub, deck, seals) | 85 °C continuous on electric/induction; 120 °C continuous on gas; 150 °C survival (fan off) | Material choices in 4.1 | A3, S2 |
| R13 | Cell temperature | ≤ 45 °C in normal use; ≤ 60 °C in a 60-min fan-off boil (goal); never above 75 °C; hardware cut-off opens at ≤ 77 °C | K08/K09 knob estimates 30 to 46 °C normal, about 59 °C gas abuse | S1, S2 |
| R14 | Touch temperatures | Head and grip ≤ 50 °C; puck top ≤ 60 °C in use | Head in room air, neck thermal break (K09: 30 to 37 °C) | S1, U1 |
| R15 | Fan-off behaviour | Fan-off chimney leaves only through the filters (check-skirt); fan stops within 3 s of a flare; lid smothers a pan fire | 5.3.4, 7.4 | S2, S3 |
| R16 | Runtime | ≥ 8 typical cooks per charge when new; ≥ 6 at end of cell life; ≥ 3 h continuous Normal; protected reserve ≥ 45 min Quiet | 10.4 / 7.9 cooks; 3.0 h; 62 min | E2 |
| R17 | Charging | USB-C 5 V, any C-to-C or A-to-C source; ≤ 3.5 h; no fan while VBUS is present (hardware) | 1.0 A linear, about 3.3 h | E1 |
| R18 | Mass, complete lid | ≤ 950 g goal / ≤ 1,000 g must | 944 g (3.0 mm glass); 976 g (3.2 mm) | 4.2 |
| R19 | Size | ≤ 65 mm above glass; ≤ 45 mm below; puck ≤ Ø125; lid Ø ≤ 315 | 65.0 / 45.0 / Ø123 / Ø312 | CAD |
| R20 | Headroom and storage | Basket bottom ≥ 10 mm above the counter when the lid rests rim-down; ≥ 40 mm above the floor of a 45 mm-deep 26 cm pan | 11.5 mm; 44 mm | CAD, U1 |
| R21 | Cleaning | Dome assembly and basket dishwasher-safe for 300 cycles; no tools; puck off in 1 motion, basket + cartridge in 1 motion | 8 | S4 |
| R22 | Lift and lock | Bayonet locked by the lid's own weight (push-and-twist); 200 N axial and 3 N·m bending without damage; 10,000 oily lift cycles | 7.2 | S4 |
| R23 | Safety architecture | Every protective function works with the MCU erased (K11) | 5.3.2 | S2, S3, E1 |
| R24 | Materials | Food-contact zone only glass, 304, platinum silicone, food-grade PPS, PP-GF (cartridge); no BPA polymers; no PFAS in any specified part outside the cell | 4.1 | Declarations |
| R25 | Cost | Ex-works ≤ $47 at 1k, ≤ $32 at 10k, ≤ $28.5 at 10k after cost-down; tooling ≤ $85k | $46.4 / $31.7 / $28.2; about $84k | 4.3, RFQs |
| R26 | Price (recommendation) | MSRP $99; Kickstarter $89 (+$79 limited early-bird) | 4.3, D8 | Commercial |

---

## 2. Architecture

### 2.1 What was taken from where

| Element | Source | Change made here |
|---|---|---|
| Sealed clear dome, single centre hole, sealing stepped rim, make-up from above, coaxial annulus, radial air-wash | Lead concept, C1, C2 | Hole Ø92 in Ø280 glass (one-third rule); slot tapered 6.5 → 4.5 mm |
| PPS-GF40 hub + threaded PPS nut clamping the glass between two gaskets; annulus moulded into the hub | C2 | The nut carries 6 posts that set the slot height, and the check-skirt |
| Basket fitted from below, so it can be wider than the hole | C2 (judges) | The **cartridge** carries the bayonet; the basket clips onto the cartridge cap |
| Solid tray: radiation shield and drip catch | Lead, all | 45 mL gutter |
| Two layers of fine stainless mesh as a flame trap | C3, K06, K11 | 2 × 40-mesh (0.455 mm aperture) welded inside the band |
| Carbon out of the pleats; mechanical glass particulate media | C3, C4, K06 audit | Radial cylinder (judges' idea) re-sized honestly: 0.118 m², not 0.13 m², at 26 mm net height |
| Bypass seal on the consumable | C1 | Taken further: the whole boundary between dirty and clean air is inside the factory-potted cartridge |
| Ø80 scroll-less backward-curved wheel, sensorless sine/FOC drive, filtered air only, 360° exhaust | C1, C3, K04 | Vaneless gap 0.15 D, felt-lined radial collector, 8 leaning struts |
| One flat lid/puck interface; catalog blower day-one | C2 | Same interface accepts the 7530 mule deck |
| Constant-flow control as a free filter gauge | C3 | Filter due at media resistance ×2 |
| Silicone check-skirt on the make-up path | C4 | Moved to the slot exit on the dishwasher-washed nut |
| Pebble puck, one reveal, cap-as-button, floating halo | C4, lead designer | The cap is a **floating** button inside the grip head (never the grip itself) |
| Cell kept out of the hot path by placement | C5, lead note 6 | One protected 30Q-class 18650 lying across the knob head |
| Tilt/lift accelerometer boost | C4, C5 | Shipped as a secondary feature; kept only if test C4 shows a benefit |
| Hot-gas density correction; temperature-scheduled Auto; hot-lid run-on; A-series test table | C2 | Auto re-cast as a schedule (K03 §1.9) |
| Hard fan stop on flare; hardware-only safety chain; removable connectorised pack | Judges, K11 | 170 °C NC thermostat + firmware trips; side drawer |

### 2.2 Half-section

Right half, axis at left. The view is schematic, roughly 1.5 mm per character radially, and not to scale vertically. z = 0 is the glass top surface at the hole edge (r = 46).

```
 z mm   r=0                     r37        r46 r52   r61.5            (r ->)
+65.0  |___________________________.                                      HEAD Ø74 x 24.5, PBT V-0 warm graphite
       | floating cap Ø44 = button |\  <- HALO: 45° opal PC chamfer ring r33-37 on the top edge
       | PCB Ø68 (LEDs at its rim) | |     (+ faint spill under the head onto the neck = "float")
       | [=== 18650 30Q, axis L-R, drawer door at right end ===]  |
+40.5  |_________     _____________|/      12 mm finger gap, 12 mm undercut
       | NECK Ø50 |  (FPC: 3 phases, Hall, NTC, thermostat loop)
+28.5  |_________|____________________________________________  PUCK Ø123 (upper shell PBT-GF20)
+26    | motor boss / top plate   ~~~~~ felt ~~~~~~~~~~~~~~~ \\
+25    | [outer-rotor]=backplate========                       |  ==> EXHAUST REVEAL 5 mm, r61.5,
       | [motor in   ]  BC wheel Ø80, b2 8.5  >>> vaneless gap  |s     z +19..+24, 15° up, 360°
+16    | [hub cone   ]  11 blades           r40 ... r52  felt   |s     8 struts r55.5-57.5
+15.5  |  eye Ø52  ___/ bellmouth (R6 lip)  ~~~~~~~~~~~~~~~~~~ /
+11    | ::guard:: |____ deck PBT-GF30 r37-61.5 _____________/   <== MAKE-UP IN: shadow gap
+9.5   | perf 304  |lip|   make-up channel 5.8 mm  <========  <==      at the puck foot (r61.5)
+6.5   |-honeycomb-|   |
+3.7   | Ø66 x 22  |WELL|=r36.5=|annulus 5.5|==HUB flange PPS r44.75-56 (bayonet lugs)==
 0.0 __| 200 cpsi  |r35.2      |  13.2 cm2  |sleeve|G1| GLASS Ø280 x 3.0, R210, Ø92 hole _____
-3.3   | (chimney, |lip seal G4|     v      |r42-  |G2| clamp nut PPS + 6 posts  \__ check-skirt G6
-7.0   |  ears)    |           |     v______|44.75 |____________________________/  (LSR, r60-70)
       |           |L-slots    |  SLOT 6.5 mm at r42 --> 5.5 at posts r58 --> 4.5 exit r66 ==> wall jet
-13.5  |___________|===========|=== CARTRIDGE TOP CAP (= slot floor) PP-GF30 r31-66 ==========|
-15.5  | core Ø62  |\\\  RADIAL PLEAT PACK OD124 / ID62, 26 mm net, 77 vertical pleats   ///|m |b|
       |  (clean)  | \\\  F9/E10-low glass between PET scrims, 0.118 m2  (fumes flow in) ///|e |a| <== FUMES IN
       |           |  \\\                                                               ///|s |n| band 23 mm,
-41.5  |___________|___\\\_____________________________________________________________///|h |d| 40 % open
-42.5  | bottom cap (solid, drip lip at OD)                                                  |  | |
-45.0  |====================== SOLID TRAY 304 (domed, 45 mL gutter) ==============================|  basket Ø128.8
```

### 2.3 Air paths

**Make-up air (clean and cool).** Room air takes this route:
1. It enters the 360° shadow gap at the puck foot (r 61.5).
2. It runs inward under the deck through a 5.8 mm channel.
3. It turns down into the radiused annulus between the hub's outer sleeve and the well (r 36.5 to 42, 13.2 cm²).
4. It turns outward under the sleeve end (R4) into the tapered radial slot. The slot roof is the clamp nut and then the glass; the slot floor is the cartridge top cap.
5. It passes 6 posts and the silicone check-skirt.
6. It leaves at r 66 as a wall jet on the glass underside: 2.1 m/s at Normal, against 2.2 m/s in the CFD baseline at 5 L/s.

The jet runs down the dome wall, turns across the food and returns to the centre. The rim seals, so laminar seepage (0.05 to 0.25 L/s, lead note 3f) flows inward.

**Fume path (dirty and hot).** Dome gas takes this route:
1. It enters the basket band sideways at 1.3 m/s through the holes at Normal.
2. It crosses the 2-layer 40-mesh flame trap. Droplets impact here and drain to the tray.
3. It flows radially inward through the pleat pack: 4.4 cm/s at the media at Normal. The dirty face is the outer face, and grease drains down vertical pleats to the bottom cap and tray.
4. It rises up the clean core and through the honeycomb chimney.
5. It passes the inlet guard, enters the bellmouth eye (Ø52) and goes through the wheel.
6. It crosses the 12 mm vaneless gap and the felt-lined radial collector.
7. It leaves through the 5 mm, 360° reveal at 3.0 m/s, aimed 15° upward and 10 mm above the make-up gap.

The fan and wheel see only filtered air and are never washed.

**Fan off (chimney).** The check-skirt closes at zero make-up flow, at about 1 to 2 Pa. The stack flow (about 0.2 L/s) and displaced vapour then leave only through the basket, filters and reveal. Nothing unfiltered leaves the make-up gap, and steam is kept out of the deck channel.

**Fire mode.** The fan stops (5.3.4) and the skirt closes. The dome is then closed except for the flame-trapped, filtered path and rim seepage, so it starves a pan fire of air.

### 2.4 External form (lead designer's direction)

- **Bands in elevation: three.** They are the foot shadow plus the puck, the neck shadow, and the head. The single reveal line sits in the puck's upper third (z +19 to +24), and the struts are recessed 4.5 to 6 mm out of sight.
- **Puck.** A Ø123 × 28.5 mm pebble with a G2 R10 shoulder, a 1 mm crown and no visible fasteners. The base reads as floating on the shadow gap.
- **Knob.** A Ø74 × 24.5 mm grip head on a Ø50 neck. Hook grip: 12 mm radial undercut, 12 mm finger clearance (K14: at least 8 to 11 and 12 to 14 mm).
- **Halo.** A 45° chamfered opal ring on the head's top edge, visible at 30 to 63° viewing angles, the cook's typical view (K14 §4.1). It also spills faint light onto the neck, so the head appears to float on light, as the lead designer asked.
- **Top face.** A floating cap Ø44 is the button: press anywhere. A fixed land around it carries two dead-front icons, battery and filter.
- **CMF: K14 palette A.**
  - Warm graphite PBT, VDI 24 to 27 texture (not deep black).
  - Black PPS hidden in the shadows.
  - Opal white halo at 3,500 to 4,000 K.
  - Warm-grey platinum-silicone rim.
  - Bead-blasted 304 basket, detailed like a tea strainer: plain 3 mm bands framing a hex-pitch perforated band, rolled rim, inner welds.
  - Graphite ceramic frit on the outer glass: a 12 mm band round the hole that hides the hub and gaskets, an 8 mm band at the edge, and a lock-alignment dot.
  - The cartridge cap is the only coloured part (ember orange), so seeing the colour means seeing the filter.

---

## 3. Dimensions

### 3.1 Coordinates and glass geometry

z = 0 is the glass top surface at the hole edge (r 46); z is positive upward. The glass is a sphere of R 210 (factory stock high-dome curvature, accepted range R 200 to 230).

| r (mm) | 46 | 50 | 56 | 62 | 66 | 80 | 100 | 120 | 128 | 139 | 140 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Glass top z | 0.00 | −0.94 | −2.50 | −4.26 | −5.54 | −10.74 | −20.24 | −32.56 | −38.42 | −47.49 | −48.38 |
| Slope (°) | 12.7 | 13.8 | 15.5 | 17.2 | 18.3 | 22.4 | 28.4 | 34.8 | 37.6 | 41.4 | 41.8 |

Glass underside is about 3.1 to 4.0 mm below the top surface (3.0 mm normal thickness divided by the cosine of the slope).

**Glass data.**
- Net area 0.0638 m². Mass 479 g at 3.0 mm, 511 g at 3.2 mm.
- Hole Ø92 / Ø280 = 0.329, under the 1/3 limit of 93.3 mm.
- Hole-to-edge ligament 94 mm, more than 31 t.

### 3.2 Stack-up and dimension table

| # | Element | Radial extent (mm) | z range (mm) | Material | Notes |
|---|---|---|---|---|---|
| 1 | Head (grip) | r 0 to 37 | +40.5 to +65.0 | PBT V-0, non-PFAS | 24.5 tall; 1.2 to 1.5 mm walls |
| 2 | Halo chamfer ring | r 33 to 37 | +61.5 to +65.0 | Opal PC | 45° face about 3.5 mm; 0.6 mm shadow gaps |
| 3 | Floating cap / button | r 0 to 22 | +63.5 to +65.0 | PBT, painted-icon land around it | 0.3 mm travel, snap dome 250 to 350 gf |
| 4 | Cell pack | along x, 67 long, Ø19.3 | +42.3 to +61.6 | 18650 30Q-class | Side drawer, 1-screw door, right end |
| 5 | PCB | Ø68 | +61.7 to +63.0 | 4-layer 1.0 mm FR-4 | LEDs at the rim, switch at the centre |
| 6 | Neck | r 0 to 25 | +28.5 to +40.5 | PBT V-0 | Thermal break; FPC duct; foil both ends |
| 7 | Upper shell (top skin + motor boss + struts) | r 0 to 61.5 | +19.0 to +28.5 | PBT-GF20 V-0 | 1.5 mm skin; 8 struts r 55.5 to 57.5 |
| 8 | Exhaust reveal | face at r 61.5, struts recessed | +19.0 to +24.0 | (opening) | 5 mm, 360°, 15° up; 17.2 cm² net |
| 9 | Collector | r 40 to 58 | +11 to +26 | PET felt 3 mm on both faces from r 44 to 58 | Vaneless r 40 to 52 (12 mm = 0.15 D) |
| 10 | Wheel | r 0 to 40 | +14.5 to +25.0 | PA66-GF30 or PPS-GF30 (prototype: high-temp SLA / MJF PA12-GF) | D2 80, D1 54, b1 10, b2 8.5, 11 blades (7 proto), 40° exit angle |
| 11 | Motor (outer rotor) | r 0 to 14 (hub cone r 16) | +14.5 to +25.0 | NdFeB SH, class F | Nested in the wheel hub; stator on the shell boss |
| 12 | Bellmouth | throat r 26 | +11.0 to +15.5 | (in deck) | Lip R6; 0.6 mm running gap, 2.5 mm overlap with the shroud |
| 13 | Inlet guard | r 0 to 37 | +9.5 to +10.0 | 304 0.5 mm, Ø4 holes, 63 % open | ≥ 4.5 mm below the blade leading edges |
| 14 | Deck + skirt | r 37 to 61.5 | +9.5 to +11.0; skirt lip at +9.0 | PBT-GF30 V-0 (PPS-GF40 option) | 3 bayonet hooks to the hub lugs |
| 15 | Deck seal lip G3 | r 36.5 to 37.5 | +3.7 to +9.5 | Silicone | Sits on the well rim: make-up / clean (benign) |
| 16 | Make-up shadow gap | r 61.5 | skirt lip at +9.0 over the glass (glass top −4.1 at r 61.5) | (opening) | Effective height 6.5 mm, 25.1 cm² |
| 17 | Make-up channel | r 37.5 to 61.5 | +3.7 to +9.5 | (gap) | 5.8 mm; 15.3 cm² at r 42 (losses are set by the annulus, not the channel) |
| 18 | Hub flange + puck lugs | r 44.75 to 56 | +1.2 to +3.7 | PPS-GF40 (food-contact) | Lugs at r 52 to 56, 115/120/125° spacing |
| 19 | Top gasket G1 | r 44.75 to 56 | 0 to +1.2 (conical) | Platinum silicone 50A | Inner lip centres the glass |
| 20 | Glass | r 46 to 140 | 0 to −48.4 (top) | Tempered soda-lime 3.0 | Polished hole, arrised 0.5 to 1 mm |
| 21 | Hub outer sleeve | r 42.0 to 44.75 | +3.7 to −7.0 | PPS-GF40 | 4-start thread from −3.6 to −7.0; R4 inner bottom edge |
| 22 | Make-up annulus | r 36.5 to 42.0 | +3.7 to −7.0 | (duct) | 13.2 cm² net of 6 ribs (1.2 mm, rounded) |
| 23 | Well | r 35.2 to 36.5 (37.0 at the bottom 6 mm) | +3.7 to −12.0 | PPS-GF40 | Bore Ø70.4; 3 bayonet L-slots from −12 to −8 |
| 24 | Bottom gasket G2 | r 44.75 to 56 | under glass | Platinum silicone 50A | |
| 25 | Clamp nut + posts | r 44.75 to 62 | −3.3 to −8.3; posts to −13.5 | PPS-GF40 | 6 posts Ø3 at r 58 set the slot; tapered lip meets the glass at r 62 |
| 26 | Check-skirt G6 | r 60 to 70 | free edge rests on the cap rim | LSR 0.35 mm | Snap ring in a nut groove; opens at about 1.5 Pa |
| 27 | Air-wash slot | r 42 to 66 | roof −7.0 → glass; floor −13.5 to −13.9 | (gap) | Height 6.5 → 5.5 (posts) → 4.5 mm (exit) |
| 28 | Cartridge top cap | r 31 to 66 | −13.5 to −14.5 | PP-GF30, HDT ≥ 140 °C at 0.45 MPa, ember orange | Slot floor; separator lip r 62 to 66 overhangs the basket |
| 29 | Chimney + honeycomb | r 33.5 to 35.0 wall; honeycomb Ø66 | −15.5 to +6.5 | PP-GF30; activated-carbon honeycomb | Lip seal G4 at z ≈ +1.5; 3 bayonet ears at −11.5; magnet in the top rim |
| 30 | Pleat pack | r 31 to 62 | −15.5 to −41.5 (26 net) | F9/E10-low glass + 2 PET scrims (0.55 mm) | 77 pleats, depth 31, pitch 2.53 mm at ID / 5.06 mm at OD |
| 31 | Bottom cap | r 0 to 63 | −41.5 to −42.5 | PP-GF30 | Solid; 1 mm drip lip |
| 32 | Basket cup | wall r 64.0 to 64.35 | −15.3 (rolled rim) to −45.0 | 304, 0.35 mm, bead-blasted | Band −18 to −41 (Ø3.0 holes, 4.5 mm hex, 40 % open) |
| 33 | Flame-trap sleeve | r 63.3 to 63.9 | −18 to −41 | 2 × 40-mesh 304, 0.18 mm wire | Laser-welded inside the band |
| 34 | Tray | r 0 to 64 | −44.6 to −45.0 | 304 (part of the cup) | Domed; 3 standoff dimples 2.0 mm; 45 mL gutter |
| 35 | Silicone rim | r 126 to 156 | ≈ −41 to −56.5 | Platinum silicone, heat-stabilised, warm grey | Seats 26 / 28 / 30 cm pans at r about 128 / 139 / 149; 76 g |

**Fit checks.**

Puck and knob:
- The puck covers the hub and gaskets to r 61.5.
- The fingers under the head (r 25 to 37) land on the puck top, not on the glass.

Hole and well:
- The radial clearance from the hole to the hub sleeve is 1.25 mm; there is no glass-to-plastic radial contact.
- The chimney OD (70.0) clears the well bore (70.4); the lip seal interferes by 0.4 mm.

Cartridge and basket:
- The cartridge clears the mesh sleeve by 1.3 mm.
- The cartridge sits on the tray dimples, so the bottom cap is 2 mm above the tray.

Wheel and puck:
- The guard is 3 mm above the honeycomb and at least 4.5 mm below the blade leading edges. Per ISO 13857, holes of 4 mm or less need 2 mm (K11).
- The wheel tip (r 40) to the struts (r 55.5) is 0.19 D. Leaning the struts along the swirl keeps them out of the 0.2 D zone at the rim plane.
- There is no line of sight from outside to the wheel: a 2 mm drop lip on the upper shell at r 56 makes a dog-leg.

Headroom and pan fit:
- Resting rim-down on a counter, the basket bottom is 11.5 mm above the counter plane (−56.5).
- Over a 26 cm pan, the basket bottom sits 0.2 mm below the pan-rim plane. It is 44 mm above the floor of a 45 mm-deep pan.
- Over 28 cm and 30 cm pans the basket is 8 and 10 mm above the rim plane.
- Off-centre headroom is the full dome rise: at r 80 the glass underside is 31 mm above a 26 cm pan rim.

### 3.3 Flow areas and air velocities

Velocities are in m/s, except the media velocity, which is in cm/s. Hot-side velocities are at the local gas state (230 °C empty pan, 0.3 g/s water). Make-up velocities are at room air. The 4 and 6 L/s columns are the Normal and Boost duty points; 3, 5 and 7.5 L/s are the design-basis reference points.

| Section | Area (cm²) | 3.0 | 4.0 | 5.0 | 6.0 | 7.5 |
|---|---|---|---|---|---|---|
| Make-up shadow gap, r 61.5 | 25.1 | 1.15 | 1.55 | 1.95 | 2.35 | 2.95 |
| Under-deck channel at r 42 (5.8 mm) | 15.3 | 1.89 | 2.55 | 3.20 | 3.85 | 4.83 |
| Annulus, net | 13.2 | 2.20 | 2.96 | 3.72 | 4.48 | 5.62 |
| Slot inlet r 42 (6.5 mm) | 17.2 | 1.69 | 2.27 | 2.86 | 3.44 | 4.31 |
| Slot at posts r 58 (5.5 mm, net) | 19.1 | 1.53 | 2.05 | 2.58 | 3.10 | 3.88 |
| Slot exit r 66 (4.5 mm) = wall jet | 18.7 | 1.55 | 2.09 | 2.63 | 3.16 | 3.97 |
| Basket band, approach (gross) | 100.5 | 0.40 | 0.51 | 0.62 | 0.73 | 0.89 |
| Basket band, through holes (40 %) | 40.2 | 1.01 | 1.29 | 1.56 | 1.83 | 2.23 |
| Flame-trap mesh face | 99.4 | 0.41 | 0.52 | 0.63 | 0.74 | 0.90 |
| Cartridge outer face | 101.3 | 0.40 | 0.51 | 0.62 | 0.73 | 0.89 |
| **Media (0.118 m²), cm/s** | 1,181 | **3.43** | **4.38** | **5.31** | **6.24** | **7.61** |
| Clean core Ø62 | 30.2 | 1.34 | 1.71 | 2.08 | 2.44 | 2.98 |
| Honeycomb face Ø66 | 34.2 | 1.18 | 1.51 | 1.83 | 2.15 | 2.63 |
| Honeycomb channels (open area 69 %) | 23.7 | 1.71 | 2.18 | 2.64 | 3.10 | 3.79 |
| Inlet guard Ø74 (approach) | 43.0 | 0.94 | 1.20 | 1.46 | 1.71 | 2.09 |
| Fan eye Ø52 | 21.2 | 1.91 | 2.43 | 2.96 | 3.47 | 4.23 |
| Wheel exit, radial (π D2 b2) | 21.4 | 1.90 | 2.42 | 2.94 | 3.45 | 4.21 |
| Exhaust reveal (net of struts) | 17.2 | 2.35 | 3.00 | 3.64 | 4.27 | 5.21 |

K04's slot rule (3 m/s at Normal, ≤ 5 m/s at Boost) is met at the reveal.

---

## 4. Parts, mass, cost

### 4.1 Production part list

Costs are ex-works component prices in USD, nominal, before scrap, labour and contract-manufacturer overhead (those come in 4.3). Masses are design-to allocations (4.2).

| # | Part | Material / grade | Process | Finish | Mass (g) | $ @1k | $ @10k |
|---|---|---|---|---|---|---|---|
| 1 | Dome glass, Ø280, 3.0 mm (3.2 option), Ø92 hole | Soda-lime float, fully tempered (ASTM C1048 ≥ 69 MPa) | Cut, edge-grind, drill + polish hole, frit print, bend on stock form, temper | Graphite ceramic frit bands | 479 | 3.20 | 2.40 |
| 2 | Stepped rim | Platinum-cure silicone, heat-stabilised (≥ 250 °C intermittent), 55A | Compression mould, post-cure | Warm grey, matte | 76 | 1.90 | 1.40 |
| 3 | Hub | PPS-GF40, food-contact grade | Injection, slides for the external thread | Black, as moulded | 32 | 1.10 | 0.75 |
| 4 | Clamp nut + 6 posts | PPS-GF40 | Injection, unscrewing core | Black | 16 | 0.70 | 0.45 |
| 5 | Gaskets G1, G2; check-skirt G6 | Platinum silicone 50A; LSR | Compression / LSR | | 7 | 0.45 | 0.30 |
| 6 | Basket cup | 304, 0.35 mm | Deep draw, pierce band, trim, roll rim, electropolish + bead-blast | Bead-blasted | 57 | 2.40 | 1.70 |
| 7 | Flame-trap sleeve | 304 woven 40-mesh × 0.18 mm, 2 layers | Cut, roll, laser-weld inside the band | | 13 | 0.70 | 0.45 |
| 8 | **Cartridge** (fitted; consumable) | Glass F9/E10-low media + PET scrims; PP-GF30 caps + chimney; 200 cpsi carbon honeycomb; TPE/LSR seals; N42SH magnet; PA hot-melt (≥ 140 °C service) | Filter OEM: pleat, ring, pot, insert honeycomb, 2K seals | Ember-orange cap | 76 | 2.40 | 1.70 |
| 9 | Puck deck + skirt + bellmouth | PBT-GF30 V-0 non-PFAS (PPS-GF40 if A3/S2 require) | Injection | Hidden | 30 | 0.90 | 0.60 |
| 10 | Upper shell (skin, motor boss, struts, drop lip) | PBT-GF20 V-0 non-PFAS | Injection | Warm graphite VDI 24 to 27 | 25 | 0.90 | 0.60 |
| 11 | Head shells (2), neck, battery door | PBT V-0 non-PFAS | Injection (family tool) | Warm graphite | 25 | 1.20 | 0.80 |
| 12 | Halo light guide + floating cap | Opal PC (LED diffusion grade); PBT | Injection, polished tool | Icons laser-etched | 4 | 0.50 | 0.35 |
| 13 | Inlet guard + felt liner | 304 0.5 mm perforated; PET acoustic felt 3 mm | Pierce; die-cut | | 10 | 0.45 | 0.30 |
| 14 | Fan: Ø80 wheel + outer-rotor BLDC | Wheel PA66-GF30/PPS-GF30; SH magnets; 2 ball bearings, 150 °C non-PFAS grease | Fan OEM; balanced G2.5; 3 silicone grommets | | 28 | 4.50 | 3.20 |
| 15 | Cell pack | 18650 3.0 Ah, 75 °C discharge class (Samsung 30Q class); PCM (≥ 5 to 6 A OC, 2.8 V UV, 4.25 V OV); resettable 72 to 77 °C TCO; NTC; 5 A fuse; JST-PH | Pack house, UN 38.3 + IEC 62133-2 | Wrapped | 50 | 3.80 | 3.00 |
| 16 | PCBA | Ø68 4-layer, about 75 placements (5.3.1) | SMT, conformal coat, flash, test | | 9 | 6.80 | 5.00 |
| 17 | Harness / FPC, glass-bead exhaust NTC, 170 °C NC thermostat, Hall, grommets, screws, inserts | | Purchased | | 7 | 1.00 | 0.70 |
| 18 | Packaging: kraft box, pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable | | | | (not in lid) | 2.80 | 2.10 |
| | **Materials total** | | | | **944** | **35.70** | **25.80** |

### 4.2 Mass budget

| Group | Mass (g) | Notes |
|---|---|---|
| Glass 3.0 mm | 479 | +32 g at 3.2 mm |
| Rim (section ≤ 0.75 cm², slim stepped) | 76 | The CAD's draft rim was 284 g, then 111 g |
| Hub 32 + nut 16 + gaskets/skirt 7 | 55 | PPS-GF40 (1.65 g/cm³), thin-wall |
| **Dome assembly** | **610** | Dishwasher; with the basket, the dishwasher load is 680 g |
| Basket + sleeve | 70 | 0.35 mm 304 |
| Cartridge | 76 | Caps 28, pleat pack + potting 19, honeycomb 26 (0.35 g/cm³ grade), seals/magnet 3 |
| Puck (deck 30, wheel 10, motor 18, shell 25, felt 4, guard 6, misc 7) | 100 | |
| Knob (cell pack 50, PCB 9, shells 25, light guide + cap 4) | 88 | |
| **Power puck (twists off)** | **188** | |
| **Complete lid** | **944** | **976 g with 3.2 mm glass**; weight 9.3 N |

Glass and rim are 59 % of the lid.

Lighter options, all mapped in the open decisions:
- **PPSU dome** (2.5 mm, about 205 g): lid about 670 g.
- **Thicker glass** (3.2 mm, if a factory will not temper 3.0 mm at this size): 976 g, which still meets the must.

The judges re-computed the earlier concepts at 975 to 1,404 g. The provisional CAD reached 949 g only with a Ø270 glass carrying a Ø112 hole, which breaks the tempering rule, and 0.079 m² of media.

### 4.3 Cost roll-up, tooling, consumable, price

**Unit cost.** Formula from K12: (materials × (1 + scrap) + labour) × (1 + contract-manufacturer overhead) + inspection.
- Scrap 3.5 % / 2.5 %; labour $3.00 / $2.20; overhead 15 % / 10 %.

| | 1k units | 10k units |
|---|---|---|
| Materials | $35.70 | $25.80 |
| **Ex-works** | **$46.4** | **$31.7** |
| Landed, sea, HTS 8414.60, 10 % tariff | $56 | $36 |
| Landed, 35 % tariff | $69 | $45 |

**Cost-down path to $28.2 ex-works at 10k units** (no change to filtration, safety or materials):

| Step | Saving |
|---|---|
| Motor wound for one cell + 2 to 5.5 V sine driver, deleting the 5 V boost | −$0.90 |
| CH32V003-class MCU | −$0.85 |
| PCBA consolidation | −$0.60 |
| Glass second source | −$0.30 |
| Honeycomb second source | −$0.20 |

**Tooling, about $84k (±30 %).**

| Item | Cost |
|---|---|
| Hub + nut (family) | $11k |
| Gaskets/skirt (LSR) | $4k |
| Rim | $3.5k |
| Glass jig + frit screen (stock bending form) | $2k |
| Basket draw/pierce/trim | $9k |
| Sleeve fixture | $1k |
| Cartridge caps (family) | $7k |
| 2K seal over-mould | $3k |
| Honeycomb round die | $2k |
| Pleat/pot fixtures | $2k |
| Deck | $8k |
| Upper shell | $8k |
| Head/neck/door/light-guide family | $11k |
| Guard die | $1.5k |
| Wheel | $5k |
| Motor NRE | $3k |
| EOL test fixtures (flow, rpm, leak) | $3k |

**Consumable.**

| Cartridge cost element | $ @1k |
|---|---|
| Media | 0.30 |
| Honeycomb | 0.65 |
| Caps | 0.50 |
| Potting | 0.15 |
| Seals | 0.20 |
| Magnet | 0.05 |
| Assembly | 0.35 |
| Foil pouch | 0.08 |
| **Total** | **2.28** |

At 10k units it is $1.7. The BOM line in 4.1 ($2.40) is the filter OEM's selling price, including its margin. Retail $9.99 each or $24.99 for a 3-pack is $0.28 to 0.33 per cook at 25 to 30 cooks. That sits inside R01/R02's acceptable band of $25 to 50 a year.

**Price (recommendation, see D8).** MSRP **$99**; Kickstarter **$89**, plus a limited **$79** early-bird (about 300 units, treated as marketing).
- Remove the $49 tier.
- Keep $69 only as a small super-early-bird, if at all.

K12 and the cost judge both show that a $79 MSRP cannot carry landed cost, fees and fulfilment at 1 to 5k units. It becomes viable for this architecture only after the cost-down at 10 to 20k units with tariffs at or below 10 %. The lead's "≤ $25 to 28 landed" is therefore re-stated as a **10k-unit, post-cost-down target of ≤ $28.5 ex-works** (about $32 landed at 10 %).

### 4.4 Prototype parts (founder-buildable)

Prices are from P01 to P04 [WEB] where available.

**Gate 0 filter rig + Rev A mule (weeks 1 to 3): about $550 in parts + about $250 of reusable instruments.**

| Item | Source / part | Cost |
|---|---|---|
| Bench suction source | Delta BFB1012VH-AF00 (97×33, 486 Pa) [WEB, DigiKey], 12 V 2 A supply, PWM controller | ~$55 |
| Day-one in-puck fan | Same Sky CBM-7530BF-150-493-22 (or -20 / -140-454-20) [WEB] in a printed adapter deck on the same interface | $14 to 23 |
| Production-like wheel mule | Ø80 BC wheel, high-temp SLA or MJF PA12-GF (JLC3DP) on a Nidec 24H built-in-driver motor at 24 V (eBay $13 to 19) [WEB]; in-lid: 2205-class outrunner + sensorless FOC ESC (ST B-G431B-ESC1 class; check its input range) | ~$80 |
| Dome mule | 12 in stainless basting cover ($10 to 26) or 13 in aluminium wok cover [WEB]; **3-5/8 in (92 mm) bi-metal hole saw** (standard size); a Walfos universal silicone-rim lid for rim trials [WEB] | ~$60 |
| Hub, nut, deck, puck, knob | PA-CF / PPS-CF own print (anneal), or MJF PA12-GF [WEB] | ~$60 |
| Basket | SendCutSend 0.76 mm 304 tray disc + band (thinnest 304 they stock) [WEB]; 40-mesh 304 cloth (Alcobra / McMaster) [WEB]; RTV108 | ~$70 |
| Cartridges (×4) | F9/E10 glass sheet or MERV 15 media hand-pleated on a printed 77-tooth comb (ID Ø62), potted in printed end caps with Momentive RTV108 [WEB]; honeycomb samples 200 and 300 cpsi (Alibaba 100×100×50, ~$3 to 10) core-drilled to Ø66 | ~$70 |
| Electronics (P03 stack) | Protected Samsung 30Q (or 35E protected, $11.99), Keystone 1043, Adafruit bq24074 #4755 ($14.95), Pololu U3V70F12 ($22.95) for the 7530, U3V70F5 for 5 V, Seeed XIAO RP2040, glass-bead NTC ATH10K1R25 + 2 × 10 k NTC, Bourns SC72AAA TCO, 5 A fuse, Hall + N42SH magnets, NeoPixel 16-ring under a printed light guide, 16 mm button. **No TP4056/DW01 or MT3608 boards.** | ~$130 |
| Instruments | Sensirion SDP810-500 Pa or digital manometer; 2 × PMS5003 (or SPS30); 4-channel thermocouple logger; class-2 SPL meter; hot-wire anemometer; printed ISO orifice; incense / smoke pellets | ~$250 |

**Rev B looks-like works-like (weeks 4 to 8): about $1,300 to 1,600.**
- 12 in clear PC dome (LightBulbSurplus 12013-CL, $96.61 [WEB]) with a 92 mm hole: fan-on only, glass about 85 to 93 °C per [CFD].
- 5 to 10 tempered samples, Ø280 × 3.0/3.2 mm with a Ø92 hole, from two lid factories: about $10 to 30 each + $100 to 300 set-up + courier (K10, P04).
- Custom cartridge samples from a filter OEM (P02 shows OEM cylindrical media and carbon cartridges at MOQ about 100).
- Dyed MJF puck and knob; JLC-assembled custom PCB (×5); SendCutSend basket.

---

## 5. Fan, filter and electronics

### 5.1 Fan

**Production choice: custom scroll-less backward-curved motorised impeller (K04 rank 1), Ø80 mm, in filtered air only.**
- **Wheel geometry.** D2 80 mm, D1 54 mm, eye Ø52 with a stationary bellmouth (R6 lip, 2.5 mm overlap, 0.6 mm running gap). b1 10 → b2 8.5 mm. 40° backward exit angle, single circular-arc blades 1.0 mm thick, closed shroud.
- **Blade count.** 11 blades with ±4° modulated spacing in production; 7 on the printed prototype. With 8 struts the spinning modes are |m| = 3 (11 blades) or 1, cut off below 1.1 kHz (7 blades) (K04 §11.4).
- **Motor.** Outer-rotor 3-phase BLDC nested in the hub, wound for the 5 V rail, sensorless sinusoidal/FOC drive with PWM above 25 kHz. Ball bearings with high-temperature non-PFAS grease, SH magnets.
- **Rating.** 120 °C ambient continuous for the motor and wheel (gas), 150 °C survival.
- **Mounting.** 3 silicone grommets, 30A, mount natural frequency ≤ 20 Hz, soft in shear. Balance G2.5 (0.12 g·mm).
- **Fan RFQ acceptance at hot-gas density 1.0 kg/m³.**
  - ≥ 95 Pa at 5.2 L/s at ≤ 4,600 rpm, ≤ 2.4 W electrical.
  - ≥ 200 Pa at 7.4 L/s at ≤ 6,500 rpm.
  - ≥ 225 Pa at 8.1 L/s at ≤ 7,000 rpm (gas, loaded).
  - Bare noise ≤ 45 dBA at 1 m at the first point.

**Operating points.** The curve is K04's 82 mm design target scaled to 80 mm; it is a target, not data. Clean cartridge, 230 °C pan.

| Mode | Hot flow L/s | Δp (Pa) | rpm | Tip m/s | ψ = Δp/ρu² | Air W | Fan electrical W (24 % wire-to-air) | Cell A | Blade-pass Hz (11 / 7 blades) |
|---|---|---|---|---|---|---|---|---|---|
| Simmer 2.5 | 3.49 | 59 | 3,310 | 13.8 | 0.33 | 0.21 | 0.96 | 0.33 | 606 / 386 |
| Quiet 3.0 | 4.05 | 70 | 3,650 | 15.3 | 0.32 | 0.28 | 1.28 | 0.43 | 669 / 426 |
| **Normal 4.0** | **5.17** | **94** | **4,330** | **18.1** | 0.29 | 0.49 | **2.13** | 0.69 | 794 / 505 |
| Boost 6.0 | 7.37 | 150 | 5,670 | 23.8 | 0.26 | 1.11 | 4.70 | 1.49 | 1,040 / 662 |
| Normal, filter due (media ×1.6) | 5.17 | 128 | 4,800 | 20.1 | 0.32 | 0.66 | 2.85 | 0.92 | |
| Boost, filter due | 7.37 | 197 | 6,160 | 25.8 | 0.29 | 1.45 | 6.14 | 1.93 | |
| Boost, gas (45 °C make-up assumed), filter due | 8.08 | 222 | 6,820 | 28.6 | 0.30 | 1.79 | 7.58 | 2.9 at 3.0 V | |

**Prototype route.**
1. **Day one.** A Same Sky CBM-7530BF-150 7530 blower on a printed adapter deck. It reaches Quiet and Normal at about 80 to 90 % speed and about 50 dBA rated (P01: 7530s cannot beat about 47 dBA at this duty). It cannot reach Boost (about 4.9 L/s at most) and is rated only 70 °C, so it is used on electric/induction and for short gas runs only.
2. **Week 3.** A printed Ø80 wheel on a Nidec 24H at 24 V (bench) for the system-curve and acoustic comparison.
3. **Then.** The same wheel on a 2205 outrunner + FOC ESC inside the puck.

**Fallback.** If the custom-fan RFQ fails: a 97 × 33 catalog blower (Delta BFB1012L/M class, about 44 to 45 dBA rated at the duty [WEB]) in a Ø135 puck, at about +95 g, +12 mm diameter and long distributor lead times.

### 5.2 Filter cartridge

**Stage 1: grease and flame (washable, basket).**
- Side-entry band, 23 mm tall, 40 % open, 1.3 m/s through the holes at Normal.
- Behind it, 2 × 40-mesh 304 (0.455 mm aperture, below the about 0.9 mm MESG of hexane-type vapours, K06 §A4). This is a flame barrier for a clean, cool mesh and a brief flare only; it is never claimed as such in customer copy (K11).
- The solid domed tray is the radiation shield (K09: cuts the radiant load on the filter 4 to 13 times) and a 45 mL gutter.

**Stage 2: particulate (consumable).** Radial pleated cylinder, flow outside to inside, vertical pleats.

| Property | Value |
|---|---|
| Pleat pack | 77 pleats, depth 31, net height 26 mm, area 0.118 m² (95 % usable) |
| Media | Wet-laid glass microfibre, **F9/E10-low grade**: flat-sheet Δp 40 to 50 Pa at 5.3 cm/s, MPPS ≥ 70 % mechanical. Laminated between two PET spunbond scrims (fibre containment, K09; total 0.55 mm). Upstream scrim is sacrificial for grease. |
| Why mechanical | Oil and heat cannot discharge it; it is rated to 120 °C or more (binder-limited) |
| Bonding | PA hot-melt rated ≥ 140 °C service (no EVA) |
| Pressure at Normal | Media 43 Pa + pleat channels 13 Pa (channel factor 1.29; the narrow clean channels at the ID) |
| Efficiency | MPPS 72 % at 4.4 cm/s (model, glass quality factor 0.026 Pa⁻¹). Honest band with the K06-audit quality factor 0.015 to 0.03 Pa⁻¹: **50 to 75 % at MPPS, 65 to 85 % by smoke mass**, and it does not decay with oil |
| Room level | Room sees about (1 − capture × η), about 20 to 35 % of an open pan's smoke while the lid is down (before deposition credit). Lid-lifts are extra. |

**Stage 3: carbon (consumable, same part).** Extruded activated-carbon honeycomb, coconut-shell base, 200 cpsi, Ø66 × 22 mm.

| Property | Value |
|---|---|
| Mass | 26 g block (0.35 g/cm³ grade; carbon fraction to be certified) |
| Δp at Normal | 14.8 Pa (laminar channels) |
| Channel residence / empty-bed contact time | 10 / 14.6 ms (Quiet: 13 / 18.6 ms), against 3 to 6 ms in the category |
| Initial single-pass, well-adsorbed probe | NTU 0.66 → **48 % at Normal**, 58 % at Quiet, 36 % at Boost. Sh 3.5 laminar estimate: an upper-bound style figure that ignores competitive and humidity effects |
| Relative humidity at the carbon | 31 % at Normal (no water loading) |
| Option for weak species | A 6 mm acid-impregnated (amines) or KMnO₄-alumina (aldehydes) honeycomb slice; add a downstream scrim if KMnO₄ is used (dust). Decide on the F2 odour panel. |

**Life.**
- **Particulate.** K06 holding capacity 15 to 30 g/m² to Δp doubling (LOW) × 0.118 m² = 1.8 to 3.5 g. At about 120 mg per typical cook reaching the cartridge, that is **20 to 40 cooks** (area-scaled from K06's 15 to 30 at 0.08 m²).
- **Carbon.** Wheeler-Jonas at 5 to 10 % working capacity on about 21 g of carbon: **18 to 36 cooks**.
- **Rating.** "About 30 cooks, or when the halo says." The signal is resistance-based (5.3.4) with a weighted fan-hour backup.

**Cartridge construction (bypass-free by design).**
- The top cap (slot floor), the chimney and the potted pleat ends form the whole boundary between dirty and clean air. There is no field seal on that boundary.
- The two field seals are both benign if they leak:
  - **G4**, the chimney lip in the well bore, separates make-up from clean air.
  - **G5**, the bead between the cap and the cup rim, separates dome air from the basket interior. A leak there only bypasses the flame and grease stage.
- 3 bayonet ears on the chimney base engage L-slots in the well bore, with a 1.5 mm ramp pulling the cap up onto the nut posts.
- An N42SH magnet in the chimney rim drives the Hall interlock in the puck.

### 5.3 Power and electronics

#### 5.3.1 Production architecture

One Ø68 4-layer board in the head; an FPC through the neck to the puck (3 motor phases, Hall, exhaust NTC, thermostat loop).

| Block | Choice | Why |
|---|---|---|
| Cell | 1 × 18650, 3.0 Ah, 10.8 Wh, discharge rated to 75 °C (30Q class) | Steel can, CID, vent (lead note 6). The 35E is only 60 °C (P03). Stays in the coolest place, the head (K09: never above 46 °C on electric). |
| Pack protection | PCM with OC trip ≥ 5 to 6 A, UV 2.8 V, OV 4.25 V; **resettable 72 to 77 °C TCO** (Bourns SC72/SC77 class) taped to the cell; 5 A fuse inside the wrap; NTC; JST-PH | The DW01 + single-8205A combination trips at 3.0 to 3.6 A (P03); worst-case draw is 2.9 A. A one-shot fuse would die in one fan-off steam event (K11). |
| Charger | TI BQ24075 (power path, hardware TS window 0 to 45 °C, safety timer), 1.0 A; firmware stops at 4.10 V | $0.5; hardware temperature window (K08, K11) |
| USB-C | 5 V sink, 2 × 5.1 kΩ on CC, TVS ≥ 20 V standoff, sealed receptacle | No PD, no adapter in the box |
| Fan rail | TI TPS61022 synchronous boost to 5 V (6.5 A minimum valley limit, P03); EN gated by MCU **and** by charger PGOOD (no fan on USB) **and** by the Hall cartridge interlock | Regulated rail = constant fan performance across state of charge |
| Motor drive | Sensorless sinusoidal/FOC 3-phase driver for 5 V (TI DRV10964 / MCF8315 class), speed loop on the FG signal | Quiet commutation (K04 §11.8) |
| MCU | ATtiny3217 (pilot); CH32V003 class (cost-down) | Arduino-programmable for the founder; EEPROM for the counters |
| Sensors | Glass-bead exhaust NTC (−40 to 270 °C) in the clean plenum under the guard; cell NTC; board NTC; LIS2DH12 accelerometer; Hall on the deck | |
| Fire cut | **NC bimetal thermostat, 170 °C (provisional)**, on the guard ring, in series with the 5 V motor supply | K11 auditor: at least 25 K above the measured gas maximum; set after test A3 |
| UI | Floating cap → snap dome; 12 white + 6 amber side-view LEDs into the halo; optional mutable piezo | K14 states: colour plus pattern, ≤ 2 Hz |
| Not fitted | Radio, ionizer, UV, coin cell, PFAS coatings | K11 "keep it dumb" |

The PCB is conformally coated (acrylic or silicone, not fluorinated). Spacing is ≥ 1 mm between battery-positive and ground copper. Sleep current is ≤ 15 µA, and the unit has a ship mode.

#### 5.3.2 Protection chain (hardware first)

Each layer works with the MCU erased:
1. Cell CID and vent.
2. PCM.
3. Fuse.
4. Charger thermistor window and timer.
5. 72 to 77 °C TCO.
6. 170 °C motor-supply thermostat.
7. VBUS/PGOOD inhibit of the fan rail.
8. Hall cartridge interlock on the driver enable.
9. Fixed perforated guard: the finger test passes with the puck removed, with no switch needed (K11 §12.4).

The MCU adds the comfort and early-warning layer: guardian wake, run-on, derating, warnings.

#### 5.3.3 Prototype electronics

Use the P03 stack in 4.4. Bench first on a 12 V adapter, then on the cell.

- **No TP4056/DW01 modules.** They trip at 3.0 to 3.6 A, and loaded Boost draws up to 2.9 A at 3.0 V.
- **No MT3608.** It is limited to about 3.6 W at 12 V.
- About 25 solder joints, all through-hole or wire-to-pad.
- The cell sits in a Keystone 1043 holder. Check that a protected button-top cell fits; protected cells are 4 to 6 mm longer (P03).

#### 5.3.4 Control behaviour (firmware)

**Auto is a temperature schedule.** Exhaust temperature responds only about 3.5 K per L/s (CFD fit, K03 §1.9), so Auto never chases a set-point.

| Exhaust NTC | Flow |
|---|---|
| < 50 °C for 3 min | Simmer 2.5 |
| < 55 °C | Quiet 3.0 |
| 55 to 85 °C | Normal 4.0 |
| > 85 °C for 60 s, or a rise > 1.5 K/s | Boost 6.0 for ≥ 60 s |
| > 100 °C | Boost + amber "hot" pulse ("lower the flame") |

- 3 K hysteresis, ≥ 30 s dwell, ramps ≤ 300 rpm/s.
- The first 60 s after start always run at Normal.

**Constant flow.** The speed set-point for each mode comes from the end-of-line clean curve (rpm and power at the reference orifice). The controller infers resistance from rpm and electrical power at constant flow (C3). **Filter due** is declared when the inferred media resistance reaches ×2 clean.
- Normal flow is then allowed to sag to 3.6 L/s with speed capped at 4,800 rpm, which keeps the noise at or below 48 dBA.
- A weighted fan-hour counter is the backup. Weights are 0.6 / 1.0 / 1.5 per hour for Quiet / Normal / Boost; the placeholder limit is about 30 cook-equivalents.

**Boost triggers.**
- Button.
- Tilt above 15° or lift detected: 20 s (tilt-boost, kept only if test C4 shows a benefit).
- Steam-burst rate trigger.
- Boost times out after 5 min.

**Run-on.** After OFF, or when the lid is lifted off the pan, the fan runs Quiet until the exhaust is below 45 °C, for 10 min at most (15 min above 60 °C). The run is kept short because a long run-on desorbs odour from used carbon (K06).

**Guardian.** In sleep the MCU samples the exhaust NTC every 8 s. If it reads above 50 °C, or is rising fast, and a cartridge is present, the fan runs Quiet. It may draw on the **protected 15 % reserve** (1.6 Wh, about 60 min of Quiet).

**Fire stop.** The fan stops and latches if:
- the exhaust is above 140 °C, or
- it rises faster than 5 K/s while above 100 °C.

The halo then flashes red-orange and the piezo sounds. Restart requires the exhaust below 60 °C and a button press. The hardware thermostat (170 °C) is the backstop. Both thresholds are provisional until the gas-hob test A3.

**Cell rules.**

| Cell temperature | Action |
|---|---|
| Outside 5 to 43 °C | No charging (hardware window 0 to 45 °C) |
| 55 °C | Warning |
| > 60 °C (30Q) | Fan held at ≥ Quiet; the fan is the cell's cooling, so it is not stopped (K11 auditor) |
| 70 °C | Stop |
| 72 to 77 °C | Hardware TCO opens |

**Derating on loaded cell voltage.**

| Loaded cell voltage | Maximum fan power |
|---|---|
| > 3.5 V | 8 W |
| 3.3 to 3.5 V | 5 W |
| 3.1 to 3.3 V | 3.5 W |
| < 3.1 V | Protective minimum only |

**Halo states (K14 §4.3).**

| State | Light |
|---|---|
| Auto | White arc that tracks speed, slow breathe |
| Boost | Full ring, counts down the time-out |
| Run-on | Retracting arc |
| Guardian | Slow full-ring pulse |
| Charging | Amber arc filling |
| Filter due | Filter icon + 3 amber pulses on wake |
| No cartridge | Filter icon blinks; fan locked out |
| Fault / fire | Red-orange, 2 Hz |

Presses are ignored while the accelerometer reports the lid inverted.

---

## 6. Budgets

### 6.1 Pressure and flow

Clean cartridge, cooking state: 230 °C empty pan, 0.3 g/s water, hot-gas density and viscosity applied element by element.

| Element (Pa) | 2.5 | 3.0 | **4.0** | 5.0 | 6.0 | 7.5 |
|---|---|---|---|---|---|---|
| Make-up path (= dome under-pressure; K-sum ×1.25 calibrated to CFD T_Q5) | 6.9 | 8.8 | **14.0** | 20.7 | 29.0 | 44.4 |
| Basket band + turn | 0.5 | 0.7 | 1.1 | 1.7 | 2.4 | 3.6 |
| Flame-trap mesh, 2 × 40-mesh | 0.6 | 0.8 | 1.1 | 1.4 | 1.8 | 2.4 |
| Particulate media | 29.3 | 33.9 | **42.8** | 51.6 | 60.2 | 72.8 |
| Pleat channels | 8.6 | 10.0 | 12.6 | 15.2 | 17.7 | 21.5 |
| Core turn + diffuser | 0.4 | 0.5 | 0.9 | 1.3 | 1.8 | 2.7 |
| Carbon honeycomb | 9.6 | 11.3 | **14.8** | 18.6 | 22.5 | 28.6 |
| Inlet guard (63 % open) | 0.5 | 0.7 | 1.2 | 1.9 | 2.6 | 3.9 |
| Bellmouth eye | 0.2 | 0.3 | 0.4 | 0.6 | 0.9 | 1.4 |
| Collector + reveal exit (K 1.2) | 2.3 | 3.1 | 5.3 | 7.9 | 11.0 | 16.6 |
| **Total, clean** | **58.9** | **70.0** | **94.3** | **120.9** | **149.9** | **197.9** |
| Total, filter due (media ×1.6) | | 96 | 128 | | 197 | |
| Total, media ×2.0 | | 114 | 150 | | 228 | |
| Cold bench (25 °C, no heat) | | 49 | 70 | 93 | 119 | |

**Margin note.** Normal is 4 Pa above the lead's "about 80 to 90 Pa", which is about 0.4 dB. The extra pressure buys a −14 Pa dome and a 48 % carbon stage. If test A5 shows the noise over budget:
- the cheapest step is a 3.6 L/s Normal (84 Pa, −1.3 dB), or
- a 16 mm honeycomb (−4 Pa).

**Mode corners.**
- Boost on gas with a loaded filter needs 222 Pa and 7.6 W.
- The 7.5 L/s design-basis point needs 198 Pa clean. It is not a mode; C2 and the lead's note 4 retire it.

### 6.2 Noise

These are bare-fan estimates at 1 m, free field, with **no installation credit**:
- the K04 duty law LpA = 1 + 10 lg Q + 20 lg Δp, minus 3 dB for a backward-curved wheel;
- the fan law from the K04 target rating as a cross-check.

| Mode | Duty-law, BC | Fan-law | Requirement |
|---|---|---|---|
| Simmer | 38.8 | 39.1 | |
| Quiet | 41.0 | 41.2 | ≤ 41 |
| **Normal** | **44.6** | **44.9** | **≤ 45** |
| Boost | 50.2 | 50.8 | ≤ 52 |
| Normal, filter due (if flow is held) | 47.2 | 47.2 | ≤ 48 |
| Normal, 260 °C pan | 45.1 | 45.6 | (info) |

The uncertainty is ±3 dB. Possible upside, not counted:
- the inlet side is enclosed by the dome and filters;
- the discharge is felt-lined, 18 mm long, with no line of sight;
- isolation is by grommets.

K04 puts these at 3 to 6 dB. A hard-surfaced kitchen reads 2 to 4 dB higher at 1 m (K04 §10.4). Every published claim must state the condition.

**Tonal and structural measures.**
- Uneven 11-blade wheel; 8 leaning, unevenly spaced struts.
- Vaneless gap 0.15 D; sine/FOC drive above 25 kHz.
- Grommet-isolated motor; silicone puck/hub and rim interfaces to keep the glass from acting as a soundboard.
- Firmware set-points parked away from the dome resonances measured in the tap test (K04 §12).

### 6.3 Thermal and moisture

Heat pickup is taken from the CFD fit: 190 / 271 / 344 W at 3 / 5 / 7.5 L/s [CFD], giving 233 W at 4 L/s. Exhaust temperature = 25 °C + P / (ṁ·cp).

| | 2.5 | 3.0 | 4.0 | 6.0 |
|---|---|---|---|---|
| Exhaust = cartridge and fan inlet, 230 °C pan (°C) | 81 | 78 | 74 | 68 |
| Same, 260 °C pan, heat ×1.2 (°C) | | | 84 | |
| Exhaust dew point at 0.3 g/s (°C) | 56.5 | 53 | 48 | 42 |
| Relative humidity at the carbon (%) | 34 | 33 | 31 | 29 |

**Glass and fogging [CFD].** Glass inner average / maximum: 71 / 93 °C at 3 L/s and 63 / 85 °C at 5 L/s. Fog margin ≥ 12 K, so the glass stays clear and food sears rather than steams.

**Gas.** The make-up air at the puck foot sits in the burner plume: 45 to 145 °C depending on burner (K03, LOW). With an assumed 45 °C make-up air and heat ×1.3:
- the exhaust is 109 °C at Normal and 100 °C at Boost;
- Auto runs Boost and shows "hot" above 100 °C;
- the hot side is rated 120 °C continuous;
- the rating requires the flame within the pan base;
- **gas is the first thing to measure** (A3).

**Heat soak, fan off (K09 model, isolated mount).**
- Lid left on a 260 °C cast-iron pan with the burner off: deck about 61 °C, cartridge about 85 °C, cell about 37 °C.
- Burner on for 60 min, fan off: cartridge 120 to 130 °C (rating 150 °C survival), deck about 83 °C, cell 43 to 46 °C on electric and about 59 °C in gas-like surroundings.

The worst case is condensing steam with the fan off, which the check-skirt and test S2 address. The basket tray reaches 150 to 215 °C in abuse, which is fine for stainless steel.

### 6.4 Energy and runtime

| Item | Value |
|---|---|
| Cell | 10.8 Wh nominal; 85 % usable = 9.2 Wh; 15 % protected reserve = 1.6 Wh; **user-visible 7.6 Wh** |
| Typical cook (10 min Normal + 2 min Boost + 5 min run-on Quiet) | 0.73 Wh from the cell → **10.4 cooks per charge** (7.9 with an end-of-life cell at 80 %) |
| Hard cook (filter due, 4 min Boost) | 1.03 Wh → 7.3 cooks |
| Continuous | Normal 3.0 h; Quiet 4.9 h; Boost 1.4 h |
| Reserve | About 62 min of Quiet for guardian and run-on |
| Charge | About 3.3 h at 1.0 A to 4.10 V; linear-charger heat about 1.3 W in the head (K08: about 34 °C steady) |
| Cell current | 0.69 A at Normal; worst 2.9 A at 3.0 V (gas, Boost, loaded) |

---

## 7. Interfaces

### 7.1 Glass hole and hub/nut clamp

- **Glass hole.** Ø92 ± 0.5 mm, ground and polished, arrised 0.5 to 1 mm both sides, cut before tempering. Polariscope and fragmentation acceptance include a 50 × 50 mm square at the hole.
- **Axial clamp only.**
  - The hub flange (above) and the clamp nut (below) compress gaskets G1 and G2: 1.2 mm platinum silicone 50A, conical to the 13 to 15° glass slope, compressed about 25 %.
  - The nut runs a 4-start thread, 90° to a hard stop with a snap detent.
  - The radial clearance from the hole to the sleeve is 1.25 mm, centred by the gaskets' inner lips. There is no metal and no rigid plastic on the glass edge (K10 §B3).
- **Thermal break.** PPS-GF40 (about 0.3 W/m·K, about 50 times lower than stainless steel), so the puck sees a thermal-break mount. K09 §16 shows 14 K less on the fan deck in a soak with an isolated mount.
- **Permanent assembly.** The dome assembly is assembled in the factory and is dishwasher-washed as one unit.

### 7.2 Puck to hub: bayonet and seal

- **Locking.** Three hooks on the deck engage three lugs on the hub flange (r 52 to 56) with a push-and-twist action: push 2 mm, turn 30°.
  - When the lid hangs from the knob, its weight (9.3 N) pulls the lugs into notches, so the bayonet **cannot rotate under load** (K14, K11).
  - Detent clicks at both ends. Release torque 0.5 to 1.0 N·m.
  - Alignment: a frit dot on the glass at the hole matches a dot on the puck skirt.
- **Design load.** 200 N axial and 3 N·m bending (K14). Shear capacity of three PPS lugs is more than 2,000 N (K11). Lug spacing is uneven (115/120/125°) for a single orientation.
- **Seal.** Silicone lip G3 on the deck skirt (r 36.5 to 37.5) sits on the well rim (z +3.7). It separates make-up air from clean air; a leak only reduces dome flow.
- **The interface is flat and single.** The same hub accepts the 7530 mule deck, the production puck and a later "simmer cap" plug (an optional accessory that turns the dome into a plain lid, K09 §16.4 item 9).

### 7.3 Cartridge, basket, seals

- **Cartridge bayonet.** Three ears on the chimney base engage L-slots in the well bore (z −12 to −8, 20° leg, 1.5 mm ramp, detent). The ramp pulls the cap's top face onto the nut's six posts, so the slot height is set by the posts, not by the cartridge.
- **Basket.** The cup's rolled rim snaps over the cap's rim bead G5 (r 63 to 65). Three drive keys in the rim engage ribs on the cap, so twisting the basket turns the cartridge.
- **Order of assembly.** The cartridge drops into the basket (any orientation), then the pair goes up under the dome: the chimney enters the well, then a quarter-turn.
- **Hall interlock.** The magnet in the chimney rim is 2 to 4 mm from the Hall on the deck. No cartridge means no fan, enforced in hardware.

### 7.4 Gasket and seal schedule

| ID | Location | Separates | If it leaks | Material | Renewed |
|---|---|---|---|---|---|
| G1 / G2 | Glass ↔ hub / nut | Room ↔ dome | Small inward leak (benign) | Platinum silicone 50A | Never (spare part) |
| G3 | Deck lip ↔ well rim | Make-up ↔ clean | Lower dome flow | Silicone | With the puck |
| G4 | Chimney lip ↔ well bore | Make-up ↔ clean | Lower dome flow | TPE / LSR (2K on cartridge) | Every cartridge |
| G5 | Cap bead ↔ basket rim | Dome ↔ basket interior | Bypasses the flame and grease stage | TPE / LSR (2K on cartridge) | Every cartridge |
| G6 | Check-skirt (nut lip) ↔ cap rim | Make-up slot one-way valve | Fan-off steam via the make-up path | LSR 0.35 mm | Dishwasher; spare ring |
| G7 | Motor grommets (3) | Vibration | Noise | Silicone 30A | |
| G8 | Neck, head, battery door, USB-C | Electronics bay | IPX4 loss | Silicone / O-rings | |
| G9 | Pleat potting in both caps | **Dirty ↔ clean** | Bypass | PA hot-melt ≥ 140 °C | Factory, every cartridge |

### 7.5 Drip and condensate path

- **Glass.** Condensate and grease run outward along the glass (the hole edge is the high point) to the rim and back into the pan. The glass is above the dew point in steady state (fog margin ≥ 12 K), so this happens mainly in the first minute of a cold start.
- **Annulus.** Drips in the annulus (on gas, in a humid start) fall onto the cap top, the dry make-up side, and run off its overhang lip outside the basket.
- **Basket.** Grease from the mesh and the pleat flanks drains down the vertical pleats and the band to the bottom cap's drip lip and into the 45 mL tray gutter.
- **Fan-off condensate.** Condensate in the honeycomb and chimney with the fan off runs down the core onto the bottom cap and into the tray.
- **Never into the pan.** Nothing drains from the puck: it sees only filtered air.

### 7.6 Battery and PCB packaging

- **Head contents.** The 18650 pack lies across the head (x-axis, left to right as seen by the cook) on a 0.5 mm insulating pad. The Ø68 PCB sits above it; the FPC runs from the neck past the cell in a side channel.
- **Battery access (EU 2023/1542 Art. 11, 18 February 2027).** The pack slides out of a side drawer behind a one-screw gasketed door at the head's right end, using a common tool. It is connectorised (JST-PH, keyed).
- **USB-C.** At the rear of the head's side wall under the halo: sealed receptacle, 30° downward, invisible from the cook's position.
- **Thermal measures.**
  - Low-emissivity foil under the head and on the puck top inside the neck.
  - Neck conductance about 0.025 W/K (K09).
  - 26 AWG wires to the puck.
  - The cell never touches the neck.
- **Marking.** The rating label is inside the battery door; the pack carries its own label (K11 §12.6).

### 7.7 Halo light ring

- **Light guide.** Opal PC ring, 45° chamfer face at the head's top edge (r 33 to 37), 0.6 mm black shadow gaps on both sides.
- **LEDs.** 12 white (3,500 to 4,000 K) + 6 amber side-view LEDs on the PCB rim (Ø64) at 14 mm pitch, about 2 × the light-guide depth (K14 audit). Uniformity ≥ 70 % from a 50° view.
- **Float effect.** A secondary exit on the ring's underside casts 15 to 20 % of the light onto the neck.
- **Power.** ≤ 30 mW typical. Two brightness levels; optional ambient-light sensor.
- **Prototype.** A NeoPixel 16-ring (44.5 mm) or a 4020 side-emitting SK6812 strip under a printed light guide [WEB].

---

## 8. Cleaning and user flow

**Cooking.**
1. Put the lid on the pan. Auto starts by itself: the accelerometer detects "placed" and the exhaust temperature is rising. Pressing the cap also starts it.
2. To stir or flip, lift by the knob and tilt the far edge up, away from you. Boost runs for 20 s.
3. When done, lift the lid off and set it rim-down on the counter (the basket is 11.5 mm clear). The run-on finishes by itself; the halo arc retracts.

**After cooking (once the halo is dark).**
4. Push the knob down slightly, turn the puck 30° and lift it off. The puck stands on its three hooks. Wipe only; charge it here if needed.
5. Turn the dome over like a bowl. Push the basket and turn it 20° to lift out the basket together with the cartridge.
6. Lift the cartridge out of the basket by its chimney (it is clean and dry outside) and stand it on its cap.
7. Put the dome assembly (280 mm, bottom rack) and the basket (top rack) in the dishwasher.
8. Reassemble: cartridge into the basket, basket up into the dome with a quarter-turn click, then the puck dot-to-dot with push-and-twist. A white sweep on the halo means "cartridge detected".

**Filter change.** Same as steps 4 to 6 and 8 with a new cartridge. When the halo shows the amber filter icon, hold the cap for 5 s to reset. Cartridges come sealed in foil pouches (carbon adsorbs odours from cardboard).

**Charging.** Any 5 V USB-C source, about 3.3 h. The fan is disabled while a cable is connected. Charging waits if the cell is warm (amber slow pulse).

**Do not.**
- Deep-fry, flambé, or use the lid in an oven, broiler or microwave.
- Let a gas flame extend beyond the pan base.
- Immerse the puck.
- Deglaze with the lid down: steam bursts of 5 to 10 g/s exceed any feasible fan flow (K03), so expect a puff at the rim.
- In a pan fire: turn off the heat and leave the lid on. The fan stops by itself.

---

## 9. Validation: CFD, tests, prototype plan

### 9.1 What the existing CFD supports, and what it does not

The four axisymmetric runs (26 to 43 k cells) show:
- 100 % capture at 3 / 5 / 7.5 L/s;
- dome −4.5 / −11.0 / −22.9 Pa;
- glass inner maximum 93 / 85 / 79 °C;
- cartridge face 78 / 70 / 63 °C;
- fog margin ≥ 12 K.

Quality: the mesh-refined repeat agrees within 3 % on dome pressure and 0.3 K on cartridge temperature. The energy imbalance is 1 to 12 %.

They used a 0.75 mm rim lift, which put 27 to 32 % of the inflow through the rim. The lead's 0.05 to 0.25 L/s (2 to 6 %) is more realistic, so the air-wash share in V2 is higher. They did **not** model:
- the V2 geometry: Ø280/R210 glass, Ø92 hole, tapered slot, Ø129 basket with a side band, overhang lip;
- the 3-D exterior of the puck;
- tilt;
- gas;
- fan-off.

### 9.2 CFD to run

| ID | Case | Pass / fail |
|---|---|---|
| CFD-1 | V2 geometry, axisymmetric, 3 / 4 / 6 L/s, sealed rim (laminar seepage 0.1 to 0.2 mm), 230 and 260 °C pan | Dome ≤ −5 Pa at 3 L/s and within −8 to −18 Pa at 4 L/s; inflow at every rim gap; capture ≥ 99 %; cartridge face ≤ 80 °C at 4 L/s / 230 °C; fog margin ≥ 5 K |
| CFD-2 | Air-wash short-circuit: tagged make-up scalar reaching the band within one pass, with and without the r 62 to 66 overhang lip | ≤ 20 % short-circuit |
| CFD-3 | 3-D puck exterior with exhaust and intake, still air and a 0.3 m/s cross-draft | Re-ingestion ≤ 10 % (still air), ≤ 20 % (draft); air at the head underside ≤ 45 °C at Normal |
| CFD-4 | Lid tilted 20 / 30° on its far rim at 6 L/s, open-pan plume 8 to 12 L/s | Report capture fraction; keep tilt-boost only if ≥ 30 % above no boost |
| CFD-5 | Fan off, check-skirt closed, 100 °C vapour source | Flow leaves only via the reveal; plume temperature at the head |
| CFD-6 | Gas: annular burner plume 1.2 / 2.6 / 3.5 kW around a 28 cm pan | Make-up temperature at the puck foot; ≤ 60 °C at medium flame |

Transitional slot jet (Re 350 to 950): check with fog and a laser sheet, not with RANS alone (K03).

### 9.3 Prototype tests and gates

| ID | Test | Method | Pass / fail |
|---|---|---|---|
| **F0 (week 1, first milestone)** | Filter rig | Printed Ø100 duct, Delta 97×33 bench blower, orifice; media flat sheets at 5.3 cm/s, then cartridges at cold-equivalent flows; PMS5003/SPS30 up/down, incense and heated-oil smoke | Rig repeatability ± 5 % in Δp and ± 5 points in efficiency |
| F1 | Particulate grade | F9/E10-low glass vs E10 glass vs charged H12-H13 composite: fresh, after IPA discharge (ISO 16890-4 style) and after 24 h at 85 °C | Selected media: pack Δp (media + channels) ≤ 40 Pa at 4.0 L/s cold (design 38 Pa; about 55 Pa hot at Normal); **PM2.5 by mass ≥ 65 %, PM1 ≥ 55 % discharged** |
| F2 | Carbon | Honeycomb 200/300 cpsi and 16/22 mm vs a granular ring mock-up; toluene or ethanol probe with a PID or SGP41 pair; bacon and fish odour panel (n ≥ 6, blind) | ≥ 45 % initial single-pass at Normal; panel: lid-on at least 2 points better than an open pan on a 6-point scale at 1.5 m |
| F3 | Loading | 25 standard cooks (K03 bacon + steak protocol); weigh the cartridge to 0.01 g; Δp and rpm/power at fixed flow after each | Media Δp ≤ ×2 after 20 cooks; rpm/power estimator flags ×2 within ±15 % |
| A1 | System curve | Full stack on the mule, cold and hot; dome pressure taps | Normal ≤ 95 Pa hot (≤ 75 Pa cold at 4 L/s); every element within ±25 % of 6.1 |
| A2 | Containment | Smoke pencil and fog at the rim, spouts and slot; 26/28/30 cm pans; spouted skillet | Inflow everywhere at Quiet; no visible escape at Quiet to Boost (lid seated) |
| A3 | Heat | Induction, radiant electric, gas 1.2 / 2.6 / 3.5 kW; 230/260 °C cast iron, steak and bacon; thermocouples on exhaust, glass, tray, cartridge face, deck, rim, head, cell | Exhaust ≤ 75 °C at Normal (electric, 230 °C); ≤ 85 °C continuous with Auto on electric/induction; gas maximum recorded to set the fire thresholds; rim ≤ 230 °C |
| A4 | Fog and rain-back | Cold lid on a steaming pan; 8 min sear; weigh the tray | Glass clear within 2 min at Normal; no drip-back onto food |
| A5 | Noise | 1 m, background ≤ 30 dBA, over a table and free-field equivalent; third-octaves; 7530 vs printed wheel; hard-mounted vs grommets; dome tap test | Quiet ≤ 41, Normal ≤ 45, Boost ≤ 52 dBA; no tone more than 6 dB above adjacent bands |
| S1 | Cell in use | Dummy aluminium 18650 with thermocouple, then a live cell; 3 normal cooks back to back | Cell ≤ 45 °C; head ≤ 50 °C |
| S2 | Fan-off abuse | 60 min boil and 30 min dry 250 °C pan, fan off and flat battery, induction and gas | Dummy cell ≤ 60 °C (goal) / ≤ 75 °C (must); TCO opens ≤ 77 °C; cartridge ≤ 150 °C with no deformation; no exit through the make-up gap |
| S3 | Fire | Small oil flare in a fire-rated area, extinguisher at hand | Fan stops ≤ 3 s after flame reaches the basket; no flame past the mesh; flame out ≤ 60 s with the lid on |
| S4 | Mechanical / life | 10,000 oily lift cycles; 200 N / 3 N·m bayonet; 3 × 0.9 m puck drops; glass thermal shock from 180 °C into a cold rinse × 5, fragmentation; 300 dishwasher cycles (dome, basket, rim, skirt) | No release, crack or cell exposure; skirt still opens at ≤ 2 Pa |
| E1 | Electrical | Boost at a 3.0 V cell (no PCM trip); C-to-C charging; VBUS and Hall interlocks with the MCU erased | All pass |
| E2 | Runtime | Scripted typical cook to cut-off | ≥ 8 cooks new |
| U1 | Users | 8 to 10 users (≥ 3 small hands), oily fingers and an oven mitt: lift, tilt to 90°, set down, filter change, knuckle temperature | ≥ 8/10 succeed unaided; knuckle air ≤ 45 °C |
| G1 | Glass RFQ | Two lid factories: Ø280 × 3.0/3.2 mm, Ø92 hole, stock R 200 to 230 | Written confirmation of the hole; ΔT ≥ 180 K thermal shock; sample price ≤ $30, production ≤ $3.5 at 1k |

### 9.4 Schedule

- **Week 0.** RFQs: glass × 2, filter OEM (radial pack + honeycomb), fan OEM (5.1 spec), stamping house. Order the Rev A parts.
- **Weeks 1 to 2.** F0 rig, F1 flat sheets, A1 cold system curve with the bench blower, the passive-plus-blower gas survey (K03).
- **Week 3.** Rev A on electric/induction: A2, A3, A4; A5 with the 7530 and the printed wheel.
- **Week 4. Decision gate.** Media (D3), carbon (D4), Normal set-point (D5), fan route (D6).
- **Weeks 4 to 8.** Rev B on glass samples or a PC dome; S1 to S3, F2, F3, E1, E2, U1.
- **Week 8.** Freeze for tooling quotes.

---

## 10. Rejected alternatives

| Alternative | Why rejected |
|---|---|
| C1/C2/C3 holes of 110 to 112 mm; the CAD's 112 mm in 270 mm glass | Break the one-third tempering rule (lead note 3a); C1's would need ≥ 336 mm glass |
| C1 spin-curled stainless collar on tempered glass | Unproven process at the weakest zone of the glass |
| C1 separator shelf through a 100 mm bore | Geometrically impossible (judges); replaced by the cartridge-cap overhang below the glass |
| Catalog 7530 blower in production (C2) | Duty law gives 47 to 51 dBA at Normal; 70 °C rating; no Boost (P01, judges). Day-one mule only. |
| 97 × 33 blower in production | Needs a Ø135 puck and +95 g; long lead times. Fallback only (D6). |
| Combi media, carbon in the pleats (C1, C2, C5) | Thick laminate chokes the pleat channels and halves the media area (model §3; judges) |
| Judges' granular carbon ring around the wheel (10 mm 6×12 at r 47 to 57) | About 75 cm² of face at 0.63 m/s; Ergun with sphericity 0.7 gives **about 63 Pa at Normal**, two-thirds of the budget. A useful ring needs ≥ 100 cm² of face and about +10 mm of puck height (D4). |
| Packed granular bed across the face | About 600 Pa (K06) |
| Top-loaded deep disc through the hole (C3; design judge's 78 mm × 40 mm pack) | Area capped by the hole (about 0.10 m² at a Ø92 hole), adds about 12 mm of puck height for the inlet plenum, and leaves no low-Δp place for carbon |
| HEPA/H13 glass | About 290 Pa at 5.3 cm/s (P02) |
| Charged PP electret as the primary particulate stage | Low Δp (P02: 16 to 33 Pa) but oil and > 70 °C discharge it to about 25 to 45 % MPPS. Kept as an F1 candidate only. |
| ePTFE membrane | About 100 Pa at 5.3 cm/s and blinds with grease (P02) |
| Two consumables (C3) | User cost and complexity; single cartridge chosen |
| C3 148 × 70 mm module; pouch cell over the fan | Bigger than V1; pouch cell in the fan-off plume |
| C4 PSU dome; power-ring cells; 178 mm lens; cap as grip | BPA-based polymer on the food side; hottest cell location; hides food; no hook grip |
| C5 side "Sidecar" handle | 1.2 kg on a 436 mm lever (1.9 N·m); handle root in flue gas; tilt-capture gain unproven |
| Rear-only louvre exhaust (C2) | Directional, user must orient it; breaks the wheel's axisymmetric back-pressure (K04 §11.3) |
| Thermostat-loop Auto | Exhaust temperature barely responds to flow (about 3.5 K per L/s), so the loop would sit in Boost every sear |
| Fixed 7.5 L/s Boost | 198 Pa clean; noise and power cost with no proven use (C2 §15) |
| TP4056/DW01 modules, MT3608, XL6009 in the build | Nuisance trips at 3.0 to 3.6 A; MT3608 is about 3.6 W at 12 V (P03) |
| One-shot 77 °C thermal fuse (C2) | Destroyed by one fan-off steam event; above the 35E rating (K11) |
| Firmware-only safety, or dock-switch finger protection | K11: safety must hold with the MCU erased; fixed guard used instead |
| Ø300 glass with Ø100 hole | +80 g and not needed once the cartridge loads from below; kept as the G1 fallback (D2) |

---

## 11. Open decisions for the lead engineer

| # | Decision | Options | Recommendation |
|---|---|---|---|
| **D1** | Dome material | (a) Tempered soda-lime glass, 3.0 mm, stock curvature: about $3, no tool, scratch-proof, gas-safe, premium look; 479 g. (b) Moulded PPSU (not PSU), 2.5 mm: about 205 g, shatter-proof, integrated hub, no hole limit; amber tint, scratches, $50 to 80k tool, gas-rim exposure. | **Glass for launch.** PPSU as a later "Light" SKU at ≥ 5k units, after a 500 h, 150 °C oil/detergent environmental-stress-cracking soak. Decide 3.0 vs 3.2 mm from the G1 quotes; 3.2 mm still meets the ≤ 1,000 g must. |
| **D2** | Glass size and hole | Ø280 / Ø92 (944 g, ratio 0.329) vs Ø300 / Ø100 (+80 g; honeycomb could grow to Ø72 and the annulus widen, about −5 Pa) | **Ø280 / Ø92**, with written factory confirmation; Ø300/Ø100 only if a factory refuses 92 in 280 |
| **D3** | Particulate grade | F9/E10-low glass (Normal 94 Pa, durable 65 to 85 % by mass) vs E10 glass (+26 Pa, 121 Pa at Normal, +2.2 dB, about 87 % MPPS) vs charged H12-H13 composite (−25 Pa, 99 % fresh, 25 to 45 % once oiled, 70 °C limit) | **F9/E10-low glass**, confirmed at gate F1 on discharged efficiency per pascal |
| **D4** | Carbon format | Honeycomb plug in the single cartridge (15 Pa, 48 % at Normal, 26 g) vs granular ring around the wheel (≥ 100 cm², about 20 Pa, about 60 to 70 %, needs a +10 mm puck and a second consumable) | **Honeycomb**; switch only if F2 misses ≥ 45 % or the odour panel |
| **D5** | Normal set-point | 4.0 L/s at ≤ 95 Pa (44.6 dBA estimate, 0.4 dB margin, dome −14 Pa) vs 3.6 L/s (84 Pa, 43.3 dBA, exhaust 75 °C, dome −11.7 Pa, carbon 52 %) | **4.0 L/s**; drop to 3.6 L/s if A5 measures above 45 dBA |
| **D6** | Production fan | Custom Ø80 BC wheel + 5 V outer-rotor motor from a fan OEM (about $4.5 at 1k, $5k tool + $3k NRE, 8 to 12 weeks) vs 97 × 33 catalog blower in a Ø135 puck | **Custom.** RFQ in week 0 with the 5.1 acceptance points and a 120 °C rating. |
| **D7** | Cell chemistry | 30Q-class Li-ion 18650 (10.8 Wh, 75 °C discharge) vs LiFePO4 18650 (about 5 Wh, about 5 cooks; lower severity, but also rated about 60 °C) | **30Q.** Revisit only if S2 shows the cell above 60 °C with less than 10 K margin to the TCO. |
| **D8** | Price and tiers | MSRP $79 (founder) vs $99 | **MSRP $99; Kickstarter $89 + limited $79**; drop $49; cartridges $9.99 / 3-pack $24.99. Re-evaluate $79 MSRP after the 10k cost-down and a tariff ruling on HTS 8414.60. |

---

## Appendix A. Numeric corrections carried into this specification

| Source | Error found (judges, audits, this work) | Treatment here |
|---|---|---|
| C1 | 112 mm hole in 276 mm glass (40.6 %); shelf cannot pass a 100 mm bore; media velocity quoted cold (8.3 instead of 9.5 cm/s); combi channels about 0.85 mm (+25 Pa); "70 to 85 % at 0.3 µm" is a charged figure; 0.060 m² gives 11 to 22 cooks; 10.6 W Boost trips TP4056; 6.7 (not 7 to 8) cooks with reserve; 43 dBA needs ≥ 3 dB unverified credit; pill handle cannot hold 18650 + PCB; rim 1.4 cm² is about 144 g, not 75 g; BOM omits contract-manufacturer overhead | Hole 92/280; cartridge from below; all flows carried as hot volume (5.17 L/s at Normal); pleat-channel loss modelled (factor 1.29); discharged efficiency only; 0.118 m²; worst cell current 2.9 A with ≥ 5 A protection; reserve counted (10.4 cooks); noise with no credit; Ø74 head; rim 76 g at 0.75 cm²; overhead in the cost roll-up |
| C2 | 7530 noise basis 2 to 6 dB low; blower $3.30 too low; 70 °C blower in 68 to 100 °C exhaust; 110 mm hole; floor ports 13.5 cm² gross (about 10 cm² net); 4 L/s exhaust 68 to 78 °C, not 65 to 70 °C; mass 1,106 g; basket $1.00 too low; TP4056 trips at Max; one-shot 77 °C cut-off | Custom fan; catalog blower as mule only; hot side rated 85/120 °C; hole 92/280; net areas net of ribs and posts; CFD-based temperatures (74 °C at 4 L/s); mass 944 g; basket $2.40; protected cell; resettable TCO |
| C3 | 30 % rim leak (real 1 to 5 %); 42 dBA needs −4.8 dB credit; pouch at 1C asked for 3.3 A; Auto to Boost at 72 °C conflicts with fire safety; exhaust about 2 mm above the intake; micro-perforated moulded grille not mouldable | Rim seepage 0.1 L/s; no credit; 18650 with 5 A PCM; separate fire-stop logic; reveal ≥ 10 mm above the intake; no grille (reveal + struts) |
| C4 | BOM sums to $36.9; Ergun with sphericity 0.7 gives about 80 Pa, not 49; 6 mm wheel-to-ring gap (0.075 D); PSU is BPA-based; cell estimates ignore radiation; hand-pleating E11 at 2.5 mm not realistic | Sphericity included in all Ergun checks; vaneless 0.15 D; PPSU only; cell kept out of the module; OEM cartridge samples for Rev B |
| C5 | Pleat channels about 0.6 mm (not 1.4); combi over-pleated (0.055 to 0.06 m², not 0.086); 43 dBA needs a −7 dB credit; charged efficiency quoted | Channel model; no combi media; no credit; discharged efficiency |
| Judges | Radial cylinder "OD 110 × ID 60 × 30 ≈ 0.13 m²": about 0.09 to 0.10 m² at 2.5 mm ID pitch | Re-sized: OD 124 / ID 62 / 26 net / 77 pleats = 0.118 m² |
| Judges | Carbon ring at r 47 to 57 "around the wheel" | About 63 Pa at Normal (Ergun); rejected (section 10, D4) |
| K06 | H13 electret "90 to 150 Pa": charged meltblown is 16 to 33 Pa (P02) | Charged media kept as an F1 candidate, rated on discharged efficiency |
| K08 | MT3608 "4 to 5 W at 12 V" is really about 3.6 W; TPS61022 limit is 6.5 A valley | Not used / sized from 6.5 A |
| P01 | BFB0712HH shut-off 248 Pa should be 243 Pa | 243 Pa used |
| P04 | SendCutSend's thinnest 304 is 0.76 mm | Prototype basket at 0.76 mm; production 0.35 mm stamped |
| CFD | Rim lift 0.75 mm gives 27 to 32 % rim inflow (realistic is 2 to 6 %) | Rim seepage 0.1 L/s; CFD-1 re-run with a sealed rim |
| Lead basis | "≤ $25 to 28 landed" at $79 to 89 | Not reachable at 1 to 5k units; re-stated as a 10k post-cost-down ex-works target ≤ $28.5 |

## Appendix B. Inputs used, model notes, CAD update list

**Inputs read.**
- R01, R02 (executive summaries and pricing).
- K03, K04, K06, K08, K09, K10, K11, K12, K14 (bottom lines and the sections cited).
- P01 to P04 (full).
- `analysis/cfd/results.json` and `results.md`.
- `analysis/model/README.md` and code.
- `cad/README.md`, `out_v2/checks.txt`, `mass_table.json`, `params_used.json`, renders `v2b_hero/section/side_grip`.

**Not available when this was written.**
- `analysis/cfd/README.md`.
- Research reports K05, K07, K13, R04, R06 and R07.

**Sizing script.** `analysis/spec_v2/v2_spec_sizing.py` (geometry and budgets), `v2_spec_report.py` (tables), `v2_mass_cost.py` (mass and cost).
- It uses the model's Idelchik perforated-plate and screen losses, the pleat-channel lubrication solver with V-shaped radial channels (dirty channel open 3.96 mm at the OD, clean channel 1.43 mm at the ID), radial-slot friction, Sutherland viscosity and psychrometrics.
- Make-up path K-sum × 1.25, calibrated to CFD T_Q5. The script's K-sum gave 8.6 Pa where the CFD gave 11 Pa.
- Heat pickup is a quadratic fit to the CFD energy balance.
- Fan: K04's 82 mm design-target curve scaled to 80 mm by the fan laws, with 24 % wire-to-air efficiency (K04 range 18 to 28 %).
- Media: model value for F9-class glass, 46 Pa at 5.3 cm/s, quality factor 0.026 Pa⁻¹.
- Honeycomb: laminar square channels, Δp = 28.4 μLu/D_h² + one velocity head; NTU = 4·Sh·D·L/(D_h²·u), Sh = 3.5.

**CAD update list.** Parameters in `cad/panhalo_v2.py`; the current CAD is superseded.

| Parameter or part | New value |
|---|---|
| glass_edge_r | 140 |
| glass_hole_r | 46 |
| glass_t | 3.0 |
| glass sphere | R 210 (set glass_edge_drop so that R = 210) |
| Stainless collar, clamp ring, deflector | Replace with PPS hub (sleeve r 42 to 44.75, well r 35.2 to 36.5) and clamp nut with 6 posts at r 58 |
| airwash slot | Tapered 6.5 → 4.5 mm, exit r 66 |
| basket | Ø128.8 cup, band −18 to −41, tray −45 |
| cartridge | Radial cylinder OD 124 / ID 62, pleats −15.5 to −41.5, cap r 31 to 66 at −13.5; chimney + honeycomb Ø66 from −15.5 to +6.5 |
| puck_r | 61.5 |
| deck | Underside +9.5 |
| Exhaust z0 / z1 | 19.0 / 24.0 |
| top | +28.5 |
| Neck | Ø50, +28.5 to +40.5 |
| grip_d | 74; grip_h 24.5 |
| Halo | Chamfer ring r 33 to 37 on the top edge |
| Rim | r 126 to 156, section ≤ 0.75 cm² |
