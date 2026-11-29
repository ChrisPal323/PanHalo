# C1 - "PanHalo Air-Wash Puck": the lead concept, made buildable

Concept shoot-out entry, lens **C1_airwash_puck** (refine and stress-test the lead engineer's coaxial air-wash puck). Date: 23 November 2026.
Catalog facts are recalled from memory and tagged *(approx.)*. Numbers marked "est." are my own arithmetic. Nothing here has been measured. This entry was written in a deliberately lean pass (the requester asked to conserve compute), so it reuses the design-basis physics and the 1-D model conventions rather than re-deriving them.

---

## 1. Verdict

The topology holds: a sealed glass dome, one centre hole, make-up air taken from **above** and sent down a coaxial annulus to leave as a radial wall jet under the glass, fumes pulled up the centre through a real pleated particulate + carbon cartridge, and a fan that only ever sees **filtered** air. Making it buildable took eight changes:

1. **One bayonet carries everything.** The basket drops into the collar and rests on it. The cartridge drops into the basket. The puck twists onto the collar and clamps the whole stack. The second bayonet is gone.
2. **The critical seal is on the consumable.** The only seal that stops dirty air bypassing the filter is a moulded gasket on the cartridge's bottom edge, so it is renewed with every cartridge.
3. **No clamp ring and no screws in production.** The deep-drawn stainless collar goes through a silicone H-grommet and its lower end is spin-curled outward. The curl clamps the glass and also forms the convex Coanda lip for the air-wash.
4. **A separator shelf on the basket.** It splits the outgoing air-wash jet (above the shelf) from the incoming fume intake (below it). This was the concept's main flaw: without the shelf, a large part of the make-up air would short-circuit straight back into the intake.
5. **The cartridge's outer frame forms the inner wall of the annulus** above the collar, so the basket is short and light.
6. **The pleated cartridge is sized from real pleat geometry:** about 0.060 m² of combi media and about 21 g of carbon, at roughly 60 Pa at 5 L/s.
7. **Scroll-less 82 mm backward-curved wheel on a sensorless FOC BLDC motor**, exhausting through a lined 360° slot. The prototype uses a 3D-printed wheel on a hobby outrunner. A 75 x 75 x 30 mm scroll blower is the fallback.
8. **"Auto" firmware runs the fan from exhaust temperature**, plus a forced after-run. That is what keeps the cell in the knob below 55 °C, including during heat soak.

Result: it meets the full 3 / 5 / 7.5 L/s design basis. It stands **65 mm above the glass and 42 mm below**, weighs **about 0.91 kg** (half of that is glass), and is estimated at **36 / 43 / 50 dBA at 1 m** with a clean cartridge (about +3 dB when loaded; band ±4 dB). It draws **1.2 / 3.2 / 7.5 W**, which is about 7 to 8 cooks per 18650 charge. Ex-works cost is about **$38.5 at 1k units and about $27 at 10k**. The weak points are listed in section 13.

## 2. Half-section (r to the right, z up, mm; z = 0 is the glass top surface at the hole)

```
 z
+65 |      ____________________ pill handle 78 x 38 x 22 (1x18650 lying across, PCB, button, USB-C)
    |     |  [====18650====]   |
+43 |     |____________________|
+39 |  ~~~~ halo shadow gap + light-pipe ring (neck dia 30) ~~~~
+37 |  _______________________________________________   puck top cover (PBT-GF, matte)
    | |  motor (outer rotor nested in wheel hub)      |
+32 | |  ===backplate===========                      |
    | |   \  \  \  wheel D82, 7 BC blades  \  \       ===>  360-deg exhaust slot z+23..+31,
+22 | |    \__\__\__________________\__\__\  felt-lined collector r41-62 ==> lip angled 15 deg up
+18 | |     (  bell-mouth eye D50  )                 |
+16 | |__[lip seal S4]______________[magnet/hall]__  | r=62 puck shell OD 124
    |   |=========== cartridge top ring OD 90 =====| |
    |   |  pleated combi pack OD84, 27 deep,      |  |   <-- room air in: shadow gap z+2..+7
    |   |  4.5 mm pitch, ~0.060 m2, ~21 g carbon  |  |       at puck base, through lug windows,
 +2 | __|________________________________________ |  |  __ collar flange OD128 (304, 0.5) + bayonet bead r55-58
  0 |=GLASS=|grommet|  | basket tab on flange  |   |__|   |=========== tempered glass 3.0 mm (hole 112)
 -3 |=======|  H   |  v annulus 100/88 (1772 mm2) |       \__  dome falls away (R=193, rise 58)
 -6 |  curl \______|  v                            \
    |    air-wash jet --> (slot h~6, 2.7 m/s @5 L/s)  Coanda onto glass underside -->
-12 |  ==== separator shelf OD130 (basket) ========  (dished: drip gutter)
-15 |   [S3 cartridge bottom gasket on basket bead]
-18 |   ::::: perforated band 40% open, D88, z-18..-37  <-- fumes in, radially
-37 |   :::::
-39 |   _____ solid tray (drip catch ~18 ml)
-42 |   _____ shield disc, 3 mm air gap (radiation)
    |   (rim plane at z = -58: basket clears the pan rim plane by ~16 mm)
```

## 3. Stack-up (z = 0 at the glass top surface at the hole)

| Element | Radial extent mm | z range mm | Material | Note |
|---|---|---|---|---|
| Pill handle (knob) | 78 x 38 pill, centred | +43 .. +65 | PC/PBT blend, matte | 1x 18650 across, PCB, dome switch under membrane, IPX7-type USB-C receptacle (approx.) |
| Halo gap + neck | r 0-15 neck; gap to r 40 | +39 .. +43 | PBT neck, PC light pipe | Light ring shows mode, filter and charge status; acts as thermal break |
| Puck top cover | r 0-62 | +37 .. +39 | PBT-GF15 | Motor boss, reflective foil underneath |
| Motor (outer rotor) | r 0-14 | +24 .. +37 | NdFeB **SH grade** (150 °C) | Sensorless, no electronics in the air path |
| Wheel backplate + blades | r 0-41 | +22 .. +34 | PA66-GF30 | D2 = 82 mm, b2 = 9 mm, 7 blades |
| Bell-mouth inlet (puck lower shell) | eye r 25 | +18 .. +22 | PBT-GF15 | K approx. 0.15 |
| Exhaust collector + slot | r 41-62 | +23 .. +31 slot | PBT-GF + 2 mm PET felt liner | Slot 8 x 390 mm = 3,016 mm² |
| Seal S4 (lip) | r 40-44 | +16 .. +18 | Silicone (puck side) | Clean side vs make-up plenum; a leak here is benign |
| Cartridge | OD 90 top ring / 88 body; pack OD 84 | -14 .. +16 | PBT-GF frame, combi media | Top ring larger than basket bore, so it cannot go in upside down |
| Seal S3 (gasket) | r 42-44 | -15 .. -14 | TPE/silicone foam on cartridge | The only bypass seal; renewed with each cartridge |
| Make-up shadow gap | r 62, between puck edge and flange | +2 .. +7 | (gap) | 5 x 390 mm = 1,948 mm² |
| Collar flange + bayonet bead | r 50.5-64 (bead r 55-58) | 0 .. +7 | 304, 0.5 mm, deep-drawn | Stainless ring visible around the puck foot |
| Silicone H-grommet | r 50.5-61 | -4.5 .. +1.5 | LSR, 60 Shore A | Wraps the edge of the 112 mm hole |
| Glass dome | OD 276, hole 112 | 0 .. -3.0 (at hole) | Tempered soda-lime 3.0 mm | Rise 58 mm, sphere R 193 mm |
| Collar sleeve + curl | r 50-50.5; curl to r 58 | +2 .. -6 | 304 | Spin-curled after insertion (production) |
| Coaxial annulus | r 44-50 | +2 .. -6 | (gap) | 1,772 mm² |
| Air-wash slot | r 50-65 | about -6 .. -12 | (gap) | Jet attaches to the glass underside |
| Basket separator shelf | r 44-65 | -11 .. -12 | 304, 0.4 mm | Splits jet from intake; dished outer edge acts as a gutter |
| Basket wall + tabs | r 44 | +2.5 .. -39 | 304, 0.4 mm | 3 tabs rest on the flange |
| Perforated intake band | r 44 | -18 .. -37 | 304, 1.0 mm holes on 1.5 mm pitch, 40% open | Also the splatter barrier |
| Tray + shield disc | r 0-44 | -39 / -42.3 | 304 0.4 / 0.3, spot-welded, 3 mm gap | Radiation shield and drip catch |
| Silicone stepped rim | glass edge to OD 292 | about -58 | Silicone | Steps for 26 and 28 cm pans; minimal overhang |

**Fit checks.** The cartridge top ring (+16) sits under the S4 lip (+16 to +18), which sits under the bell (+18). The wheel (+22 to +34) clears the top cover (+37). Basket bottom -42.3 against rim plane -58 leaves 15.7 mm of food clearance at the centre. The lid also rests on its rim on a counter with the basket clear. Puck OD 124 sits inside the flange OD 128.

## 4. Airflow and make-up air

- **Make-up path:** room air enters the shadow gap at the puck base, passes the three bayonet-lug windows (80% open) into the plenum around the cartridge frame, goes down the 100/88 annulus, and leaves through the curl as a 6 mm radial slot. It attaches to the glass underside and sweeps outward to the rim, then down the dome wall and across the pan. It returns at pan level to the centre, rises under the shelf and enters the band.
- **Containment:** the dome pressure equals the make-up path loss: **-4 / -11 / -26 Pa** at 3 / 5 / 7.5 L/s. That is in the target window at normal and has extra margin at boost. The rim seals, so any leak there flows inward.
- **Short-circuit:** with no shelf, an estimated 35 to 50% of the jet would turn straight into the intake. A 130 mm shelf 6 mm below the glass pushes the jet out to r = 65 at 1.9 m/s, already attached to the glass (the glass underside there is at z = -6). Estimated short-circuit: **15 to 25%** (est., to be smoke-tested). The cost: the dome interior behaves like 0.8 x Q for moisture. At 5 L/s and 0.3 g/s the dome dew point is about 50 °C (about 46 °C at the exhaust). The glass runs at 90 to 130 °C, so it stays clear once warm, and the air-wash keeps it clear near the centre while it warms up.
- **Gas stoves:** make-up air comes from 60+ mm above the pan, so it does not ingest flue gas from the rim. A little diluted flue gas that wraps over the dome may still be drawn in; that is harmless but adds heat.
- **Exhaust/intake separation:** the exhaust slot (+23 to +31) faces outward and 15° up. The intake (+2 to +7) faces outward and down, 16 mm lower. Buoyant 55 to 70 °C exhaust rises away. Estimated re-ingestion is under 10%, and it is filtered air anyway.

Flow areas and velocities (m/s, cold-equivalent; hot side about 1.15 x):

| Passage | Area mm² | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|
| Make-up shadow gap | 1,948 | 1.54 | 2.57 | 3.85 |
| Annulus 100/88 | 1,772 | 1.69 | 2.82 | 4.23 |
| Air-wash slot (r 50, h 6) | 1,885 | 1.59 | 2.65 | 3.98 |
| Band approach (gross 5,253, open 2,100) | 5,253 | 0.57 | 0.95 | 1.43 |
| Cartridge face (D84) | 5,542 | 0.54 | 0.90 | 1.35 |
| Media (0.060 m²) | 60,000 | 0.050 | 0.083 | 0.125 |
| Fan eye D50 | 1,963 | 1.53 | 2.55 | 3.82 |
| Exhaust slot | 3,016 | 1.00 | 1.66 | 2.49 |

## 5. Pressure budget (Pa, cold-equivalent flow)

| Element | Basis | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|
| Make-up shadow gap + lug windows | K 1.3 | 1.9 | 5.1 | 11.6 |
| Annulus + curl turn + jet exit | K 1.3 | 2.2 | 6.2 | 14.0 |
| **= dome pressure** | | **-4.1** | **-11.3** | **-25.6** |
| Perforated band (40% open, K about 8.2 on approach) | | 1.6 | 4.4 | 10.0 |
| Converge + turn into cartridge face | K 2 | 0.3 | 1.0 | 2.2 |
| Cartridge: pre-scrim + combi media 0.060 m² + pleat channels | about 650 Pa per m/s media + channel | 35 | 60 | 95 |
| Fan inlet (bell mouth) | | 0.7 | 2.0 | 4.5 |
| Collector + 360° slot | K 2 | 1.2 | 3.3 | 7.4 |
| **Total, clean** | | **43** | **82** | **145** |
| Total, loaded (cartridge x1.6, band x1.5) | | 65 | 121 | 208 |
| **Fan static at actual hot flow** (density correction) | | 46 / 70 | 92 / 130 | 158 / 225 (clean / loaded) |

**Fan operating points** (scroll-less backward-curved wheel, ψ = 2Δp/(ρu²) about 0.6, D2 82 mm):

| Mode | Hot flow | Δp clean / loaded | Tip speed | rpm clean / loaded | Air power | Electrical (η 20%, boost 90%, +0.25 W) |
|---|---|---|---|---|---|---|
| Low (3) | 3.7 L/s @ 95 °C | 46 / 70 | 12.6 / 15.6 m/s | 2,940 / 3,630 | 0.17 / 0.26 W | 1.2 / 1.7 W |
| Normal (5) | 5.7 L/s @ 67 °C | 92 / 130 | 17.3 / 20.5 m/s | 4,020 / 4,780 | 0.52 / 0.74 W | 3.2 / 4.4 W |
| Boost (7.5) | 8.3 L/s @ 53 °C | 158 / 225 | 22.1 / 26.3 m/s | 5,140 / 6,140 | 1.31 / 1.87 W | 7.5 / 10.6 W |

Flow coefficient at normal: φ = Q/(π D2 b2 u2) = 5.7e-3/(π·0.082·0.009·17.3) = 0.14, a healthy point for a backward-curved wheel. Blade-pass frequency at normal is 7 x 67 Hz = 470 Hz. The clean total is lower than the lead's 150 Pa because the cartridge is a low-velocity pleat pack, not a granular bed.

## 6. Fan

- **Production:** custom 82 mm, 7-blade backward-curved wheel (PA66-GF30, about 8 g), pressed onto a 22 mm-stator outer-rotor 3-phase BLDC motor (SH-grade magnets, ball bearings, high-temperature grease). It is driven by an off-the-shelf sensorless sinusoidal FOC driver IC on the knob PCB (TI MCF8316A-class, approx.). Sinusoidal drive is quieter than block commutation. The wheel sits in **filtered** air, so it does not collect grease and is never washed.
- **Prototype:** an SLA (high-temperature resin) or MJF PA12 wheel on a 2204-class outrunner (about 1,400 to 2,300 KV, approx.), with a small BLHeli-type ESC or a SimpleFOC Mini board (approx.).
- **Fallback:** a 75 x 75 x 30 mm 12 V scroll blower fits inside the 124 mm puck (diagonal 106 mm). Per C2 it runs out at about 4.9 L/s, which is enough to validate the flow path on day one.
- **Motor sizing:** at loaded boost the shaft needs 1.87 W / 0.33 = 5.7 W at 6,140 rpm, which is 8.8 mN·m. That is within a 2204's range.

## 7. Filter (cartridge)

- **Geometry:** a round pleat pack with OD 84 mm, pleat depth 27 mm and 4.5 mm pitch. Media area is 5,542 mm² x 2 x 27 / 4.5 x 0.9 (edge loss) ≈ **0.060 m²**. The frame is 30 mm tall.
- **Media:** combi media (electret synthetic fine layer + 350 g/m² activated carbon + cover scrims, about 1.4 mm thick), with a sacrificial PET pre-scrim on the upstream face to catch grease. Carbon: 0.060 x 350 ≈ **21 g**.
- **Contact time:** carbon layer about 1.2 mm at 0.083 m/s gives **about 14 ms at normal** (about 9 ms at boost). That is 3 to 4 times the category's 3 to 6 ms. Even so, aldehydes are poorly adsorbed on plain carbon; an impregnated carbon is an option at about +$0.40.
- **Particulate:** at 0.08 m/s, diffusion capture lifts a MERV-13/14-class combi to roughly 70 to 85% at 0.3 µm (est.). That is not HEPA. Visible haze drops sharply, but a smoke-alarm-level sear will not be fully scrubbed in a single pass. Because the dome is sealed, it is multi-pass while the lid stays down.
- **Life:** pressure about x1.6 after 20 to 30 cooks (est.). Firmware counts fan-hours weighted by mode, and the halo shows amber when the cartridge is due. Odour breakthrough is likely the earlier limit, at about 1 month of daily use.
- **Frame:** PBT-GF (HDT about 200 °C). The pleat pack is potted with high-temperature silicone, not polyamide hot-melt, so it survives the 120 to 150 °C fan-off soak under the shield. A ferrite magnet in the top ring tells the puck's Hall sensor that a cartridge is present, and the fan will not run without one.

## 8. Power electronics

- **Cell:** 1x 18650, 3.0 Ah, high-drain (Samsung 30Q / EVE class, approx.), with nickel tabs spot-welded on and soldered to the PCB. Usable energy is about 10.2 Wh.
- **Single PCB in the knob, about 60 x 30 mm:** MCU (CH32V003 / ATtiny-class); FOC driver; synchronous boost to 9 V (TPS61088-class, approx.); USB-C 5 V / 2 A switching charger (IP2312-class, approx.) with 5.1 kΩ CC resistors; protection IC plus dual FET; two 10 k NTCs (cell, exhaust); Hall sensor (cartridge); dome switch; 8 RGB LEDs under the light pipe.
- **Puck-to-knob wiring:** 3 motor phases + 2 NTC wires + 3 Hall wires through the neck, plugged into a JST-SH connector.
- **Modes:** one button: tap cycles Auto / Boost / Off; hold for 2 s to power off.
  - **Auto:** normal flow, raised as needed to keep the exhaust at or below 70 °C.
  - **Boost:** times out after 3 minutes; also used for the tilted "canopy" position when stirring.
  - **After-run:** when cooking ends the fan runs at low until the exhaust is below 45 °C (at most 20 min). 15% of the battery is reserved for this.
  - **Temperature limits:** charging is blocked above 45 °C cell temperature. Above 55 °C the fan is forced up; at 60 °C the device shuts down and the halo shows red.
- **Runtime:** 3.2 h at normal (clean cartridge), 2.3 h with a loaded one. A typical cook (15 min normal + 3 min boost + 5 min after-run) uses about 1.3 Wh, so **about 7 to 8 cooks per charge**. Charging takes about 1.8 h.
- **Prototype build:** Seeed XIAO RP2040, ESC, a USB-C TP4056-with-protection module, a boost module, 2 NTCs, a button, an 8-LED WS2812 ring. About 25 solder joints. No SMD work is needed.

## 9. Thermal strategy

- **Exhaust temperature** is 25 °C + P/(ṁ·cp) for 250 W: 95 / 67 / 53 °C at 3 / 5 / 7.5 L/s. Auto mode therefore will not sit at Low over a searing pan. In the air path, only the wheel (PA66-GF), the motor (SH magnets, bearing grease), the PBT shell and the felt see exhaust; all are rated above 120 °C. All electronics are in the knob.
- **Knob:** isolated by the 4 mm halo gap, a 30 mm PBT neck, reflective foil under the puck top and a 2 mm silicone-foam pad under the cell. Estimated cell temperature is 40 to 45 °C after 20 min at normal and 50 to 55 °C if left at low over a hot pan. That second case is why Auto and the 55 °C fan-up rule exist.
- **Heat soak (fan off, lid on a hot pan):** natural draft through the cartridge is negligible (a stack head of about 0.16 Pa). Heat arrives by radiation and conduction. The double tray keeps the cartridge face below about 120 °C. Exchange flow up the open annulus lets warm fumes out of the make-up gap: a small odour leak and the main heat path into the puck. The forced after-run is the fix. If the battery is empty, the halo shows red and the manual says "lift the lid off the heat".
- **Glass** runs at 90 to 130 °C from radiation. Tempered soda-lime handles that easily. The air-wash cools the area around the collar and grommet.
- **Gas stoves:** the rim steps sit inside the pan lip so the outer bead overhangs by 4 mm or less. Silicone handles 230 °C continuously and about 300 °C briefly. A high flame that wraps a small pan can exceed that, so the rule is "flame within the pan base". This is still a risk.

## 10. Mass budget (g, est.)

| Item | g |
|---|---|
| Glass dome 3.0 mm, OD 276, rise 58 (cap area about 60,500 mm²) | 455 |
| Silicone stepped rim (slimmed from the CAD's 284 g, section about 1.4 cm²) | 75 |
| H-grommet | 10 |
| Collar 304, 0.5 mm, curled | 41 |
| Basket + shelf + band + double tray, 0.4/0.3 mm | 95 |
| Cartridge (frame 14, media 33, gaskets/magnet 5) | 52 |
| Puck shells, felt, seal | 70 |
| Wheel + motor | 28 |
| Knob shells, light pipe, membrane | 23 |
| 18650 cell | 46 |
| PCBA + wiring | 13 |
| **Total** | **about 908 g** (puck + knob module about 180 g) |

The dome is half the mass. A 2.5 mm injection-moulded PSU dome (clear amber, Tg 185 °C, food-contact and dishwasher-safe) would save about 270 g, for a total of about 640 g. It carries a tool cost of about $40-60k, scratch risk, and loses the glass look. Recommendation: offer it later as a "Light" SKU.

## 11. Part list and BOM at 1k (ex-works, est.)

| Part | Material | Process | $ |
|---|---|---|---|
| Dome glass, 112 mm hole cut before tempering | Soda-lime 3.0 mm | Bend + temper | 4.50 |
| Stepped rim | Silicone | Compression or LSR moulding | 2.20 |
| H-grommet | LSR | Moulding | 0.40 |
| Collar with bayonet bead, curled in assembly | 304, 0.5 mm | Deep draw + spin-curl | 3.00 |
| Basket (wall, perforated band, shelf, tray, shield) | 304, 0.4/0.3 mm | Perforate, draw, spot-weld, electropolish | 4.50 |
| Cartridge (frame, pleated combi, potting, gasket, magnet) | PBT-GF + media | Mould + pleat + pot | 3.00 |
| Puck upper + lower shells | PBT-GF15 | Injection moulding (2 tools) | 2.60 |
| Collector felt + S4 lip seal | PET felt, silicone | Die-cut / moulding | 0.40 |
| Wheel | PA66-GF30 | Injection moulding | 0.50 |
| BLDC motor | Wound stator, SH magnets | Catalog or semi-custom | 3.00 |
| Knob shells, light pipe, button membrane | PC/PBT, PC, silicone | Injection moulding | 1.60 |
| 18650 cell, 3.0 Ah | Li-ion | Purchased | 2.80 |
| PCBA (MCU, FOC, boost, charger, protection, USB-C, LEDs, Hall, NTCs) | FR4 | SMT | 5.20 |
| Harness, JST, fasteners, labels | | Purchased | 0.80 |
| Assembly + end-of-line test (flow, current, leak) | | Labour | 2.50 |
| Packaging + manual | | | 1.80 |
| **Total** | | | **about 38.8 at 1k / about 27 at 10k** |

Tooling, est.: glass bending die about $3k; metal draw and pierce tools about $15k; 6 plastic tools about $35k; rim and grommet about $8k. Total **about $61k**. Replacement 2-pack cartridges: COGS about $5, retail $15.

## 12. Cleaning, user experience and assembly

**User sequence:**
1. Lift the lid by the pill handle. It is centre-balanced and stands on its rim on the counter; the basket clears by 16 mm.
2. Hold the dome rim and twist the pill 30° counter-clockwise until it clicks free, then lift the module off. The stainless foot ring stays on the glass.
3. Pull the cartridge out by its top tab. It goes out whole, dirty face down; drips land in the tray.
4. Pull the basket out by its tabs.
5. Put the dome (with collar) and the basket in the dishwasher; the 292 mm dome fits a bottom rack. Wipe the puck's inlet lip with a cloth. Nothing in the puck is ever greasy.
6. Reassemble: drop in the basket (no orientation), then the cartridge (keyed), then twist the module on. The fan will not start without a cartridge (Hall interlock).

**Factory order:**
1. Fit the grommet into the glass hole.
2. Insert the collar from above.
3. Spin-curl the sleeve end (glass held in a fixture, controlled force).
4. Press on the rim.
5. Press the wheel onto the motor and screw the motor to the top cover.
6. Clip the lower shell and felt in place.
7. Route the harness through the neck and screw the knob base on.
8. Plug in the PCB with the cell, then close the knob (screwed + gasket).
9. Run the end-of-line flow and current test.

**Drips:** condensate and grease on the glass underside run outward (the centre is the high point) to the rim and back into the pan. The collar area drips onto the dished shelf gutter (about 10 ml). Anything inside the basket lands on the solid tray (about 18 ml). Both are emptied by the wash.

**Part count:** 4 user-separable modules (dome, basket, cartridge, module) and about 16 custom parts. C2 has 9; this concept trades part count for performance.

## 13. Honest weaknesses and top risks

1. **Mass is about 0.91 kg.** That beats V1 but is not lighter than Oilvent (920 g); the glass dominates. The PSU SKU is the lever.
2. **Air-wash short-circuit** of 15 to 25% (est.) is unverified. If smoke tests show more, the shelf must grow (more mass, less food clearance).
3. **The custom fan is real development:** wheel aerodynamics, motor sourcing, and acoustic tonality at 470 Hz blade-pass. The noise estimate (43 dBA at normal) relies on a 6 to 7 dB credit for a good backward-curved wheel with FOC drive and a lined slot, compared with the scroll-blower duty law (about 48 dBA). It could land at 47.
4. **The cell sits above a puck at 65 to 95 °C.** Firmware (Auto, after-run, cut-offs) is safety-relevant and must be validated, including the empty-battery heat-soak case.
5. **Cost** of $39 at 1k is above the $25 to 28 target. It is only viable at the $89 MSRP until volume reaches about 10k.
6. **Fan-off leak:** with the fan off, warm fumes leave through the open annulus. A light check flap would fix it but adds a part; the after-run is the mitigation.
7. **The gas-stove rim** relies on silicone near 200 to 300 °C flue gas.
8. **Two pan sizes per rim** (26 and 28 cm). The 24 and 30 cm sizes need other SKUs.
9. **Spin-curling the collar onto tempered glass** needs process development; prototypes use rings and screws.
10. **Carbon (21 g)** handles odour for weeks, not months, and is weak on aldehydes. The cartridge is a recurring cost the user will notice.

## 14. Prototype plan (about 7 weeks, about $900)

1. **Week 0:** order 10 custom tempered domes (OD 276, rise 58, 3.0 mm, 112 mm hole) from the lid supplier that already accepts a single centre cut-out. Lead time is 4 to 6 weeks. In parallel, build "Proto A" on a thermoformed 3 mm PC dome or a 30 cm PC food cover with a 112 mm hole saw. Keep test cooks to 15 min or less because of the PC heat limit.
2. **Collar (prototype):** a 4" OD x 0.035" 304 tube section (McMaster, approx.) welded or epoxied (JB-Weld high-temperature) to a laser-cut 1.5 mm 304 top ring with bayonet notches. Add a laser-cut bottom ring (SendCutSend) and 3 M3 A4 screws through a grommet cast in food-grade platinum silicone (or cut from McMaster high-temperature silicone sheet).
3. **Basket:** v0 printed in PA6-CF; v1 made from McMaster 304 perforated sheet (about 40% open, approx.) rolled and riveted, with a laser-cut shelf and tray.
4. **Cartridge:** cut an activated-carbon combi cabin filter (30 mm pleat) into an 84 mm disc and pot it in a printed ASA ring with RTV silicone; add a foam gasket and a magnet.
5. **Fan:** a 7-blade wheel (SLA high-temperature resin) on a 2204 outrunner + ESC. Bring up the 75 x 75 x 30 mm blower alongside it as a reference.
6. **Puck and knob:** MJF PA12 (Xometry/JLC); electronics as in section 8.
7. **Instruments:**
   - Inclined manometer or a Sensirion SDP810-class sensor (approx.) for dome pressure.
   - Bag-fill or hot-wire anemometer for flow.
   - K-type thermocouples (MAX31855) on the cell, exhaust, tray and rim.
   - PMS5003 PM2.5 sensor (approx.) at 1 m.
   - SPL meter.
   - Incense or smoke pellets for flow visualisation, then bacon and steak searing.
   - A gas-stove test, and a heat-soak test (lid left on a 250 °C pan with the fan off).
8. **Pass gates:**
   - 5 L/s at 45 dBA or less.
   - Dome at -8 Pa or lower at normal.
   - No visible smoke escape with the lid down.
   - Cell at 55 °C or less in every case.
   - At least 60% PM2.5 reduction compared with an open pan.

## 15. Why it wins (compared with C2)

C2 is cheaper and simpler. This concept delivers the **full design basis** (5 L/s normal, 7.5 boost against C2's 4 / 4.9). It keeps the fan and wheel permanently in clean air, renews the only critical seal with every cartridge, and gives the glass a live air-wash so the cook can see the food. It is lower (65 mm against 70 mm) and lighter (about 0.91 kg against about 1.1 kg). It cleans with one twist and two lifts. It is the version that matches "streamlined and they just work"; the extra about $10 of COGS is the "quality engineering, +$10 retail" trade the founder asked for.
