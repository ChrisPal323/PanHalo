# C3 - "PanHalo Hush": the quietest, best-filtering lid

Concept shoot-out entry, lens **C3_quiet_performance**. Date: 23 November 2026.
Catalog facts are recalled and tagged *(approx.)*. Pressure, thermal, noise and runtime numbers come from the project's 1-D model (`analysis/model/panhalo_model.py`), run on the C3 geometry with the script described in section 15. Nothing has been measured yet.

---

## 1. Verdict

Keep the sealed glass dome, the single centre hole, the top-fed coaxial make-up air and the washable stainless grease basket. Then make three changes that the noise and filtration targets demand:

1. **Fan.** Use one **100 mm scroll-less backward-curved wheel turning slowly** (2,700 / 3,500 / 4,450 rpm, tip speed 14 / 18 / 23 m/s) instead of a 75 mm scroll blower or an 80 mm wheel at 5,000 rpm. The wheel throws air straight outward into a ring of carbon. There is no volute, no tongue and no jet.
2. **Carbon.** Wrap the carbon around the fan as an **annular radial-flow bed**: **72 g of 6x12 coconut-shell granules, 10 mm thick, 36 mm tall**, with 138 to 161 cm2 of face. Face velocity is 0.4 m/s and empty-bed contact time is **26 ms at normal** (40 ms at low). That is 5 to 8 times the 3 to 6 ms the whole category uses, and the pressure loss is only 28 Pa. The ring is also the fan's diffuser and its discharge silencer.
3. **Particles.** Make the particulate stage a **deep-pleated mechanical E10 glass-fibre disc** (0.143 m2, 40 mm pleats) with no carbon in the pleats. The media runs at 4 cm/s, it is unaffected by oil and heat, and it costs 79 Pa.

The result meets the full design basis of **3 / 5 / 7.5 L/s at 74 / 126 / 201 Pa**. The fan draws **1.2 / 2.9 / 6.3 W** at the fan, and the bare fan is estimated at **41 / 47 / 52 dBA at 1 m**. Installed, that becomes about **36 / 42 / 47 dBA**: the inlet noise is enclosed by the dome and the discharge passes through the carbon and the grille. The 40 dBA lens target is met in Low and in a "Quiet" 4 L/s setting (about 39 dBA). It is **not** met at 5 L/s on current estimates, and section 9 says what would close the gap.

The cost of this lens is plain. The module is **148 mm across and 70 mm tall above the glass**, the lid weighs **about 1.2 kg** (the glass alone is 570 g), the ex-works BOM is **about $36 at 1,000 units**, and the product suits a **$99 MSRP** with $69 / $79 launch tiers.

## 2. What C3 keeps, changes and kills (against the lead's provisional concept)

| Provisional feature | C3 | Why |
|---|---|---|
| Clear dome, one centre hole, sealing silicone stepped rim | **Keep**; hole 110 mm, 60 mm rise | A sealed dome is the physics advantage; the 110 mm hole gives a 14 cm2 make-up annulus |
| Make-up air from above, coaxial annulus, radial air-wash under the glass | **Keep** | Needed for gas hobs (rim stays sealed) and for a clear, cool glass |
| Stainless basket with solid tray, perforated band, mesh | **Keep** (drawn 304 cup, 2 x 30-mesh sleeve) | Radiation shield, drip catch, grease pre-stage; dishwasher-safe |
| Combi cartridge (carbon inside the pleats) | **Split** into a plain E10 pleat disc and a separate carbon ring | The model shows carbon in the pleats forces coarse pleats and is the main reason the provisional cartridge "cannot be driven" (about 280 Pa); a separate deep bed gives 4x the carbon at a third of the loss |
| 75-85 mm fan at about 5,000 rpm, 360-degree exhaust slot | **Replace** with a 100 mm wheel at 3,500 rpm, discharging through the carbon ring and a 360-degree micro-perforated grille | Lower tip speed; exhaust velocity about 1 m/s instead of 3 to 5 m/s; no slot whistle |
| 66-76 mm knob holding an 18650 | **Replace** with a flat 1S pouch cell in the top cap; the cap is the grip | Saves about 25 mm of height compared with a knob on top of a 52 mm-tall fan and carbon stack |
| Halo light ring | **Keep** as a 44 mm ring around a centre button; it is also the cooling-air inlet for the electronics bay | One part does three jobs |

## 3. Architecture

**Lid (permanent, dishwasher-safe).** A 300 mm tempered soda-lime glass dome, 3.2 mm thick, with a 60 mm rise and a 110 mm centre hole cut before tempering, plus a stepped silicone rim for 26 / 28 / 30 cm pans. A black PPS-GF40 hub is clamped in the hole between two silicone gaskets by a PPS nut. The hub has an outer sleeve, six ribs and an inner sleeve, the "well". The 4.5 mm gap between the two sleeves is the make-up duct. The nut's 66 mm outer flange forms the roof of the air-wash slot.

**Basket (washable, quarter-turn from below).** A deep-drawn 304 cup, 100 mm across and 24 mm deep. Its top flange (R48 to R66) is the floor of the 4 mm air-wash slot. Its side wall is a band pierced to 50 % open with 3 mm holes, lined with a two-layer 30-mesh stainless sleeve. Its solid bottom is the radiation shield and grease tray.

**Particulate cartridge (consumable 1, about every 30 cooks).** A round deep mini-pleat pack of mechanical E10 glass-fibre media: 84 mm active face, 40 mm pleats at 2.8 mm pitch, 30 pleats, **0.143 m2 net**. It has a PBT band frame, polyamide hot-melt bead spacers and a foam flange gasket, and hangs in the well by its flange with a pull tab. The pleats run vertically, so liquid grease drains to the lower tips and drips into the tray.

**Module (never washed; lifts off the lid by a 20-degree twist).** A 148 mm x 70 mm matte-black PBT body containing, from the bottom up:

- **Floor ring.** Carries the lip seal onto the well and the bayonet lugs.
- **Deck with moulded bell-mouth.** The stationary inlet ring, 62 mm eye.
- **Fan wheel.** 100 mm, 7 blades with uneven spacing, 11 mm exit width. An outer-rotor BLDC motor sits inside the wheel hub, and the back plate carries back vanes.
- **Carbon cassette (consumable 2, about every 100 cooks).** R60 to R72, 38 mm tall. It slides out downward once the floor ring is unlatched.
- **Exhaust grille.** A 360-degree micro-perforated skirt (R72 to R74, 30 % open, 0.8 mm holes) backed with a polyester acoustic nonwoven that also catches carbon fines.
- **Bulkhead.** Motor mount on silicone grommets.
- **Ventilated gap.**
- **Electronics tray.** 1S 3,000 mAh pouch cell, PCB, accelerometer, three NTCs.
- **Top cap.** Soft-touch grip band, halo light guide, centre button, USB-C in the lower shadow gap.

### Air paths

- **Fumes.** Pan, then dome (at -2.6 / -7.5 / -17 Pa), then sideways through the basket band and mesh (U-turn: coarse droplets thrown out onto the tray). Up through the E10 pleat disc, which straddles the glass plane, into the suction plenum and the bell-mouth eye. The wheel throws the air radially across a 10 mm vaneless gap, through the 10 mm carbon ring, and out of the 360-degree grille at about 1 m/s.
- **Make-up (room air, about 70 % of the inflow).** A 6 to 8 mm shadow gap under the module edge (R74), then radially inward under the floor ring, over the hub flange and down the 4.5 mm annulus. It is then turned outward by the basket flange into a 4 mm radial wall-jet slot that exits at R66 under the glass (2.1 m/s at normal). The other 30 % is the unavoidable rim leak, and it flows *inward*.
- **Electronics cooling.** Room air enters at the halo ring, passes over the cell and PCB, down a stationary sleeve around the motor, and into the back-vane gap. The back vanes pump it into the fan's pressure space. The electronics bay stays at room pressure and fumes never enter it.

### Half-section (right half, axis at left; about 1 character = 2.5 mm radially, vertical not to scale)

```
 z(mm)  axis
 +70  |=========== top cap / soft-touch grip band ==============.
      | (halo  ring Ø44 + button)                               |
 +66  |  [ 1S pouch 3000 mAh ][ PCB  NTC  accel ]               |
 +57  |--- electronics tray -------------------------------------|
 +54  |  ~~ vent gap (room air from halo -> back vanes) ~~       |
 +52  |=== bulkhead ======(grommets)================.============|
      |      |motor |                              |C| ::grille |
      |      |stator|   pressure space             |A| :: R72-74|
 +41  |  ____|______|_____ back vanes ____         |R|  ::  ->   exhaust
 +39  |  ===== back plate =================|  vaneless|B| ::  ->  ~1 m/s, 360 deg
      |   hub | rotor |   7 BC blades  >>>>|  gap   |O|  ::  ->
 +25  |   ____|_______|__ shroud ______>>>>|R50  R60|N| ::      |
 +21  |  eye Ø62  /bell-mouth                       |R|  ::      |
 +15  |  suction /___deck (R31-R60)_____________   |I| ::      |
 +13  |  plenum  | cart. flange |floor ring+lip|   |N|___|      |
 +10  |  ^ ^ ^ ^ |              |=============='================'  <- make-up
      |          |              |   make-up wedge (R52-R74)     \    shadow gap
 +3.5 |  ^E10 ^  |  well  |hub flange|___________________________\__ R74
  0   |==pleat===|=sleeve=|gasket ===GLASS 3.2 mm (hole R55)=================...
 -3.2 |  disc  ^ |  R46.5 |annulus| nut + gasket (slot roof) R54-R66 \
 -8   |  40 mm   |  -48   | 4.5mm |___________________________|      \ glass
 -12  | pleats   |========|=basket flange (slot floor)=======| -> air-wash
      |          |  mesh  ::                                     wall jet
 -14  |  ^  ^  ^ |  sleeve::  <-- fumes enter sideways (band 50 % open)
 -28  |__frame___|        ::  <--
 -34  |                   ::
 -36  |=== solid 304 tray (radiation shield + drip catch) ===|R50
 -37
       0        R46       R50  R55   R60   R66        R74
```

## 4. Dimensions and stack-up

| Item | Value |
|---|---|
| Glass dome | 300 mm OD, 3.2 mm tempered soda-lime, 60 mm rise (rim seat to apex), hole 110 mm cut before tempering |
| Rim | stepped silicone, seats 26 / 28 / 30 cm pans, seals (does not breathe) |
| Module | 148 mm diameter, **70 mm above the glass** (+70 crown, +52 grip band starts) |
| Below the glass | **37 mm** (tray bottom at -37); 23 mm clearance above the pan-rim plane at the centre |
| Total height on the pan | 60 + 70 = 130 mm above the pan rim |

z = 0 is the top surface of the glass at the hole; negative is below.

| Element | Radial extent (mm) | z range (mm) | Material | Note |
|---|---|---|---|---|
| Glass dome | R55 to R150 | 0 to -3.2 at hole; rim seat about -60 | tempered soda-lime 3.2 | sphere radius about 218 mm; glass top at R74 is at -6.3 |
| Top gasket | R55-R62 | 0 to +1.0 | silicone 50 Shore A | |
| Hub flange | R52.5-R62 | +1.0 to +3.5 | PPS-GF40 | 3 bayonet hooks for the module |
| Hub outer sleeve | R52.5-R54 | +3.5 to -8 | PPS-GF40 | threaded M108 x 1.5 for the nut |
| Bottom gasket + nut | R54-R66 | -3.2 to -8 | silicone + PPS-GF40 | nut underside is the air-wash slot roof |
| Make-up annulus | R48-R52.5 | +3.5 to -8 | air | 14.2 cm2; 6 ribs |
| Inner sleeve (well) | R46.5-R48 | +12 to -12 | PPS-GF40 | 3 bayonet lugs for the basket at -12 |
| Air-wash slot | R54-R66 | -8 to -12 | air | 4 mm high, exit 16.6 cm2 at R66 |
| Basket flange | R48-R66 | -12 to -12.6 | 304, 0.6 mm | slot floor; lip turns jet radial |
| Basket wall + band | R49.4-R50 | -12 to -36 (holes -14 to -34) | 304, 0.6 mm | 31 cm2 open |
| Mesh sleeve | R48.6-R49.4 | -14 to -34 | 304 30-mesh x 2 | snaps in, washable |
| Solid tray | R0-R50 | -36 to -37 | 304 | radiation shield, about 40 mL drip volume |
| Particulate cartridge | R0-R46 (flange to R48) | +13.5 to -28 (pleats +13 to -27) | E10 glass media, PBT frame | 0.143 m2; hangs on well rim (+12) |
| Make-up wedge | R52.5-R74 | +3.5 to +10 over the hub; glass to +10 outboard | air | inlet gap at R74 is 37 cm2 |
| Floor ring + lip seal | R48-R74 | +10 to +13; lip R48-R50 from +9 to +12 | PBT-GF30 + silicone | latch to chassis; lugs to hub |
| Suction plenum | R0-R46 | +13.5 to +19 | air | |
| Deck + bell-mouth | R31-R60 | +13 to +21 | PBT-GF30 | inlet ring 62 mm, 1 mm overlap with the shroud |
| Fan wheel | R0-R50 | +19 to +39.5 | PA66-GF30 (proto: SLA resin / MJF PA12) | exit width 11 mm at +25.5 to +36.5 |
| Back vanes | R20-R50 | +39.5 to +41.5 | on wheel | pump 0.3-0.5 L/s of bay air |
| Motor | R0-R16 | +27 to +44 | outer-rotor BLDC, ball bearings, 85 C class | rotor nested in hub recess |
| Vaneless gap | R50-R60 | +15 to +51 | air | 0.2 D: weak blade-passing tone |
| Carbon cassette | R60-R72 (bed R61-R71) | +13 to +52 (bed +15 to +51) | 72 g 6x12 GAC in PBT perforated walls + PET scrim | foam top cushion against settling |
| Exhaust grille | R72-R74 | +12 to +52 | PBT micro-perf + PET nonwoven | 53 cm2 open |
| Bulkhead | R0-R74 | +52 to +54 | PBT-GF30 | motor on grommets |
| Vent gap | R0-R70 | +54 to +57 | air | bay cooling flow |
| Electronics tray | R0-R70 | +57 to +58.5 | PBT | |
| Pouch cell + PCB | within R60 | +58.5 to +66.5 | 1S LiPo 8 x 50 x 60 mm + PCB | NTC on cell |
| Top cap / grip | R0-R74 | +52 to +70 | PBT + TPE grip band; PC light guide | 18 mm-tall grip band above the grille |

Fit checks:

- The cartridge (OD 92 with flange 96) drops through the well (ID 93), and the module lip seals on the well OD (96).
- The carbon cassette (ID 120) clears the deck OD (120) with an O-lip.
- The wheel (100) has 10 mm of radial clearance to the cassette.
- The shadow-gap inlet sits above the glass slope.
- Everything below z = 0 fits through the 110 mm hole and inside R66.

## 5. Airflow arithmetic

Flows are referred to room air (25 C). Hot gas through the filter is 3.7 / 5.8 / 8.4 L/s.

| Location | Area | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|---|
| Make-up shadow gap R74 (70 % share) | 37 cm2 | 0.6 m/s | 0.9 | 1.4 |
| Make-up annulus | 14.2 cm2 | 1.5 m/s | 2.5 | 3.7 |
| Air-wash slot exit R66 | 16.6 cm2 | 1.3 m/s | 2.1 | 3.2 |
| Basket band, through holes (hot) | 31 cm2 | 1.2 m/s | 1.9 | 2.7 |
| Pleat-pack face (hot) | 55.4 cm2 | 0.66 m/s | 1.04 | 1.51 |
| E10 media velocity (hot) | 1,426 cm2 | 2.6 cm/s | 4.1 | 5.9 |
| Fan eye 62 mm | 30.2 cm2 | 1.2 m/s | 1.9 | 2.8 |
| Wheel exit, radial component | 34.6 cm2 | 1.1 m/s | 1.7 | 2.4 |
| Carbon inner / outer face | 138 / 161 cm2 | 0.27 / 0.23 m/s | 0.42 / 0.36 | 0.61 / 0.52 |
| Grille holes | 53 cm2 | 0.7 m/s | 1.1 | 1.6 |

Carbon empty-bed contact time: the bed volume is pi (71^2 - 61^2) x 36 mm3 = 149 cm3, giving **40 / 26 / 18 ms**. The model's Wakao-Funazkri estimate of initial single-pass removal of a well-adsorbed vapour is **0.99 / 0.96 / 0.93**. This is an ideal upper bound; real light aldehydes will be lower.

**Pressure budget** (Pa, clean filters, cooking state, from the model):

| Element | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| Make-up path (= dome under-pressure) | 2.6 | 7.5 | 17.3 |
| Basket band + turn | 0.8 | 2.1 | 4.5 |
| Grease mesh (2 x 30-mesh) | 1.7 | 3.0 | 5.3 |
| E10 media | 40.2 | 61.2 | 86.8 |
| Pleat channels | 11.8 | 18.1 | 25.9 |
| Fan inlet (bell-mouth) | 1.3 | 3.3 | 7.2 |
| Carbon ring 10 mm, 6x12 | 15.2 | 28.0 | 48.5 |
| Grille / exhaust | 0.9 | 2.4 | 5.2 |
| **Total** | **74** | **126** | **201** |

For comparison, the provisional design needs 201 / 325 / 497 Pa and the model's "Variant B" needs 88 / 154 / 256 Pa. The C3 system is 18 % below Variant B at normal **while holding 2.2 times the carbon** (72 g against 33 g).

**Loading.** At constant flow, normal mode needs 156 / 187 / 248 Pa at 5 / 10 / 20 g/m2 of collected aerosol on the E10 media. The controller simply speeds up: 3,810 / 4,120 / 4,680 rpm at 3.6 / 4.4 / 6.2 W.

Containment: dome under-pressure is 2.6 / 7.5 / 17 Pa against a stack head of 0.1 to 0.2 Pa. Low mode sits under the brief's -5 Pa margin, which is acceptable for simmering; Auto never chooses Low while searing (section 8).

## 6. Fan

**Production part.** A custom scroll-less motorized impeller:

- Wheel: 100 mm, PA66-GF30, 7 backward-curved blades with uneven spacing, eye 62 mm, exit width 11 mm, dynamically balanced to G2.5.
- Motor: 12 V outer-rotor BLDC with ball bearings rated to 85 C, driven by sensorless sine/FOC commutation with PWM above 25 kHz.
- About 22 mm tall and 55 g.
- Terms: tooling about $5k, about $5.50 at 1,000 *(approx.; K04 terms for an 80 mm part, scaled)*.

**Operating points.** Fan curve: the K04 80 mm design target, scaled by fan laws to 100 mm.

| Mode | Flow L/s | dP Pa | rpm | Tip speed | Fan W | Specific speed (omega_s) | Pressure coefficient psi = dp / (rho u^2) |
|---|---|---|---|---|---|---|---|
| Low | 3.0 | 74 | 2,680 | 14.0 m/s | 1.24 | 0.69 | 0.37 |
| Normal | 5.0 | 126 | 3,480 | 18.2 m/s | 2.86 | 0.76 | 0.36 |
| Boost | 7.5 | 201 | 4,460 | 23.3 m/s | 6.27 | 0.84 | 0.34 |
| Normal, loaded 20 g/m2 | 5.0 | 248 | 4,680 | 24.5 m/s | 6.2 | | |
| Maximum (1.8 x rated) | | | 5,400 | 28 m/s | about 10 | | |

A specific speed of about 0.76 sits in the best-efficiency band of backward-curved wheels (0.5 to 1.0), so a wheel of this size is right for this duty. By the same estimate, an 80 mm wheel at the same duty would need about 4,400 rpm. Wire-to-air efficiency is about 25 %; a forward-curved 97 mm scroll blower at the same duty manages about 10 % (model).

**Why not two small fans.** Two 60 mm wheels at 4.0 L/s total each would need the same 126 Pa, so the same tip speed and roughly the same sound power, plus 3 dB for two sources, two motors and a manifold. One slow wheel is quieter and cheaper.

## 7. Filtration

**Stage 1, washable.** Ballistic splatter hits the solid tray. Droplets above roughly 10 microns are thrown out in the U-turn and caught by the band and the two-layer mesh (also a flame barrier and finger guard). The model counts about 120 mg of coarse grease per 12-minute cook; it drains to the tray.

**Stage 2, consumable: E10 mechanical glass-fibre pleat disc.**

- Rated at 85 % or better at MPPS. The model gives **91 / 88 / 84 %** at the three modes because of the low media velocity; cooking smoke is mostly 0.1 to 0.5 micron, close to MPPS.
- Mechanical media, not electret, so oil does not discharge it, and it is rated to about 120 C.
- Area 0.143 m2: 84 mm x 40 mm pleats at 2.8 mm pitch gives a 2.0 mm open channel.
- Life: the model's placeholder is 10 mg/min of fine aerosol, which doubles media dP after about **14 heavy searing cooks**. The closed loop holds the flow; at 20 g/m2 (about 28 heavy cooks) the fan is at 6.2 W and about +6 dB.
- **Rating: 30 cooks, or about 6 weeks of mixed cooking.**
- It knows its own life with no sensor: at constant flow, the controller reads rpm and power and infers resistance, and the halo turns amber at +100 Pa.
- Target cost $1.70; sold as a 4-pack.

**Stage 3, consumable: annular carbon ring.**

- 72 g in a 10 mm bed: 85 % coconut-shell GAC 6x12 (CTC 60 % class) and 15 % KMnO4-impregnated alumina, 2 to 3 mm, for aldehydes. The permanganate turns brown as it is used up, and a slot window in the cassette shows the colour, giving a visual life indicator.
- Contact time 26 ms at normal. The bed is on the clean side of the E10 stage, so the granules are not blinded by grease aerosol.
- Life: placeholder of 10 % working capacity at 6 mg/min of VOC gives about **100 cooks**. Rating: 3 to 4 months, about $9 per ring.
- Carbon fines are caught by the PET nonwoven behind the grille.
- Settling: the cassette is vibration-filled and topped with a 3 mm silicone-foam cushion under 5 % compression, so no axial bypass gap can open.

**Consumable cost to the user:** about $30 to $40 per year for a 4-5 cooks/week household. This is comparable to Oilvent's stated filter cadence, but with about 4 times the carbon and a real particulate stage.

## 8. Thermal strategy and control

Temperatures over an empty 230 C pan on electric or induction (model):

| | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| Gas at filter and fan | 75 C | 61 C | 53 C |
| Mean glass | 95 C | 88 C | 82 C |
| Dew point | 53 C | 45 C | 39 C |

No steady condensation occurs, and the glass stays clear. Material ratings:

- E10 media, PBT and PPS frames, silicone: 120 C or more.
- Motor: 85 C class.
- Carbon: works but loses capacity above about 70 C (see weaknesses).

Firmware, one button plus Auto:

- **Auto (default).** Starts at Normal. It goes to Boost when the plenum NTC rises faster than 2 K/s or passes 72 C (searing, steam burst), and drops to Quiet at 4 L/s when the plenum is below 50 C (simmer).
- **Tap** cycles Quiet / Normal / Boost; **hold 2 s** switches off.
- **Lift and tilt.** The accelerometer senses a lift or a tilt of more than 15 degrees and runs Boost for 20 s, the "canopy" catch.
- **Heat-soak run-on.** After switch-off, or while the lid sits on a hot pan, the fan runs at Low (1.4 W) until the plenum is below 50 C or 30 minutes have passed. 10 % of the cell is reserved for this. Fan-off over a hot pan would let the dome gas reach about 150 C and the tray about 155 C (model) and drive a chimney flow up into the module. The run-on prevents that and costs only about 0.35 Wh.
- **Cell protection.** Charging is blocked above 45 C and the fan goes to Low above 55 C. A separate NTC on the bulkhead trips a warning at 70 C.

The electronics bay is shielded by the bulkhead, a 3 mm ventilated gap and a back-vane flow of 0.3 to 0.5 L/s of room air. The cell is expected to stay below 45 C in normal use; this is unverified and is risk 3.

**Gas hobs.** The rim seals, and make-up is drawn from 60 mm above the rim. Burner plume curling over the dome can still warm the make-up air: the model's 90 C make-up case puts the filter at about 105 C. That is within the media and frame ratings but bad for carbon capacity. Auto runs Boost on gas whenever the make-up NTC (in the shadow gap) reads above 45 C.

## 9. Noise

- **Bare fan.** The model scales the K04 target by fan laws: **41.2 / 46.9 / 52.3 dBA at 1 m** (band -9 / +9 dB). The duty-law cross-check (K04, catalog blowers) gives 44.1 / 50.6 / 56.3.
- **Installation credit, estimated -5 dB.** About half the sound power leaves through the inlet. That half must cross the pleat pack and is enclosed by glass and pan, leaking out only through the 14 cm2 make-up annulus and the rim: -6 to -10 dB. The discharge half crosses 10 mm of granular carbon (a resistive layer, -2 to -4 dB above 1 kHz), then a micro-perforated grille with nonwoven backing, at about 1 m/s with no free jet. The combination is 10 log(0.5 x 10^-0.8 + 0.5 x 10^-0.3) = -4.8 dB.
- **Installed estimate: 36 / 42 / 47 dBA at 1 m**, and about **39 dBA at Quiet (4 L/s, about 98 Pa, 3,070 rpm)**. Using the more pessimistic duty law instead gives 39 / 46 / 51.

Tonal and structural measures:

- Seven blades with modulated spacing; blade-passing frequency is 406 Hz at normal.
- A 0.2 D vaneless gap and no struts in the discharge.
- FOC sine drive with no commutation buzz and PWM above 25 kHz.
- The motor sits on Shore-30A grommets. The module touches the hub only through the silicone lip and 3 bumpers. This matters because the 300 mm glass dome is an excellent soundboard.

**What would close the gap to 40 dBA at 5 L/s:**

- A 6 mm melamine-foam liner inside the grille: about -2 dB, +12 mm in diameter.
- A wider pleat pack, made possible by a 120 mm glass hole: about -1.5 dB.
- A measured wheel that beats the K04 target, which is plausible because the target is conservative.

## 10. Power and electronics

- **Cell.** 1S Li-ion polymer pouch, 3,000 mAh / 11.1 Wh, about 8 x 50 x 60 mm, rated 1C continuous, with built-in protection board and NTC *(approx.)*.
- **Runtime.** Battery power with 88 % boost efficiency is 1.6 / 3.4 / 7.3 W, so **5.9 h / 2.8 h / 1.3 h** at Low / Normal / Boost, about **14 twelve-minute cooks at normal**. Peak cell current is 2.2 A at Boost and about 3.3 A at loaded maximum.
- **Production PCB** (one board, 4-layer, about 55 x 45 mm):
  - USB-C sink with CC resistors.
  - Charger IC with JEITA temperature window (BQ2407x / BQ2560x class).
  - Synchronous boost 3.0-4.2 V to 12 V, 10 A switch (TPS61088 class).
  - Sensorless FOC driver (MCF8316A class) with speed loop and current readout.
  - Small MCU (STM32G0 class).
  - LIS2DH accelerometer, 3 NTCs, 12 white LEDs under the PC light guide, tact switch.
  - All parts are catalog parts. The fan arrives with a 3-wire motor lead.
- **Alternative to evaluate.** Fan maker winds the motor for 5 V, or for 1S direct, removing the boost converter: about -$0.60 and +8 % runtime.
- **Charging.** USB-C 5 V / 1.5 A, about 2.5 h; the port sits inside the lower shadow gap, out of the splatter zone.
- **Soldering in production.** None by hand: the cell, fan and NTC harnesses use JST-SH / PH connectors.

## 11. Mass budget (est.)

| Part | g |
|---|---|
| Glass dome 3.2 mm, 0.0725 m2 | 570 |
| Silicone stepped rim | 70 |
| Hub, nut, 2 gaskets | 55 |
| Basket + mesh sleeve | 65 |
| Particulate cartridge | 38 |
| Carbon cassette (72 g carbon) | 100 |
| Module mouldings (floor ring, deck, chassis with grille, bulkhead, tray, cap) | 155 |
| Fan (motor + wheel) | 55 |
| Pouch cell | 55 |
| PCB, LEDs, harness | 25 |
| Grommets, foam, nonwoven, fasteners | 10 |
| **Total** | **about 1,200 g** (module alone about 400 g) |

A PMP (TPX) or polycarbonate dome would remove 320 to 420 g. It is not chosen for launch because of heat-deflection (HDT) margin at a 90 C glass temperature, scratching and dishwasher haze.

## 12. Parts, cost and tooling (1,000 units, ex-works China, est.)

| Part | Material / process | $ |
|---|---|---|
| Glass dome with 110 mm hole | tempered soda-lime, CNC hole before tempering | 4.50 |
| Stepped rim | silicone HTV compression moulding | 1.60 |
| Hub + nut + 2 gaskets | PPS-GF40 injection + LSR | 1.60 |
| Basket | 304 deep-draw, pierce, roll | 1.90 |
| Mesh sleeve | 304 30-mesh, cut, rolled, spot-welded | 0.70 |
| E10 pleat cartridge (shipped one) | glass media, hot-melt spacers, PBT band | 1.70 |
| Carbon cassette (shipped one) | 2 PBT perforated walls + caps, PET scrim, 72 g GAC + KMnO4 alumina | 2.20 |
| Chassis with integral micro-perf grille | PBT-GF30, injection with side actions | 2.10 |
| Floor ring, deck/bell-mouth, bulkhead, tray | PBT-GF30 injection | 1.80 |
| Top cap + TPE grip band | PBT + TPE 2-shot | 1.20 |
| Halo light guide + button | PC injection | 0.40 |
| Lip seal, grommets, foam, nonwoven, screws | silicone / PET | 0.70 |
| Fan: 100 mm BC motorized impeller | PA66-GF30 wheel + BLDC | 5.50 |
| Pouch cell 3,000 mAh with protection | Li-ion polymer | 3.20 |
| PCB assembly | SMT, 4-layer | 4.30 |
| Assembly, test, run-in (about 14 min) | | 1.30 |
| Packaging, manual, cable | | 1.30 |
| **Total ex-works** | | **about $36.0** |

- **At 10,000 units:** about $30. Landed: plus about 8 %.
- **Tooling:** about $90k in total:
  - glass hole jig $3k
  - rim $4k
  - hub and nut $12k
  - basket $8k
  - cartridge band $5k
  - cassette $10k
  - chassis $18k
  - 4 small tools $16k
  - cap 2-shot $9k
  - light guide $2k
  - fan $5k
- **Pricing:** MSRP $99, launch $69 / $79. Gross margin at $99 is healthy. At $79 it is thin, and that is the main commercial weakness of this lens.

## 13. Assembly

1. **Lid.** Put the top gasket and the hub in from above, and the bottom gasket and nut from below. Torque to spec and witness-mark. Press the rim onto the glass edge. Put the basket in (quarter-turn).
2. **Module.**
   - Fit the motor to the bulkhead on grommets, then press the wheel on and trim-balance it.
   - Clip the deck/bell-mouth to the chassis.
   - Seat the bulkhead and chassis with 3 screws.
   - Insert the cell, PCB and light guide into the tray, connect the harnesses and close the tray.
   - Screw on the cap (4 screws, serviceable).
   - Slide in the carbon cassette from below and latch the floor ring.
3. **End of line.** Flash firmware. Run the fan against a reference orifice and record rpm and power, which gives the clean-filter baseline for the life estimate. Then a hi-pot-free 5 V safety check and charge to 40 %.
4. **User routine.** Lift the module off with a 20-degree twist. The cartridge comes out with its pull tab. Basket, mesh, dome and hub go in the dishwasher. The cassette is replaced quarterly from below the module.

## 14. Prototype plan (founder, hand-built, about $450 and 6 weeks)

1. **Week 1: rig.**
   - Cut a 110 mm hole in an Amazon 30 cm stainless dome lid ($15) with a bi-metal hole saw. It is opaque but good for all air, heat and noise tests. Order two 110 mm-hole tempered glass domes from a lid supplier in parallel.
   - Print the hub, basket stand-in and module in ASA or PC (not PLA; parts reach 60 to 95 C). Buy the stainless mesh from McMaster.
2. **Week 1: system curve first** (K04's advice).
   - Use the founder's V1 blower or a 97 x 33 blower as the suction source through the real filter path, with a digital manometer (about $40) and a 3D-printed ISO-style orifice flow meter.
   - This is the most valuable number still missing.
3. **Weeks 2-3: filters.**
   - E10/E11 glass-fibre mini-pleat panel (HEPA-panel class from McMaster or an HVAC supplier), cut to 84 mm and potted into a printed band with RTV silicone.
   - Electret purifier panels work for bench tests but not above 70 C.
   - Carbon ring: two printed perforated cylinders, nylon or polyester mesh liner, bulk 6x12 coconut GAC from Amazon, filled on a vibrating sander.
4. **Weeks 3-4: fan.**
   - Print the 100 mm wheel in SLA tough resin or MJF PA12 (JLCPCB / PCBWay, about $25) and balance it with putty on a knife-edge.
   - Drive it with a 2810-class outrunner of about 700-900 KV and an ST B-G431B-ESC1 sensorless FOC board (about $20) from a bench supply.
   - Benchmark noise against a 7530 HH blower in the same rig.
5. **Weeks 4-5: electronics.**
   - Board-level parts: USB-C 1S charger/protection module (TP4056 + DW01 class), 4 A boost module to 12 V (XL6009 class), Arduino Nano ESP32 or ESP32-C3 for UI, 3 NTCs, LIS2DH breakout and a WS2812 12-LED ring.
   - Pouch cell with a pre-wired JST lead, so no cell soldering.
   - About 35 solder joints in total, all on module headers and leads.
6. **Week 6: tests.**
   - Incense or smoke pencil for capture, with lid tilted and flat.
   - Bacon and seared steak, with a PMS5003 PM2.5 sensor and an SGP40 VOC sensor 1 m away: no lid / V1 / C3.
   - Class-2 sound meter at 1 m in a quiet room (background ≤ 30 dBA), plus a 1/3-octave spectrum from a phone with a calibrated mic.
   - 4-channel K-type logger on filter, carbon, cell and cap.
   - 30-minute heat soak on an empty 230 C pan with run-on and without.
   - Repeat on a gas burner.

## 15. Where I challenge the design basis

- **Carbon belongs outside the pleat pack.** The design basis offers "combi" media as a route to low dP. The model shows the opposite. A 1 mm-thick combi laminate needs coarse pleats and holds only 14 to 18 g of carbon. A separate annular bed around the fan carries 72 g at 28 Pa. The fan's own discharge is the cheapest large face area in the product.
- **A 100 mm wheel, not 80 mm.** The specific speed at 5 L/s / 126 Pa points to 95 to 115 mm at 3,000 to 3,500 rpm. The 80 mm wheel in the basis is right only for the provisional (higher-resistance) system.
- **Noise is set by pressure.** The basis is right that low resistance is the road to quiet. Every 3 dB in this design came from removing pressure, not from the fan.
- **A sensor nobody else has.** Constant-flow control turns the fan into a free filter-resistance gauge. It is worth putting in every concept.

Model run: geometry overrides in the session scratch script (cylinder-ring carbon entered as an Ergun bed with log-mean face area 149 cm2 and depth 10 mm; E10_glass disc, 90 mm, 40 x 2.8 mm pleats; band 22 mm x 50 % open; bell-mouth K = 0.1; fan = K04 80 mm target scaled to 100 mm at 3,000 rpm rated, 1.8 x max speed).

## 16. Top risks

1. **Grease aerosol loads the E10 disc faster than the placeholder.** That would mean frequent cartridge changes. Test it first with bacon loading; the fallback is a sacrificial PET prefilter scrim on the pleat face.
2. **The real wheel and structure-borne glass radiation miss the noise estimate.** The ±9 dB band is wide. Measure the printed wheel in week 4 before committing tooling.
3. **Cell and bay temperature under heat soak and on gas.** Depends on the run-on working; log it in the week-6 test.
4. **Carbon ring settling and bypass, and desorption of odour after hot soaks.** Cushioned cassette, and run-on keeps the carbon below 60 C.
5. **Cost.** $36 ex-works forces a $99 MSRP, against the $79 target.
6. **Custom fan supply.** 8 to 12 weeks for tooled samples. The fallback (a 97 x 33 blower) costs +11 dB and 3 times the power.

## 17. Honest weaknesses

- Bigger and taller than the provisional design and C2: 148 mm x 70 mm above the glass.
- About 1.2 kg on the pan; the glass is half of that.
- Ex-works cost of about $36 is $11 above C2.
- Two consumables. The user cost of about $30 to $40 a year is real money.
- 40 dBA is achieved at Low and Quiet only, not at 5 L/s on current estimates (about 42).
- The production fan is a custom part, and the prototype fan relies on hobby FOC hardware.
- The puck-as-handle grip is less natural than a knob when tilting the lid one-handed.
- Carbon performance falls on gas hobs where the make-up air is warm.

## 18. Why it wins on its lens

- **Carbon.** 72 g at 26 ms contact time, against the category's thin sheets at 3 to 6 ms and C2's 17.6 g at 8.5 to 13 ms.
- **Particles.** A real mechanical E10 stage that does not fade with oil.
- **Full duty with headroom.** It meets the full 3 / 5 / 7.5 L/s with room for loading, where C2 tops out at 4.9 L/s.
- **Quiet by design.** The lowest tip speed and pressure per litre of any concept on the table. The exhaust leaves at 1 m/s through a 360-degree grille instead of a jet.
- **Self-monitoring.** It tells the user when its filters are full, with no extra sensor.
