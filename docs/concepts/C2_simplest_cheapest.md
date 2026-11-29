# C2 — "PanHalo Mono": the simplest, cheapest design that still truly works

Concept shoot-out entry, lens **C2_simplest_cheapest**. Date: 23 November 2026.
All catalog figures are recalled from memory and tagged *(approx.)*; every number marked "est." is my own arithmetic (script: one-dimensional flow network with hot-air correction, reproduced in section 5). Nothing here has been measured.

---

## 1. Verdict in one paragraph

Keep the sealed glass dome, the single centre hole, the top-fed coaxial make-up air and a real pleated particulate + carbon cartridge. Throw away everything that needs development: the custom scroll-less wheel, the 360-degree exhaust slot, the stainless collar, the perforated mesh band, the three fixed speeds and the lift sensor. What is left is **four things the user touches** (dome, basket, cartridge, puck), **nine custom-tooled parts**, a **catalog 75 x 75 x 30 mm scroll blower used exactly as bought**, one 18650 cell and one small PCB. Estimated ex-works cost at 1,000 units is about **$25** including a spare cartridge, assembly and packaging (about $20.5 at 10,000), tooling about $32k. The first prototype is two 3D-print orders, a cut-down cabin air filter, a $20 wok lid and about 14 solder joints.

The price of simplicity is stated plainly in section 13: the 75 mm catalog blower is only about 9 % efficient and runs out of flow at about **4.9 L/s**, so C2 delivers **3 L/s (quiet) / 4 L/s (normal) / 4.9 L/s (max)** instead of the 3 / 5 / 7.5 L/s design basis, at an estimated **41 / 44 / 48 dBA at 1 m** and about 5 W in normal. It is 70 mm tall above the glass (the lead's concept: 60 to 65 mm) and weighs about 1.1 kg because the dome is glass.

## 2. What C2 keeps, changes and kills

| Feature of the provisional concept | C2 decision | Reason |
|---|---|---|
| Sealed dome, one centre hole, silicone stepped rim | **Keep** | It is the physics advantage. Use the lid factory's existing dome and rim tooling; only the hole (110 mm, cut before tempering) is new |
| Make-up air from above, coaxial with the fumes, leaving as a wall jet under the glass ("air-wash") | **Keep, at zero part cost** | Needed for gas stoves and for a clear, cool glass. In C2 it is just the gap between the two walls of one moulding |
| Make-up inlet as a shadow gap at the puck base | **Move** to the seam under the puck cover; air flows *through* the puck | No extra height, no visible grille, and 3 to 5 L/s of room air continuously flushes the blower body and wiring |
| Stainless collar clamped in the hole | **Replace** with two black PPS-GF40 mouldings (hub + nut) | Cheaper tools, 50x lower thermal conductivity than steel (protects the puck), same dishwasher and heat rating |
| Basket with perforated band + washable mesh | **Simplify** to one drawn stainless cup with four open windows, a labyrinth U-turn and a flat mesh disc | No cam-pierced perforation, no welded band, nothing to scrub but smooth steel |
| Pleated combi cartridge straddling the glass | **Keep**, top-loaded, one seal | Pleat depth raised to 26 mm to get 0.088 m2 through a 110 mm hole |
| Custom ~80 mm scroll-less wheel, 360-degree exhaust slot | **Kill** | Replaced by a catalog scroll blower used as-is, exhausting through a rear louvre |
| Knob with cell + PCB on a short neck | **Keep** | A lid needs a handle anyway and the knob is the coolest place on the product |
| Halo light ring | **Keep**, but the neck part itself is the light guide | It is the brand; costs four LEDs |
| Battery vs USB-C cord | **Battery (one cell)** | A tethered lid that is lifted every minute over burners is not acceptable; a cord + adapter costs the same as a cell + charger |
| Three fixed speeds + lift/tilt boost | **Replace** with thermostatic *Auto* + *Max* on one button | Exhaust temperature, not capture, sets the needed flow (section 8); the sensor is already there |

## 3. Architecture

**Lid assembly (permanent, dishwasher-safe).** A 300 mm tempered soda-lime glass dome (3.2 mm, 55 mm rise) with a 110 mm centre hole and the supplier's standard stepped silicone rim. A black PPS hub is clamped in the hole between two silicone gaskets by a PPS nut. The hub is one straight-pull moulding: top flange, outer sleeve, eight ribs, inner sleeve ("well") and a small collar that closes the bottom of the annulus. The 5.5 mm annulus between the sleeves is the make-up air duct.

**Basket (removable from below, quarter-turn).** One deep-drawn 304 stainless cup. Its top flange continues the hub collar outward to R63 and forms the floor of the wall-jet slot; its wall carries four open windows; its solid bottom is the radiation shield and grease tray. A flat 30-mesh stainless disc lies on three pips inside it.

**Cartridge (consumable, dropped in from above).** A round mini-pleat pack, 88 mm diameter x 26 mm pleat depth, in a stiff band with one foam flange gasket. It hangs in the well by its flange.

**Puck (twist-off, never washed, never sees grease).** A 116 mm x 37 mm PBT shell holding the blower on a foam seat, a flat cover floating 7 mm above the skirt, and a 72 mm knob on a translucent 46 mm neck. Cell, PCB, button, USB-C and LEDs are all inside the knob; one 4-wire lead and two thermistor leads go down the neck.

### Air path

1. **Make-up (clean, cold):** room air enters the 7 mm seam under the cover (270 degrees; the rear 90 degrees is blanked above the exhaust), drops through the three segment-shaped spaces between the square blower and the round skirt, passes the port ring in the puck floor, runs down the hub annulus, turns on the collar and leaves radially through a 5.5 mm slot under the nut as a wall jet that hugs the glass, descends at the rim and returns inward across the pan.
2. **Fume (dirty, hot):** dome air enters the four basket windows, turns down the 5.7 mm gap between basket and well, makes a U-turn under the well lip (droplets above roughly 8 to 15 microns impact and drain into the tray), rises through the mesh disc and the cartridge, converges in a 12 mm plenum into the blower eye and is blown out of the rear louvre, angled 20 degrees upward and away from the cook.

Only one seal is safety-critical: the cartridge flange, squeezed between the flat puck floor and the well rim by the bayonet. The same squeeze separates the blower inlet from the make-up ports. If it leaks toward the make-up side the fan only swallows clean air (lost performance, no escape of fumes).

### Half-section (right half, schematic; radial scale about 1 character per mm to R66, vertical not to scale)

```
 z [mm]   CL (r=0)
 +70.3    |____________________________________           KNOB CAP  dia 72 x 22.5
          |   [======= 18650 =======]  [ PCB ] |           cell + PCB + button + USB-C
 +47.8    |______________________    __________|
          |      halo neck dia 46 |  |   <- 7 mm finger gap, neck is the light ring
 +40.8    |_______________________|__|_______________________________   COVER dia 120
 +38.8    |                                                 <===  MAKE-UP AIR IN
 +32.0    |   .--------------------------------------.    |``````|        (7 mm seam, 270 deg)
          |   |  75 x 75 x 30 catalog scroll blower  |    v      |
          |   |  used as bought: inlet down,         |    v      |   PUCK SKIRT dia 116
          |   |  outlet -> rear louvre (not shown)   |    v      |   three down-flow zones
  +8.3    |   '----------.   eye dia 46   .----------'    v      |
  +5.3    |==============| ...plenum...   |======[ports]==v======|   puck floor + port ring
  +3.5    |~~ cartridge flange gasket ~~~~~~~~~~|#|   |####|        hub flange R54-59, bayonet
   0.0  --|-------------------------------------|#| v |#|----------------------  glass top
  -3.2  --|      PLEATED COMBI CARTRIDGE        |#| v |#|----------------------  glass bottom
          |      dia 88 x 26 pleat              |#| v |#|######|    (hole R55)   nut R54-61
 -11.0    |      0.088 m2, 17.6 g carbon        |#| v |#'------'
          |      hangs in the well              |#| '--------->  ->  MAKE-UP OUT, 5.5 mm wall-jet slot
 -16.5    |                                     |#|=====.__________   basket flange R53-63
 -19.5    |                                     |#|     :   <===  FUME IN (4 windows 70 x 10)
          |                                     |#|  v  :
 -29.5    |                                     |#|  v  |   basket wall R53 (304, 0.4 mm)
 -31.5    |_____________________________________|#|  v  |
 -32.0    | - - - - - 30-mesh disc - - - - - - -   <-'  |   U-turn under the well lip (6.5 mm)
 -38.4    |=============================================|   solid tray: radiation shield + gutter
          r=0                                  44 47   52.5 55   59 61 63
```

## 4. Dimensions and stack-up

**Envelope.** Puck 116 mm diameter (cover 120 mm) x 37 mm; knob 72 mm; top of knob **70.3 mm above the glass**; basket bottom **38.4 mm below the glass top** (35.2 mm below the underside); opaque footprint under the glass 126 mm; dome 300 mm glass (about 320 mm over the rim), 55 mm rise, spherical radius 232 mm; glass hole 110 mm. Pan-rim plane is at about z = -58, so the tray clears it by 19 mm; under-glass headroom above the pan rim is 38 mm at r = 100 mm.

z = 0 at the glass top surface at the hole edge; negative is below.

| Element | Radial extent (mm) | z range (mm) | Material | Note |
|---|---|---|---|---|
| Knob cap | 0 to 36 | +47.8 to +70.3 | PBT or PC/ABS V-0, textured | Holds 18650 (18.5 x 65), PCB, button, USB-C at rear |
| Halo neck / knob base | 0 to 23 | +40.8 to +47.8 | Translucent smoke PC | 7 mm finger gap; light guide for 4 LEDs; wire duct |
| Cover | 0 to 60 | +38.8 to +40.8 | PBT-GF30 | 2 mm drip overhang over the skirt |
| Make-up seam | 58 to 60 | +32.0 to +38.8 | (opening) | 270 degrees, 19.1 cm2 |
| Puck skirt | 56 to 58 | +3.5 to +32.0 | PBT-GF30 V-0 | Rear louvre z +9 to +36 for the blower outlet (27 x 46 mm) |
| Blower 75 x 75 x 30 | square, half-width 37.9; corners R53.5 | +8.3 to +38.3 | PBT (catalog part) | On a 3 mm ribbed foam seat; eye 46 mm |
| Puck floor + port ring | 42 to 56; ports R47.5 to 52 | +3.5 to +5.3 | PBT-GF30 | 13.5 cm2 of ports; central opening 84 mm |
| Hub top flange + gasket | 54 to 59 | 0 to +3.5 | PPS-GF40 on 1 mm silicone | Bayonet ramps for the puck; seat cone matches the glass (14 degrees) |
| Cartridge flange gasket | 44 to 47 | +1.5 to +3.5 | PU or silicone foam | The one critical seal |
| Glass | 55 to 150 | 0 to -3.2 at the hole | Tempered soda-lime | Hole ground and polished before tempering |
| Hub outer sleeve | 52.5 to 54 | +1.0 to -11.0 | PPS-GF40 | 4-start thread for the nut |
| Make-up annulus | 47 to 52.5 | +3.5 to -16.5 | (duct) | 15.1 cm2 net of 8 ribs |
| Hub inner sleeve (well) | 45.7 to 47 | +1.5 to -31.5 | PPS-GF40 | Guides and shields the cartridge |
| Clamp nut + gasket | 54 to 61 | -3.2 to -11.0 | PPS-GF40 on 1 mm silicone | Underside ramped so the jet attaches to the glass |
| Wall-jet slot | at r = 53.5 | -11.0 to -16.5 | (opening) | 17.6 cm2 |
| Hub collar | 47 to 52.4 | -16.5 to -18.0 | PPS-GF40 | Annulus floor; carries 3 bayonet lugs for the basket |
| Basket flange (deflector) | 53.1 to 63 | -16.5 | 304 SS 0.4 mm | Shields the windows from the jet |
| Basket wall and windows | 52.7 to 53.1 | -16.5 to -38.4; windows -19.5 to -29.5 | 304 SS 0.4 mm | 4 x 70 x 10 mm = 28 cm2 |
| Pleat pack | 0 to 44 | -4.0 to -30.0 | Combi media | 24 pleats, pitch 3.6 mm, depth 26 mm |
| Cartridge band | 44 to 45.4 | +1.5 to -31.0 | PET felt | 0.3 mm clearance to the well |
| Plenum | 0 to 42 | -4.0 to +8.3 | (space) | 12.3 mm gate into the blower eye |
| Mesh disc | 0 to 45 | -32.0 | 304, 30-mesh, hemmed | On 3 pips; lifts out |
| Tray (basket bottom) | 0 to 53.1 | -38.0 to -38.4 | 304 SS 0.4 mm | 8.5 mm gutter below the windows, about 70 mL |

Radial fit check through the 110 mm hole: 55.0 glass, 54.0 gasket, 52.5 outer sleeve bore, 47.0 well outside, 45.7 well bore, 45.4 cartridge band, 44.0 pleat pack. Every hub feature below the flange is at or inside R54, so the hub drops through the hole from above and the nut and basket go on from below.

## 5. Airflow arithmetic

Flows are quoted as make-up air at 25 C. The fume side is corrected for exhaust temperature (250 W picked up by the air): the blower handles 15 to 25 % more volume at 13 to 20 % lower density. The lead's budget does not appear to include this, and it matters: at equal rpm the fan makes less pressure while the hot side needs more.

**Flow areas and velocities** (hot-side velocities at exhaust temperature):

| Section | Area (cm2) | 3 L/s | 4 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|---|
| Cover seam | 19.1 | 1.6 m/s | 2.1 | 2.6 | 3.9 |
| Floor ports | 13.5 | 2.2 | 3.0 | 3.7 | 5.6 |
| Hub annulus | 15.1 | 2.0 | 2.6 | 3.3 | 5.0 |
| Wall-jet slot | 17.6 | 1.7 | 2.3 | 2.9 | 4.3 |
| Basket windows | 28.0 | 1.3 | 1.7 | 2.0 | 2.9 |
| Labyrinth gap | 17.9 | 2.1 | 2.6 | 3.2 | 4.6 |
| Cartridge face | 60.8 | 0.61 | 0.77 | 0.94 | 1.35 |
| Media (0.088 m2) | 879 | 4.2 cm/s | 5.4 | 6.5 | 9.3 |
| Blower outlet | 12.4 | 3.0 | 3.8 | 4.6 | 6.6 |

The wall jet (2.3 m/s at the slot at 4 L/s) still has roughly 1.1 m/s when it reaches the rim (plane wall-jet decay with radial spreading, est.), which is what sweeps the glass and sets up the down-at-the-rim, in-across-the-pan circulation.

**Pressure budget, clean cartridge, oil-rated fine layer** (Pa; K is the loss coefficient on the local velocity head):

| Element | 3 L/s | 4 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|
| Cover seam (K 1.5) | 2.2 | 3.9 | 6.1 | 13.6 |
| Floor ports (K 1.0) | 2.9 | 5.2 | 8.1 | 18.3 |
| Hub annulus (K 0.3) | 0.7 | 1.2 | 1.9 | 4.4 |
| Turn + wall-jet slot (K 1.6) | 2.8 | 4.9 | 7.7 | 17.3 |
| **Dome gauge pressure** | **-8.6** | **-15.2** | **-23.8** | **-53.6** |
| Basket windows (K 1.5) | 1.3 | 2.1 | 3.2 | 7.0 |
| Labyrinth gap + U-turn | 4.6 | 7.8 | 11.9 | 25.6 |
| Mesh disc | 0.5 | 0.9 | 1.4 | 3.0 |
| Cartridge media (52 Pa at 5.3 cm/s, 25 C) | 47.9 | 58.8 | 69.9 | 97.6 |
| Pleat channels | 3.6 | 5.1 | 7.0 | 12.9 |
| Plenum gate | 1.1 | 1.9 | 2.8 | 6.1 |
| Exhaust louvre (K 0.4) | 1.7 | 2.9 | 4.4 | 9.4 |
| **Total, clean** | **69** | **95** | **124** | **215** |
| Total, end of life (media x1.5) | 93 | 124 | 159 | 264 |
| Exhaust temperature (250 W / 150 W) | 95 / 67 C | 77 / 56 C | 67 / 50 C | 53 / 42 C |
| Blower volume flow (hot) | 3.7 L/s | 4.7 | 5.7 | 8.2 |
| Dew point of exhaust (0.3 g/s water) | 52 C | 47 C | 44 C | 38 C |

The cartridge is 60 to 70 % of the total. With an ordinary (not oil-rated) H11 electret layer the clean totals fall to 54 / 76 / 102 / 183 Pa; that is the low-pressure option if testing shows the oil-rated layer is not needed.

## 6. Fan

**Choice: one catalog 75 x 75 x 30 mm, 12 V, dual-ball-bearing scroll blower with PWM and tach (4-wire), 5,500 rpm class, used as bought.** Model curve *(approx., from recalled catalog data for this frame size: about 6 L/s free air and 167 Pa shut-off at 4,000 rpm, 43 dBA; scaled by the fan laws; curve shape P/Ps = 1 - (Q/Qfree)^1.5)*. Wheel about 61 mm, tip speed 12.8 / 15.3 / 17.6 m/s at 4,000 / 4,800 / 5,500 rpm. Candidates to check against their published curves before buying: Delta BFB0712 high-speed variants, Sanyo Denki San Ace B76 PWM, Sunon and NMB 75 x 30 blowers *(part numbers to be verified on DigiKey)*. Acceptance criterion: at least 125 Pa at 4.7 L/s at full speed.

| Operating point | Flow (25 C) | System pressure, clean / end of life | Blower speed, clean / end of life | Est. noise at 1 m | Est. electrical power |
|---|---|---|---|---|---|
| Auto floor ("quiet") | 3.0 L/s (6.4 CFM) | 69 / 93 Pa | 4,000 / 4,400 rpm | 41 / 43 dBA | 2.9 / 3.8 W |
| Auto typical ("normal") | 4.0 L/s (8.5 CFM) | 95 / 124 Pa | 4,800 / 5,200 rpm | 44 / 46 dBA | 5.0 / 6.5 W |
| Max (5,500 rpm) | 4.9 / 4.4 L/s | 121 / 138 Pa | 5,500 rpm | 48 dBA | 7.5 to 8.5 W |
| Design-basis 5 L/s | 5.0 L/s | 124 / 159 Pa | 5,600 / 6,000 rpm | not reachable when loaded | |
| Design-basis 7.5 L/s | 7.5 L/s | 215 / 264 Pa | 7,600 / 8,000 rpm | **not reachable** | about 20 W |

Noise basis: catalog 43 dBA at 4,000 rpm scaled by 50 log10(speed ratio), minus 2.5 dB because the inlet side radiates into the cartridge and dome; uncertainty plus or minus 3 dB. Power basis: air power (0.26 / 0.45 / 0.68 W) at 9 % total efficiency, which is typical of small forward-curved blowers. The blower sits on silicone foam and the puck on silicone gaskets so the glass dome is not driven as a sounding board (a likely contributor to V1's loudness).

**What the as-is blower costs.** The same system with a 97 x 33 mm blower would run 4 L/s at about 2,600 rpm (about 4 dB quieter) and reach 7.5 L/s at about 4,000 rpm, but needs a 130 mm puck and adds about 95 g. A purpose-made 80 mm backward-curved wheel in the same 116 mm puck would roughly halve the power and remove 3 to 5 dB. C2 deliberately does not take either step for the first product; the hub interface is identical for all three, so the puck can be upgraded later without touching the lid.

## 7. Filter

**One consumable: a round mini-pleat "combi" cartridge.**

- Geometry: pack face pi x 44^2 = 60.8 cm2; 24 pleats at 3.6 mm pitch, 26 mm deep; media area = 60.8 cm2 x 2 x 26 / 3.6 = **0.088 m2**. Media velocity 4.2 / 5.4 / 6.5 cm/s at 3 / 4 / 5 L/s.
- Laminate, upstream to downstream, about 0.95 mm total: PET spunbond scrim (also the coarse pre-layer); 200 g/m2 of 30x60-mesh activated carbon in a hot-melt web; oil-rated electret-enhanced melt-blown fine layer (the grade used for KP95 / P95 respirators, at least 95 % at 0.3 micron when new). Resistance used in section 5: 45 Pa (fine) + 7 Pa (carbon and scrim) at 5.3 cm/s *(est.; to be confirmed from supplier data sheets)*.
- Carbon: 0.088 m2 x 200 g/m2 = **17.6 g**. Residence time in the 0.55 mm carbon layer is 13 / 10 / 8.5 ms at 3 / 4 / 5 L/s. Milliseconds alone are not better than the category's 3 to 6 ms; what is better is the mass transfer: 0.45 mm granules at 5 cm/s give about 6 transfer units at 4 L/s (Wakao correlation, est.), against well under 1 for coarse carbon at 1 to 2 m/s. Expect 80 to 95 % initial single-pass removal of adsorbable organics in real bonded media.
- Life, stated honestly: about 0.9 g of organics at 5 % working capacity, 30 to 75 mg per smoky cook, so 12 to 30 cooks before the well-adsorbed compounds break through (light aldehydes sooner). Fine oil aerosol of 30 to 150 mg per cook over 0.088 m2 reaches the respirator oil-loading test dose (about 13 g/m2) after 8 to 40 cooks. **Rating: about 25 cooks or two months**, prompted by a fan-hour counter. That is parity with the category on life, with far more real media per cook.
- Construction: pleat pack with hot-melt bead spacers (polyamide or polyolefin hot-melt, not EVA), PET-felt edge band, one 3 mm foam flange gasket. No plastic frame, no screws. Target cost $1.45 at 1,000; sell as a 3-pack at $19.99 (about $0.27 per cook).
- Not "HEPA", and not claimed as such. The same band and flange can carry a mechanical E10 to E11 glass or ePTFE pack (immune to oil and heat, 35 to 60 Pa more). That would push the 75 mm blower past its limit and is the trigger for the fan upgrade in section 6.
- Heat limit: polypropylene melt-blown softens above about 110 C and slowly loses charge at 80 to 100 C. Section 8 keeps the exhaust at or below 70 C in normal use. A cartridge cooked by abuse cannot drip onto food: the mesh disc and solid tray are below it.

**Washable stage.** The basket is the grease stage: ballistic splatter hits the solid tray from below; airborne droplets above roughly 8 to 15 microns are thrown out in the U-turn and drain into the 70 mL gutter; the mesh disc is a flame barrier, finger guard and last coarse stage. Everything finer goes to the cartridge, whose upstream scrim is sacrificial.

## 8. Thermal strategy and control

**Exhaust temperature, not capture, sets the flow.** With the rim sealed and make-up from above, the dome is at -9 Pa even at 3 L/s, and the exhaust dew point (52 C at 3 L/s) is below the temperature of a radiantly heated glass dome. What 3 L/s cannot do during a hard sear is carry the heat: 95 C exhaust at 250 W. So C2 has no speed ladder. **Auto** runs the blower at its 3 L/s floor and raises speed only as needed to hold the exhaust thermistor at 65 to 70 C; **Max** pins 5,500 rpm. Gentle cooking is therefore quiet (about 41 dBA) and a hard sear gets everything the blower has. It costs nothing: the thermistor is needed anyway.

**Hot-lid run-on.** While the exhaust thermistor reads above 50 C the fan cannot be switched fully off; it idles until below 45 C. Below 5 % charge on a hot lid the halo flashes red and a piezo sounds: take the lid off.

**Heat soak (fan dead, lid left on a hot pan), est.:** glass 110 to 130 C; basket 150 to 200 C (stainless); hub at glass temperature (PPS, deflection temperature about 260 C); cartridge 120 to 150 C (the weak point, see section 7); puck floor 80 to 95 C and blower 60 to 75 C (PBT); cover 50 to 60 C. The knob is thermally a separate body: the neck's conduction resistance (about 127 K/W) is 17 times its own surface resistance to the surrounding air (about 7.6 K/W), so **the cell follows the local air temperature**, not the puck. Expect 40 to 55 C over electric or induction.

**Gas.** The rim seals; the make-up seam is 32 to 39 mm above the glass and the exhaust leaves rearward and upward, so neither breathes at the pan rim. A cast-iron skillet with two pour spouts (about 2.5 cm2 of leak) will still pull in roughly 0.7 g/s of flue gas at -15 Pa (orifice flow at 200 to 300 C gas density), worth 140 to 200 W. Auto answers with more flow, but on gas with a spouted skillet and a hard sear the exhaust can reach 90 to 100 C even at Max. Over electric or induction the same leak is harmless extra make-up air. The unresolved item is the knob sitting in the diluted flue plume of a large burner: 50 to 70 C local air is plausible. Protection ladder: cell thermistor (no charging outside 0 to 45 C; warning at 55 C; discharge cut-off at 60 C), protection IC, PTC, and a one-shot 77 C thermal cut-off on the cell. If gas-burner testing shows more than 60 C at the cell, the fix is a LiFePO4 18650 (about 5.8 Wh, half the runtime, far more heat-tolerant), not a redesign.

## 9. Power and electronics

Everything is on one two-layer PCB (about 22 x 50 mm) in the knob.

| Block | Part class | Note |
|---|---|---|
| Cell | 1 x 18650, 3,350 mAh, 12.1 Wh, welded tabs | Energy cell from a vendor with UN 38.3 and IEC 62133 reports |
| Input | USB-C receptacle, 2 x 5.1 k on CC, 5 V only | Rear of the knob; no charger in the box |
| Charger | 1 A single-cell linear charger with thermistor input | About 3.7 h from empty |
| Protection | Protection IC + dual MOSFET, PTC, 77 C thermal cut-off | |
| Boost | Synchronous boost, at least 5 A switch, fixed 12 V, enable from MCU | Up to 0.75 A out; under 1 uA off |
| MCU | 20-pin 8- or 32-bit, about $0.10 | 25 kHz PWM out, tach in, 2 thermistors, cell voltage, button, LEDs, piezo |
| UI | One button (press: Auto; again: Max; hold: off), 4 white + 1 amber LED into the neck, piezo | Halo brightness shows fan level; amber pulse = filter due or cell warm; red = low battery |
| Not fitted | Tilt switch footprint only | Lift-boost is unproven and the blower has no headroom for it |

Runtime, 11.1 Wh usable, 88 % boost efficiency: quiet 2.8 W gives 3.3 h (13 fifteen-minute cooks); normal 5.0 W gives 1.9 h (**7 to 8 cooks**); Max 8.5 W gives 1.1 h. Cell current at Max 2.7 A (0.8 C).

Cost-down path once the fan vendor is engaged: order the blower with a 5 V winding and replace charger + protection + boost with a single power-bank chip.

**Soldering for the hand-built prototype (about 14 joints, all through-hole or wire-to-pad):** cell holder leads to a USB-C 1S charge-and-protect board; that board's output through a slide switch to a 12 V step-up module; step-up output to the blower's red and black; a small microcontroller board (3.3 V) to the blower's PWM and tach wires, two 10 k thermistor dividers, a push-button and an LED. For the first bench week no soldering is needed at all: a 12 V wall adapter and a plug-in 4-pin PWM fan controller.

## 10. Materials, cleaning and use

| Zone | Parts | Material | Food contact / heat | Cleaning |
|---|---|---|---|---|
| Over food | Dome, rim | Tempered glass; platinum-cured silicone (LFGB / FDA grade) | Yes; glass unlimited, silicone 230 C | Dishwasher |
| Over food | Hub, nut, gaskets | PPS-GF40 food-contact grade; silicone | Yes; 200 C+ | Dishwasher, stays on the glass |
| Over food, greasy | Basket, mesh disc | 304 stainless, electropolished | Yes; unlimited | Dishwasher or steel wool; twist off from below |
| Dirty air only | Cartridge | PET, PP, carbon | No contact; 70 C in use | Never washed; replace |
| Clean air only | Puck, knob | PBT-GF30 V-0, PC | No contact | Wipe; never immersed |

- **After cooking:** twist the puck off (20 degrees, clean and dry, goes on the charger or in a drawer); lift the cartridge out by its flange and park it in the puck's underside recess; put the lid, with basket, in the dishwasher. Two motions, no tools. Because the make-up air only ever flows clean-to-dirty, the annulus and puck interior stay clean.
- **Filter change:** same two motions; hold the button 5 s to reset the counter.
- **Lifting:** by the knob, like any lid. The bayonet carries the lid (about 8 N) on three lugs; unlock torque is set at 0.5 N m with a snap detent so a lifting hand cannot unscrew it. Tilt the far edge up first so the plume leaves away from the cook.
- **Orientation:** button and halo face the cook, exhaust faces the back wall. This is the one thing the one-sided exhaust asks of the user.
- **Storage:** with the puck off, the lid is a normal 60 mm-high domed lid.
- **Drips:** condensed grease drains to the tray, not onto food; the tray is emptied by washing.

## 11. Mass budget (est.)

| Group | Items | Mass (g) |
|---|---|---|
| Lid as washed | Glass 565 (area 707 cm2 x 3.2 mm x 2.5 g/cm3), rim 90, gaskets 6, hub 46, nut 20, basket 47, mesh disc 8 | **782** |
| Cartridge | Media 29, band + gasket + hot-melt 9 | **38** |
| Puck | Blower 100, base 54, cover 27, knob cap + neck 30, cell 47, PCB 12, harness + seals + screws 16 | **286** |
| **Total** | | **about 1,106** |

Glass and rim are 59 % of the total. With 4 mm glass (if the supplier will not temper 3.2 mm at this size) add 142 g. Oilvent is 920 g with an open mesh; a plain 30 cm glass lid is 800 to 1,000 g. C2 does not solve weight; only a polymer dome would, and that is a tooling and gas-stove decision outside this lens.

## 12. Parts, cost and tooling

| # | Part | Material | Process | Est. unit cost at 1k (USD) |
|---|---|---|---|---|
| 1 | Dome 300 x 3.2 mm, 110 mm hole | Tempered soda-lime glass | Cut, edge-grind, slump, temper (supplier's dome form) | 3.40 |
| 2 | Stepped rim | Platinum silicone, 90 g | Compression moulding (supplier's tool) | 1.35 |
| 3 | Hub gaskets x2 | Silicone 50 Shore A | Die-cut / moulded | 0.22 |
| 4 | Hub | PPS-GF40, 46 g | Injection, straight pull | 0.80 |
| 5 | Clamp nut | PPS-GF40, 20 g | Injection, 4-start thread | 0.45 |
| 6 | Basket | 304 SS 0.4 mm, 47 g | Deep-draw, pierce 4 windows, 3 dimples, electropolish | 1.00 |
| 7 | Mesh disc | 304 30-mesh | Die-cut, hemmed rim | 0.28 |
| 8 | Cartridge x2 (one fitted, one spare) | Combi pleat pack, PET band, foam flange | Mini-pleat line | 2.90 |
| 9 | Blower 75 x 75 x 30, 12 V, PWM + tach, dual ball | Catalog | Purchased | 3.30 |
| 10 | Puck base | PBT-GF30 V-0, 54 g | Injection | 0.60 |
| 11 | Cover | PBT-GF30, 27 g | Injection | 0.38 |
| 12 | Knob cap | PBT or PC/ABS V-0, 20 g | Injection, moulded texture, no paint | 0.32 |
| 13 | Halo neck / knob base | Translucent PC, 10 g | Injection | 0.22 |
| 14 | Button cap | Silicone | Moulded | 0.08 |
| 15 | Seals: blower seat, exhaust gasket, floor ring | Silicone foam | Die-cut | 0.32 |
| 16 | 18650 cell 3,350 mAh with tabs | Li-ion | Purchased | 3.30 |
| 17 | PCB assembly | FR-4, about 45 components | SMT | 2.80 |
| 18 | Harness, 2 thermistors, thermal cut-off, piezo | - | Purchased | 0.45 |
| 19 | Screws x10 | Stainless thread-forming | Purchased | 0.10 |
| 20 | Assembly and end-of-line test (about 8 min) | - | - | 1.30 |
| 21 | Box, insert, manual, 0.5 m USB-C cable | - | - | 1.70 |
| | **Ex-works total at 1k** | | | **about 25.3** |

Parts only (lines 1 to 19): $22.3. At 10k units: about $20.5 ex-works. Landed (sea freight about $1.6, duty and tariff as applicable): **$28 to 31 at 1k, $23 to 25 at 10k**. Against a $79 price that is a 61 to 70 % gross margin; $69 still clears 55 %.

**Tooling, about $32k:** hub 4.5k, nut 3k, puck base 5.5k, cover 3k, knob cap 2.5k, neck 2.5k, basket draw and pierce 4.5k, mesh and gasket dies 1.3k, glass hole jig and edge tooling 2k (dome form and rim tool are the supplier's), cartridge 1.2k, test fixture 1.5k. No impeller tool, no motor qualification, no balancing rig.

**Custom-tooled parts: nine** (glass with hole, hub, nut, basket, puck base, cover, knob cap, neck, cartridge). About 22 line items, 10 screws.

## 13. Assembly

**Production.** Lid line: fit rim; gasket and hub through the hole from above; gasket and nut from below to a hard stop with a snap detent; twist basket and mesh on. Puck line: blower onto the foam seat in the base (2 screws); knob sub-assembly (PCB with tabbed cell soldered, neck, cap, 3 screws); knob to cover (2 screws); plug the fan and thermistor connectors; cover to base (3 screws from below). End-of-line test: run to Max on a fixture with a reference orifice, check rpm, current and thermistors.

**Hand build.** The same steps with printed parts and heat-set inserts; the nut thread prints well at 2 mm pitch in nylon.

## 14. Prototype plan

**Rev A, functional mule, two weekends, about $330 plus $200 of instruments.** The goal is truth about flow, heat, filtration and noise, not looks.

- Dome: 32 to 34 cm stainless wok lid (about $20), 111 mm hole saw, push-on silicone edge trim as the rim seal. Opaque, but aerodynamically and thermally representative.
- Hub and nut: nylon MJF or SLS from an online print bureau (about $45), or printed in PC / PA-CF at home. Puck shells and knob: ASA or PC on a desktop printer.
- Basket: a 4-inch stainless mini cake tin or bowl, four windows cut with a rotary tool, held by the printed bayonet ring; mesh disc cut from 30-mesh 304 cloth.
- Cartridge: a carbon + "N95-grade" or "HEPA" cabin air filter ($15 to 25). Cut an 88 mm disc across the pleats with a hot knife, wrap the edge in aluminium tape, pot the pleat ends with high-temperature RTV silicone, add a foam flange. One cabin filter gives three or four cartridges.
- Fan: one 75 x 30 mm 12 V PWM blower from DigiKey ($15 to 25). Bench power from a 12 V adapter and a plug-in PWM controller; the V1 blower can be dropped in for comparison.
- Instruments: differential pressure sensor (125 or 500 Pa range), hot-wire anemometer, 4-channel thermocouple logger, two low-cost laser particle sensors, a sound level meter.

| Test | Method | Pass / decision |
|---|---|---|
| A1 system curve | Rim sealed on a plate; dome pressure and blower pressure rise against PWM; flow by traverse of the seam or a reference orifice | Within 20 % of section 5; otherwise re-fit the K values |
| A2 containment | Smoke pencil at rim, spouts, seam, windows at the 3 L/s floor | Inward everywhere; jet attached to the lid |
| A3 heat pick-up | Cast iron at 230 to 260 C, steak and bacon; log exhaust, glass, basket, cartridge face, knob | Fixes the 150 vs 250 W question and the Auto set-point |
| A4 soak | Fan off 20 min on the hot pan | Cartridge intact; knob below 60 C |
| A5 gas | Repeat A3 and A4 on a gas burner with a spouted skillet | Exhaust and knob temperatures; decides Li-ion vs LiFePO4 |
| A6 filtration | Particle sensor in the exhaust against the dome; room PM2.5 at 1 m, lid on against lid off; repeat at cooks 1, 5, 10, 20 | At least 85 % of particles removed at cook 10; otherwise mechanical media |
| A7 noise | dBA at 1 m, three speeds, with and without foam isolation | At most 45 dBA at 4 L/s; otherwise fan upgrade |

**Rev B, looks-like and works-like, weeks 3 to 6, about $500.** Tempered glass samples with the 110 mm hole from the lid supplier (order on day 1; three to five weeks), or a vacuum-formed 3 mm polycarbonate dome as a stand-in; hub in dyed nylon or machined; basket spun or laser-sintered in 316L; knob electronics on a small assembled PCB or on the modules listed in section 9; cell fitted.

## 15. Where I challenge the design basis

1. **Hot-air correction is missing from the pressure budget.** The fan sits in 55 to 95 C air: more volume, less density. It moves the fan duty by roughly a quarter.
2. **7.5 L/s is an expensive number.** In this envelope the velocity-squared losses (make-up path and intake) alone are 86 Pa at 7.5 L/s and the total is 215 Pa clean. Its only stated use, catching part of the plume with the lid tilted, is speculative. I would cap the requirement at about 5 L/s until a test shows more is useful.
3. **Normal flow should be a thermostat, not a number.** Containment and moisture are satisfied at 3 L/s; temperature is what asks for more, and it varies with the pan, the food and the stove.
4. **Electret media, oil and heat do not mix well.** Any low-pressure-drop fine layer relies on charge; cooking fume is oil at 60 to 95 C. Only testing over 20 cooks will show whether the oil-rated grade holds.

## 16. Risks

1. The catalog blower is at its limit: 4.9 L/s maximum clean, 4.4 L/s loaded, 44 to 46 dBA at 4 L/s. If cooking tests demand 5 L/s or more, the fan has to change.
2. Fine-layer efficiency decay under oil and heat; polypropylene softening in a heat soak.
3. Cell temperature in the flue plume of a gas burner.
4. Exhaust above the blower's 70 C rating during hard sears, worst on gas with a spouted skillet (90 to 100 C possible).
5. A 110 mm hole in a 300 mm tempered dome (37 % of the diameter) needs the supplier's sign-off, a thermal-shock test, and a seat cone that tolerates slumping variation.
6. All fan, media and blower-power figures are recalled or estimated; a 20 % error in the cartridge resistance moves the normal operating point by about 150 rpm, and a 20 % shortfall in the blower curve by about 500 rpm.
7. Structure-borne noise through the glass; recirculation of the rear exhaust into the make-up seam; condensation inside a cold blower in the first minute (exhaust dew point 44 to 52 C), which calls for a coated or IP-rated blower variant.
8. In-force US 12,185,869 B2 (lid with internal fan, vent and power source) needs an attorney's read before publication, as for every concept.

## 17. Honest weaknesses

- **No real boost.** Max is 4.9 L/s, not 7.5.
- **Not the quietest option.** About 44 dBA at 4 L/s meets the 45 dBA target with no margin and misses it by about 1 dB at end of filter life.
- **Inefficient fan.** About 5 W in normal, so 7 to 8 cooks per charge instead of 10 or more.
- **Tall.** 70 mm above the glass, 5 to 10 mm more than a concept with a slim custom fan.
- **Heavy.** About 1.1 kg, because the dome is glass.
- **Directional.** The exhaust leaves one side; the user has to point it away.
- **Consumable life is ordinary.** About 25 cooks per cartridge, and the fine layer is not heat-proof.
- **The cartridge has to be lifted out before the dishwasher**, one more motion than a design where it leaves with the puck.

## 18. Why it still wins on its lens

- Nothing in it needs development: every functional element is either a catalog part or a shape.
- Nine tools, about $32k, no fan programme. A custom-wheel concept adds an impeller tool, a motor supplier, balancing and acoustic tuning before the first unit runs.
- The founder can build and measure it this month from DigiKey, Amazon and one print order, and the measurements (heat pick-up, needed flow, media decay) are exactly the unknowns every other concept also depends on.
- The lid and the puck meet at one flat face and three lugs. A quieter fan, a bigger cell or a mechanical cartridge can replace today's choice later without retooling the lid.
