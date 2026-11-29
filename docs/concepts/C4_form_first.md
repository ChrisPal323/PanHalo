# C4 - "PanHalo Lens": form first, engineering fitted inside

Concept shoot-out entry, lens **C4_form_first**. Date: 23 November 2026.
Catalog facts are recalled and tagged *(approx.)*. Pressure figures reuse the 1-D model's Variant B element losses (analysis/model/README.md section 12), rescaled for C4's media area, and swap in C4's own carbon ring (Ergun equation) and slot geometry. The arithmetic script is in the scratchpad and is reproduced in section 6. Nothing here has been measured.

---

## 1. Verdict

The object is **one smooth, low lens on a clear dome**. It has no knob tier, no visible grille, no handle arm, and one button: the cap. Three ideas make that form possible:

1. **Wider, not taller: the carbon wraps the fan.** The consumable is one "top-hat" cartridge. A round pleated E11 disc sits in the dome's throat, and a 10 mm carbon ring stands on it. The ring surrounds the scroll-less fan wheel, so the wheel blows radially through the carbon. That puts the stage the competitors stack on top beside the fan instead. It also gives 37 g of carbon with about 14 ms contact time (competitors: 3-6 ms), and it puts a porous liner around the wheel for noise.
2. **The battery lives in the coldest place: the make-up air ring.** Three 18350 cells and an arc-shaped PCB sit in a sealed "power ring" at the base of the lens. All the incoming room air flows under the ring on its way down to the air-wash. This removes the knob or handle that holds the cells in every other concept.
3. **The dome is one moulded part.** The dome is light-amber polysulfone (PSU), 2.5 mm, with the central collar and bayonet moulded in and a diaphragm gate at the hole. There is no throat, no lock nut and no glass-hole gasket. It weighs 227 g against 516 g for 3 mm tempered glass.

**Numbers (est.):**
- Size: 56 mm above the hole and 38 mm below it, with a Ø178 mm lens.
- Total mass: about 790 g (Oilvent 920 g).
- Flow: 3 / 5 / 6.8 L/s at about 89 / 159 / 267 Pa. These are low / normal / boost; boost falls short of the 7.5 L/s target.
- Fan: a custom 80 mm backward-curved wheel at about 3,800 / 5,100 / 6,300 rpm.
- Noise: about 36 / 43 / 48 dBA at 1 m installed. This assumes an unverified installation and carbon-wrap credit; the bare fan is 42 / 49 / 54.
- Runtime: about 2.5 h at normal, or about 12 cooks.
- Cost: about $34 ex-works at 1k units and about $26 at 10k, plus about $100k of tooling.

C4 is the best-looking, lightest and quietest-per-pascal of the concepts. It is also the most expensive, and it needs an $89 MSRP.

## 2. The object (what the user sees and touches)

```
           cap = button (anodised Al, Ø64)      halo light line (opal ring under cap)
                 ____________                   /
     _______----'            '----_______     /       upper lens: PBT, matte "graphite",
    /              exhaust shadow line    \ <-        spherical R386 (echoes dome R218)
   |=======================================|  <- 4 mm shadow gap = EXHAUST (360 deg, out + 10 deg up)
   |        lower band (power ring)        |
    \______________________________________/  <- foot "float" gap = MAKE-UP AIR IN (4.8 mm)
  ~~~~~~~~~~~~~~~~ clear amber PSU dome, Ø300, rise 60 ~~~~~~~~~~~~~~~~~
```

- **Silhouette.** One revolve: lens Ø178 × 44 mm, plus a Ø64 × 9 mm cap on a recessed Ø52 neck. There are only two dark lines, the exhaust gap and the foot gap, and both are shadow gaps rather than grilles. The lens reads as a stone lying on the glass, not as a stack.
- **Lift.** Grip the cap with one hand. The recessed neck gives a 6 mm fingertip undercut, like a classic lid knob. The module mass (310 g) sits on the axis, so the lid hangs level.
- **One control.** Press the whole cap: Auto, then Boost; a long press turns it off.
  - The halo line under the cap shows the state: soft white for Auto, bright for Boost, amber for filter due or charging, a red pulse for too hot.
  - **Canopy boost:** an accelerometer senses the lid being tilted more than 20 degrees and goes to full flow by itself.
- **Hidden.** USB-C sits under the lower band at the back, out of sight from above.
- **CMF.**
  - Dome: light-amber clear PSU.
  - Lens: PBT in matte warm graphite, with a fine VDI-30 texture.
  - Cap: bead-blasted anodised aluminium, the one cold-feeling premium touch point.
  - Halo: opal PC light-guide ring.
  - Rim: grey silicone.
  - Basket: brushed 304 stainless.

## 3. Architecture and air paths

**Lid (dishwasher-safe), 3 parts:**
- PSU dome with a moulded collar (ID 125, r 62.5-64.5) carrying 3 bayonet slots top and bottom.
- Press-on stepped silicone rim (26/28/30 cm pans).
- Stainless basket that twists into the collar from below. It is a top-hat cup: its upper wall is the cartridge well, an outward flange is the floor of the air-wash slot, the perforated band takes fumes in, and the solid tray is the radiation shield and drip catch. A 30-mesh disc lies on a ledge.

**Cartridge (consumable), 1 part:**
- Round mini-pleat E11 glass-fibre pack: Ø112 frame, Ø104 media face, 28 mm pleat depth, 2.5 mm pitch, about 1,900 cm2 of media.
- Integral PP cage ring on top holding a 10 mm annulus of 6x12 coconut carbon (r 46-56, 24 mm tall, 37 g), with a foam flange gasket.
- A fold-flat fabric pull loop.

**Module (twist-off, never washed, IPX4 wipe-clean):**
- Upper lens.
- Inner fan deck carrying the 80 × 16 mm backward-curved wheel on an outer-rotor BLDC.
- Sealed power ring: 3 × 18350 cells at 120 degrees, an arc PCB, NTCs and USB-C.
- Cap, button and halo.

**Make-up (clean, cold).** Room air enters the 4.8 mm foot gap (r 89, 27 cm2), then:
1. flows inward under the power ring, cooling its floor;
2. drops down the 5.5 mm collar annulus (r 57-62.5, 20.6 cm2);
3. turns out between the collar lip and the basket flange;
4. leaves at r 74 as a 6.3 mm radial wall jet (29 cm2) hugging the dome's underside;
5. descends at the rim and sweeps inward across the pan.

Because the rim seals, about 85-90 % of the make-up air takes this air-wash route.

**Fume (dirty, hot).** Dome air enters:
1. the basket band (z -24 to -36);
2. the mesh, where coarse droplets drain to the tray;
3. the E11 pleat disc (bottom to top);
4. the 8 mm eye plenum and bell mouth;
5. the wheel. The wheel then throws the air radially through the carbon ring into the plenum above the power ring, and out of the 360-degree equator shadow gap (r 89, 4 mm, 22 cm2), angled 10 degrees upward.

The hand is on the cap, 55 mm inboard and 20 mm above the gap, outside the exhaust cone.

**Why no crossings.** The make-up air travels *under* the module along the glass, and the exhaust leaves *above* it. The two streams never cross, so no ribbed ports or ducts are needed.

**Fan-off chimney.** A 0.3 mm silicone **check-skirt** on the basket flange edge acts as a one-way valve. The downward make-up flow opens it at about 1-2 Pa; when the flow stops it falls shut. Without it, a lid left on a hot pan with the fan off would vent unfiltered fumes up the annulus and heat the power ring. Firmware also runs an automatic **cool-down** at low speed (1.5 W) until the plenum is below 45 C, for at most 20 minutes.

### Half-section (right half; schematic, about 1 char = 2.5 mm radial)

```
 z mm  CL
 +56   |__________                           cap Ø64 (Al), button under
 +47   |__   ____ \__ halo neck Ø52 (opal ring)
 +44   |  \_/      '--------.___                upper lens PBT, R386
       |  wheel/motor deck       '----.___
 +35   |..motor..|          plenum        '---.  _
 +32   |  ______ | [carbon]  (exhaust, ~61C)   |=|==> EXHAUST 4 mm gap, r89, z30-34
 +30   | |wheel Ø80|[ring  ]_____________________|
       | |  BC   | |r46-56| [18350] [arc PCB]    |   POWER RING (sealed), r65-89
 +14   | |_______| |      | (cells 120 deg apart)|   cooled from below
 +8    |  bell/eye  |______|_____________________|
 +6    |==cartridge flange=|   make-up  <=========  <== MAKE-UP IN (foot gap 4.8 mm, r89)
  0    |   E11 pleat pack  |..v..|collar|~~~~~~~ PSU dome 2.5 mm ~~~~~~~~~~~~~
       |   Ø104 x 28       |  v  |      |\_________
 -8    |                   |  v__|______|   air-wash wall jet ===>  (r74, 6.3 mm)
 -12   |                   |__flange______check-skirt
 -22   |___________________|
 -23   |====30-mesh disc===|
 -24   |  <<< perforated band (fumes in) <<<
 -36   |                   |
 -38   |___solid tray______|   radiation shield + drip catch
```

## 4. Dimensioned revolve profile (outer silhouette)

Here z = 0 is the dome's top surface at the hole edge (r 64). The dome is a sphere of R 217.5 mm, so at radius r its top surface sits at z = -(r² - 64²)/435: -1.8 at r 70, -5.3 at r 80, -8.8 at r 89, and -50.4 at the rim (r 150).

| point | r mm | z mm | feature |
|---|---|---|---|
| A | 89.0 | -4.0 | foot lip (R1.5 edge); 4.8 mm above the dome = make-up gap |
| B | 90.0 | +15 | lower band, barrel side (R300 convex), widest point Ø180 |
| C | 89.0 | +30 | top of the lower band |
| D | 83.0 | +30 to +34 | exhaust gap, 6 mm deep shadow recess, lit edge-on by nothing (stays black) |
| E | 89.0 | +34.5 | upper lens edge, R6 fillet |
| F | 60 / 34 | +40.7 / +44.0 | upper lens: sphere R386, centre at z +45.5 |
| G | 26.0 | +44 to +47 | recessed neck (halo light-guide ring, 3 mm tall) |
| H | 32.0 | +47 to +53 | cap side, R4 top fillet |
| I | 0 | +56.0 | cap crown, sphere R120 |
| J | 74 / 57 | -12 | basket flange outer / inner |
| K | 57.0 | -12 to -38 | basket wall; band perforated from -24 to -36 (2 mm holes, 45 % open) |
| L | 0-57 | -38 | solid tray, R4 corner |

## 5. Stack-up (z = 0 at dome top surface at the hole)

| element | radial extent mm | z range mm | material | note |
|---|---|---|---|---|
| Cap / button | r 0-32 | +47 to +56 | anodised Al 0.8 over PBT carrier | 1.5 mm travel, centre dome switch; air gap below |
| Halo ring | r 24-26 | +44 to +47 | opal PC light guide | 6 LEDs on a mini-flex |
| Upper lens shell | r 0-89 | +34.5 to +46 | PBT 1.8 mm + 3 mm air-gap liner | outside < 50 C at normal (est.) |
| Motor (outer rotor Ø28) | r 0-14 | +20 to +35 | - | inside the wheel hub; 125 C grease, no electronics |
| Fan wheel BC Ø80, 7 blades | r 0-40 | +14 to +30 | PPS-GF30 (proto: high-temp SLA) | eye Ø56, 6 mm discharge gap to carbon |
| Carbon ring (cartridge) | r 46-56 (cage r 45.3-56.8) | +8 to +32 | 6x12 coconut AC, 37 g, PP cage + scrim | radial outward flow |
| Exhaust plenum | r 57-89 | +7.5 to +35 | - | above and inside the power ring |
| Exhaust gap | r 83-89 | +30 to +34 | - | 22.4 cm2 (>= 12) |
| Power ring (sealed) | r 65-89 (inside r 66.5-87.5) | +7 to +29 | PBT-GF15, 2 shells, ultrasonic weld | 3 × 18350 + arc PCB 19 × 70 mm |
| Cartridge flange + gasket | r 46-57 | +6 to +8 | PP + PE foam | the only safety seal (squeezed by the module bayonet) |
| Eye plenum / bell mouth | r 0-30 | +6 to +14 | moulded in fan deck | |
| Make-up passage under the ring | r 65-89 | dome surface to +7 (7-16 mm) | - | foot gap 27 cm2 (>= 18) |
| Collar (moulded in dome) | r 62.5-64.5 | +0.5 to -8 | PSU | bayonets top (module) and bottom (basket) |
| Make-up annulus | r 57-62.5 | 0 to -8 | - | 20.6 cm2 |
| E11 pleat pack | r 0-56 (media Ø104) | -22 to +6 | glass-fibre E11, PU-potted, PP band | 28 deep × 2.5 pitch = 1,903 cm2 |
| Basket flange / air-wash floor | r 57-74 | -12 | 304, 0.4 mm | slot to dome underside 4-6.3 mm |
| Check-skirt | r 72-77 | -12 to -10 | silicone 0.3 mm | one-way flap |
| Mesh disc | r 0-56 | -23 | 304 30-mesh | |
| Basket band + tray | r 57 | -24 to -38 | 304, 0.4 mm | tray clears the pan rim plane by 20 mm at the centre |
| Dome | r 64-150 | 0 to -50.4 (top surface) | PSU 2.5 mm, light amber | rise 60, R217.5 |

**Fit checks:**
- **Cells.** The 18350 (Ø18.3 × 35) lies on a tangential chord at r 76; with a sagitta of 2.0 mm it spans r 66.9-86.9 inside an interior of r 66.5-87.5. Height is 18.3 inside 19 mm.
- **PCB.** The brief's 30 × 45 board does not fit; it is replaced by a 19 × 70 mm arc board (13.3 cm2, about the same area).
- **Wheel and plenum.** The wheel (r 40) and carbon (r 46-56) leave 6 mm for discharge. The 8 mm radial passage between the carbon and the ring's inner wall carries 5.6 L/s at 0.4 m/s. Everything fits.

## 6. Arithmetic

**Media and carbon.**
- Pleat area: π·52²·(2·28/2.5) = 1,903 cm2.
- Media velocity at 3 / 5 / 7.5 L/s (hot gas 3.5 / 5.6 / 8.2 L/s at 75 / 61 / 53 C): 1.8 / 2.9 / 4.3 cm/s, which is in E11's efficient regime.
- Carbon ring log-mean face: 77 cm2. Superficial velocity: 0.45 / 0.72 / 1.06 m/s.
- Empty-bed contact time: 22 / 14 / 9 ms.
- Ergun for d = 2.4 mm, ε = 0.42, L = 10 mm: 23 / 49 / 94 Pa.

**Pressure budget (Pa, clean, cooking state):**

| element | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| Make-up path (foot gap, under ring, annulus, turn, wall-jet slot) | 2.9 | 8.4 | 19.3 |
| Basket band + turn | 0.7 | 1.7 | 3.8 |
| 30-mesh disc | 1.7 | 3.0 | 5.3 |
| E11 media (1,903 cm2) | 48 | 74 | 105 |
| Pleat channels | 9 | 14 | 19 |
| Eye plenum + bell mouth | 1.5 | 4.0 | 8.7 |
| Carbon ring (6x12, 10 mm, 77 cm2) | 23 | 49 | 94 |
| Exhaust gap (22 cm2; 1.6 / 2.6 / 3.8 m/s) | 2.0 | 5.3 | 11.7 |
| **Total, clean** | **89** | **159** | **267** |
| Total, grease-loaded pleats (media x 2) | 146 | 247 | 391 |

**Fan.** The wheel is a custom 80 mm backward-curved scroll-less design (the K04 target wheel); the model's Variant B duty of 154 Pa at 5 L/s is within 3 % of C4's.

| mode | flow | speed | tip speed | electrical | note |
|---|---|---|---|---|---|
| Low | 3.0 L/s | about 3,800 rpm | 15.9 m/s | 1.5 W | |
| Normal | 5.0 L/s | about 5,100 rpm | 21.4 m/s | 3.5 W | ψ = 159/(1.05 · 21.4²) = 0.33, plausible for BC |
| Boost | about 6.8 L/s | 6,300 rpm cap | 26.4 m/s | about 7 W | |

With grease-loaded pleats, normal mode falls to about 4.1 L/s at the speed cap. The firmware tracks speed against its stored clean curve and lights the amber "filter due" ring when the clean-equivalent flow drops below 4.3 L/s.

**Containment and moisture** (model, sealed rim):
- Dome under-pressure: about 5.7 / 15 / 34 Pa against a 0.2 Pa stack head.
- At 0.3 g/s of evaporation: dew point 53 / 45 / 39 C, against a glass temperature of 86-93 C and an exhaust of 53-75 C. There is no rain-back and no fogging.
- Steam-burst capacity: 3.3 g/s at normal.

**Noise** (dBA at 1 m):
- Bare fan, model duty law: 42 / 49 / 54.
- K04 installation credit (contained inlet, lined exhaust): about -6.
- C4's carbon ring, a 10 mm granular annulus that blocks the line of sight from the blades to the exhaust: an estimated -1 to -3 at blade-pass and broadband above 1 kHz. This is unverified.
- **Estimate: 36 / 43 / 48 dBA** (band -5 / +7).

**Runtime.** 3 × 18350 at about 1,100 mAh *(approx.)* in 1S3P gives 11.9 Wh. With 85 % usable and 88 % conversion: 355 / 148 / 75 min at 1.5 / 3.6 / 7.1 W, which is about 12 twelve-minute cooks at normal. Charging is 1.5 A over USB-C, about 3 h.

## 7. Thermal strategy

**Steady state** (model, 230 C pan, electric or induction): gas 61 C, glass 86 C, tray 84 C at 5 L/s. At 3 L/s on a 260 C pan the glass reaches 110 C.
- PSU has an HDT of about 174 C and runs continuously at about 150 C *(approx.)*.
- The silicone rim, PP cartridge (exhaust at most 75 C on electric) and PBT are all comfortable.

**Battery.** The power ring sits in the make-up stream.
- Its floor is swept at about 1.7-2.2 m/s by room air, giving about 0.16 W/K to the cool side. It reaches the 61 C plenum only through a ceiling with an air gap (about 0.03 W/K).
- Estimated cell temperature: 37 C at normal on electric. On gas, with 45 C make-up air and a 90 C plenum, it is about 52 C, under the 60 C discharge limit.
- Firmware:
  - above 50 C: force Boost (more flow, cooler exhaust);
  - above 58 C: amber and red warning, fan kept running;
  - charging blocked above 45 C.

**Heat soak** (lid left on a hot pan, fan stopped by the user or a flat battery):
- The check-skirt closes the annulus, so the chimney flow (about 0.2 L/s) goes through the filters.
- Firmware runs the cool-down at low speed (about 0.5 Wh). The module refuses to switch fully off while the plenum is above 45 C, unless the user holds the cap for 3 s, and then it shows a red pulse.
- The motor contains only windings and bearings, with 125 C grease and class-F wire, and its driver sits in the power ring. The fan is therefore not a 70 C-rated catalog part.

**Gas stoves.**
- The rim seals and does not breathe, and the make-up air is taken 60 mm inboard of the rim.
- Risk: PSU under direct flame lick if the burner is wider than the pan. The rim's silicone skirt covers the outer 15 mm, PSU is inherently UL94 V-0 and does not drip, and the manual says pan >= burner. A tempered-glass dome is offered as a fallback SKU.

**Radiation.** The solid stainless tray shields the cartridge from the 98 W pan radiation; it reaches about 84 C. Fan-off soak brings the tray to about 155 C, which is acceptable for steel and keeps the E11 pack under 100 C because of the 15 mm air layer.

## 8. Power electronics

**Production: one 4-layer arc PCB, 19 × 70 mm, in the power ring.**
- MCU: Cortex-M0+ class, about $0.4.
- Motor drive: sensorless FOC 3-phase driver for a 7.4 V motor *(TI MCF8316A class, approx.)*. It is fed by a 1S-to-7.4 V synchronous boost converter, about 92 %.
- Charging: 1S charger with power-path and NTC input *(BQ25xxx class, approx.)*; USB-C sink with 5.1 kΩ CC resistors.
- Cell protection IC plus dual MOSFET.
- LIS2DH12 accelerometer for tilt and lift detection.
- 3 NTCs: cell, plenum, power-ring floor.
- 6 LEDs on a mini-flex to the halo; one dome switch under the cap.
- Wiring to the cap: a 4-wire PTFE ribbon up the fan deck.

**Cells.** Three 18350 cells, 1S3P, from one production lot, spot-welded into an arc pack. Pack and product are tested to IEC 62133-2 and UN38.3.

**Prototype (founder).**
- Off-the-shelf boards: Seeed XIAO ESP32-C3, a 1S USB-C charger/protection board with NTC, LIS3DH breakout, 8-LED WS2812 ring (Ø about 50 mm), tact switch, 3 × 10 k NTC.
- Motor and drive: a 1S-2S "2206-class" quad BLDC motor with a BLHeli_32 ESC set to 48 kHz PWM.
- Power: 1S3P 18350 pack bought pre-welded, or 1 × 18650 outboard on the bench.
- About 35 solder joints, no SMD work.

## 9. Mass budget (g, est.)

| part | g |
|---|---|
| PSU dome with collar (183 cm3 × 1.24 g/cm3) | 227 |
| Silicone rim | 60 |
| Basket 304 0.4 mm (after perforation) | 93 |
| Mesh disc + check-skirt | 12 |
| Cartridge (media 16, frame/potting 20, carbon 37, cage 12) | 85 |
| Upper lens + liner | 97 |
| Power ring shells | 50 |
| Cells 3 × 18350 | 69 |
| Fan wheel + motor + deck | 45 |
| PCB, flex, wires, LEDs, light guide | 20 |
| Cap, switch, seals, screws | 32 |
| **Total** | **~790** |

The module alone is 313 g. A glass-dome SKU would be about 1,140 g.

## 10. Part list and cost (ex-works, 1k units, est.)

| part | material / process | $ |
|---|---|---|
| Dome + collar | PSU, injection moulded, diaphragm gate at the hole | 5.0 |
| Stepped rim | LSR / compression silicone | 1.2 |
| Basket | 304 deep-drawn + pierced band + flange, electropolished | 3.0 |
| Mesh disc + check-skirt | 304 30-mesh rimmed; silicone die-cut | 0.8 |
| Cartridge | E11 mini-pleat, PU pot, PP frame + cage, 37 g 6x12 coconut AC, gasket, pull loop | 2.8 |
| Upper lens + liner | PBT textured, 2 tools | 1.6 |
| Power ring | PBT-GF15, 2 shells, ultrasonic weld | 1.4 |
| Cap + light guide | anodised Al deep-draw + PBT carrier; PC opal ring | 1.2 |
| Fan | PPS-GF wheel + custom outer-rotor BLDC (125 C) | 3.0 |
| PCBA | 4-layer arc board, about 60 parts | 5.5 |
| Cells | 3 × 18350, IEC 62133 | 5.4 |
| Misc. | wiring, flex, seals, screws, inserts | 1.0 |
| Assembly + EOL test | flow, leak, rpm curve stored | 3.0 |
| Packaging | rigid premium box | 2.0 |
| **Total** | | **~$34** |

At 10k units: about $26. A spare cartridge costs about $2.8 to make and would retail at $12-15 for a 2-pack.

Tooling is about $100k: dome $45k, cosmetic and structural moulds $35k, basket dies $8k, wheel $6k, motor $5k. Landed freight and duty add about $2.5.

## 11. Assembly order (production)

1. Dome: mould, degate the diaphragm, inspect the hole, press on the rim.
2. Basket: draw, pierce, flange, electropolish; snap the check-skirt on; drop in the mesh.
3. Power ring: weld the cell pack into the lower shell, place the PCBA, route the motor and cap leads through grommets, ultrasonic-weld the lid, run the leak test.
4. Fan deck: press the motor in, balance the wheel to G6.3 and fit it, screw the deck to the power ring (3 screws).
5. Upper lens: snap and screw it on, route the halo flex, fit the cap.
6. EOL: clip the module onto a master dome with a reference cartridge and store the clean rpm-power-flow curve.
7. Pack: dome, basket and cartridge go in the box separately.

The user assembles it by inserting the cartridge and twisting the module on.

## 12. Cleaning and UX

- **After a cook.** Lift by the cap, then twist the lens 30 degrees and lift it off; the cartridge stays in the throat. Pull the cartridge by its loop and set it on a counter. Twist the basket out from below. Dome, basket and mesh go in the dishwasher. The PSU dome has no glass-hole gasket to trap grease.
- **Module.** It is never washed: it sees only clean air and the room. Wipe it with a damp cloth (IPX4).
- **Filter swap.** Same three-step motion. The cartridge is one piece with the carbon ring included, and it drops in pointing either way: the foam flange is symmetric and the module bayonet clamps it.
- **Filter-due indication.** Amber halo, based on measured flow-loss rather than a timer. The expected interval is 30-60 searing cooks, which needs validation.
- **Charging.** USB-C at the back, under the band. The halo shows amber while charging and white when full.

## 13. Prototype plan (founder, about 6-8 weeks, about $900)

1. **Dome.** Outsource a vacuum-formed 3 mm PC (or PSU) dome over an MDF or printed buck. Route the Ø129 hole. Bond an SLS PA12 collar (with bayonets) using high-temp RTV. PC is good to about 120 C for tests.
2. **Basket.** Send SendCutSend a laser-cut 0.5 mm 304 perforated band and flange. Roll the band, rivet it, and spin or buy a Ø114 stainless dish for the tray.
3. **Cartridge.** Hand-pleat an E11 media roll at 2.5 mm pitch over a printed comb jig, pot it with RTV in an SLS ring, then print a PA-CF cage and fill it with 6x12 aquarium coconut carbon.
4. **Fan.** High-temp SLA 80 mm BC wheel on a 2206-class motor. Build a plan-B mule with a Delta BFB1012VH *(approx.)* blower to validate the filters first.
5. **Lens and power ring.** MJF PA12, dyed black.
6. **Electronics.** As in section 8.
7. **Bench.**
   - Hot plate and pan.
   - Inclined manometer across each element.
   - Flow via a calibrated orifice.
   - PMS5003 PM sensors up- and downstream.
   - SGP40 VOC as a proxy, plus a bacon odor panel.
   - Thermocouples on the cells, plenum and tray.
   - Phone SPL meter at 1 m.
   - Gas-stove and heat-soak tests.

**Gate:** 5 L/s at 160 Pa or less, 45 dBA or less, cells 50 C or less on gas, and more than 90 % PM2.5 single-pass.

## 14. Weaknesses, risks and why it wins

**Honest weaknesses.**
- **Size.** The Ø178 lens covers 35 % of the dome's plan area (lead concept: about 16 %) and hides the pan centre.
- **Cost and tooling.** At about $34 per unit at 1k and about $100k of tooling, it is the costliest concept and needs an $89 MSRP.
- **Boost flow.** Boost tops out near 6.8 L/s, short of the 7.5 L/s target.
- **Unproven parts.** It depends on a custom wheel and motor for production.
- **Cells.** Three small cells (18350) are less common than one 18650 and cost more.
- **PSU dome.** It is slightly amber, scratches more easily than glass, and is vulnerable to flame-lick on oversized burners.
- **Recirculation.** Some warm filtered exhaust, an estimated 10-20 %, re-enters the foot gap 35 mm below. It is harmless to containment but raises internal temperatures by about 3-5 K.
- **Filter swap takes two steps** (module, then cartridge), not one.

**Top risks.**
1. Tooling a 300 mm PSU dome: optical clarity, residual stress, and environmental stress cracking with hot oils and dishwasher detergents. Validate with Cambro-style PSU food-pan precedent *(approx.)* and an ESC soak test.
2. The custom BC wheel may miss the 159 Pa / 5 L/s point at 5,100 rpm or exceed 45 dBA.
3. The carbon ring's dP and single-pass VOC uptake at 14 ms are unmeasured. If it falls short, switch to 5x10 carbon at 12 mm.
4. Cell temperature on gas and during heat soak.
5. Check-skirt flutter noise or sticking from grease. It is dishwasher-cleaned, and firmware cool-down is the fallback.
6. Cartridge flange seal bypass.

**Why it wins.**
- It is the only concept whose shape is one object: no knob tier, no arm, no grille. The wide, low form is used for function rather than decoration.
- Carbon around the fan gives twice the carbon at 3-5 times the contact time with no added height, and acts as an acoustic liner.
- The battery sits in the coolest air stream.
- The one-part moulded dome removes the throat, nut and gaskets, and the whole lid comes to about 790 g.
- One button, a halo light, automatic canopy boost on tilt, and filter-due based on measured flow give the "it just works" behaviour the founder asked for.
