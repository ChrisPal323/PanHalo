# C5 — "PanHalo Sidecar": a side-handle module on an off-centre port

Concept shoot-out entry, lens **C5_wildcard** (a meaningfully different topology: no central puck, no coaxial air-wash). Date: 23 November 2026.
Catalog figures are recalled from memory and tagged *(approx.)*. Every number marked "est." is my own arithmetic from the design-basis physics, the duty-law noise model in `analysis/model/README.md` (L_p,1m = 39 + 10 log Q[m3/s] + 20 log dp[Pa] - 8, bare fan) and the hot-gas corrections below. Nothing here has been measured.

---

## 1. Verdict

Move the whole machine **off the centre of the lid and into a pan-style side handle**. The glass dome keeps one smooth, pre-temper cut-out, but at **r = 80 mm instead of r = 0**. A slim matte-black "Sidecar" (248 x 82 mm in plan) sits over that port and runs outward past the rim as the lid's handle. Inside it, in a row: the make-up air intake (nose), the port, an inclined rectangular pleated combi filter, a 60 mm backward-curved fan, and an end cap holding one 18650, the PCB, the button and the halo light ring.

What this buys, and nothing with a centre module can match it:

1. **The centre of the dome is empty glass.** It gives the full 55 mm of headroom over the food and a clear view of it. The lead concept's basket takes about 35 mm of that headroom exactly at the centre.
2. **It is the lowest product in the shoot-out.** The top of the Sidecar is 71 mm above the glass edge plane, about 16 mm above the dome apex. Centre-puck concepts are about 115-125 mm.
3. **Tilt-to-vent capture is built into the geometry.** When the cook lifts the lid by its handle, the far rim stays on the pan as a pivot and the dome becomes a tilted canopy. The highest point of its underside, where the hot layer collects, lies at r = 79-133 mm for tilts of 20-35 degrees. That is right over the port. Boost (about 9 L/s with the lid tilted) pulls from the exact spot the fumes pool.
4. **The cell is in the coolest place on the product.** The end cap is 100-125 mm outboard of the glass edge, outside both the dome's convection plume and its radiation, with exhaust and port heat 150 mm away. Heat soak is handled by geometry, not by a cool-down routine.
5. **The filter is a flat rectangular pleat pack** from the cabin-air-filter supply chain: 0.086 m2 of combi media, carbon contact time about 19 ms (competitors: 3-6 ms), and the cheapest pleat format there is.

The costs are just as real: **1.2 kg with a glass dome, about 1.9 N·m at the wrist when the lid is held by the handle, 436 mm long overall, the handle root sits in gas-stove flue gas, and the off-centre hole is a new request to the glass supplier.** Estimated ex-works cost at 1k is **about $34** (about $26 at 10k), above the $25-28 target. Section 14 is blunt about all of this.

Performance (est., clean filter, custom fan): **3 / 5 / 7.5 L/s at 66 / 120 / 208 Pa, 1.3 / 3.0 / 6.7 W, about 36 / 43 / 49.5 dBA at 1 m, dome at -8 / -22 / -50 Pa, 8.7 / 3.8 / 1.7 h on one 18650.**

---

## 2. Topologies considered (physics first)

All candidates have to meet the same requirement: a sealed see-through cover at -5 to -15 Pa or lower, 3-7.5 L/s through a real particulate + carbon filter (about 60-200 Pa), make-up air from above and not from the flue-gas zone, and a Li-ion cell below 60 C.

| # | Topology | Key physics / numbers | Verdict |
|---|---|---|---|
| A | **Perimeter "halo" plenum ring** (fumes drawn into a hollow rim ring, fan in a rim pod) | The ring sits exactly where gas-stove flue gas rises (200-400 C). A 15 x 20 mm ring section carrying 5 L/s around a half circumference (about 470 mm) runs at about 8 m/s, with friction of about 0.03 x 470/17 x 38 Pa, roughly 30 Pa, before any filter. A hollow ring cannot really be washed (grease film in a closed tube). It also adds about 150 g at the largest radius | Reject: heat, cleaning, pressure |
| B | **Fan-less buoyancy chimney with a small assist** | Stack head dp = rho g H (1 - T0/T): a 150 mm chimney at 70 C gives 1.18 x 9.81 x 0.15 x (1 - 298/343) = 0.23 Pa. A real filter needs about 60-120 Pa at 3-5 L/s, so buoyancy supplies about 0.2 % of the work. The "assist" is the whole fan | Reject: physics |
| C | **Down-draft to a module clipped on the pan handle** (hose from lid to handle pod) | A 20 mm hose, 0.3 m long, at 5 L/s carries 16 m/s, q = 154 Pa: f L/D x q + 2 bends gives about 0.03 x 15 x 154 + 2 x 154, about 380 Pa before the filter. Every pan handle is different, pan handles reach 60-100 C on gas, and the hose is a grease tube | Reject |
| D | **Collapsible silicone dome** | LSR is at best translucent and hazes and stains with oil, so it fails "see the food". A 1.5 mm, 300 mm dome holds -20 Pa (load about 1.4 N) easily, but it absorbs odour and hazes | Reject: not see-through |
| E | **Two-piece lid with a hinged flip window** (boost while the window is open) | Needs two tempered parts plus a hinge plus a perimeter seal that holds -20 Pa on a hot, greasy hinge line. The open window has the same plume-entrainment problem as any open device (8-12 L/s plume against 7.5-10 L/s fan) | Reject: cost and complexity for a feature that tilt-to-vent gives for free |
| F | **Docking hand-held pod** (fan + filter + cell as one cylinder that drops into a passive glass lid) | Good for cleaning (the lid has no electronics), but it is still a centre knob about 85 mm tall above the glass, and the make-up air path still has to share the centre hole | Viable, but not different enough from the lead concept |
| **G** | **Side "Sidecar" handle module on an off-centre split port** | Centre headroom stays intact. The tilt apex lands on the port (section 6). The cell sits 100+ mm outside the hot zone. The filter is a flat rectangular pack with a 0.086 m2 media area. Make-up enters at the nose over the dome, about 90 mm inboard of the pan wall (no flue gas). Costs: length, wrist torque, flue gas at the handle root | **Chosen** |

---

## 3. Architecture

```
SIDE HALF-SECTION along the handle axis (x = distance from lid centre, mm; z = 0 at glass top at the port centre)

 z(mm)
 +30 |               ______________________________________________________________________
     |  make-up     /  nose (bay over make-up)   | top cover (magnetic filter door)   | fan bay | end cap  |
 +20 |  shadow gap /        <- room air          |\  upper plenum (wedge, 0->17 mm) ->|  (bell)| [button] |
     |  ~~~>  ===//                              | \\\\\\\\ pleated combi pack \\\\\\\\|  _||_  | PCB      |
 +10 |   10 mm   |    | | (make-up half)  ||  F  |  \\\\ 96 x 72 x 25, 10 deg incl. \\| [####] | (18650)  |
     |  apex     |    v v                 ||  U  |    \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\|  wheel | o halo   |
   0 |-glass----_|____ |  ________________||  M  |     lower plenum  (grease tray)   | motor  |          |
     |  dome     ` - . |  |  septum       || knit|_______________________________   |________|__________|
 -10 |               `-|--| <-- port Ø68 ->|  ^  |  tray floor sloped 3 deg -> spout ||==exh==| skid plate
     |   wall-jet <====|_/   x=46 .. 114  _|  ^  |__ ________________________________||  gap  |-24 (grip bottom)
 -20 |   (to centre)   lip          fume deflector (solid SS)     ` - .
     |                                  ^^ side entry ^^                ` - .  glass edge x=152, z=-41
 -40 |________________________________________________________________________`-[silicone stepped rim]
       x=0        30   46       80        114     150 158           186     256      278
       (centre: nothing below the glass for r < 46)
```

**Air path.** Room air enters a 10 mm shadow gap under the nose (x 30-84, over the dome, about 90 mm inboard of the pan wall). It drops through the **inboard D-half** of the port and leaves a stainless lip as a wall jet (64 x 18 mm) aimed at the dome centre. The jet sweeps the glass underside across the dome, turns down the far pan wall, returns across the food and rises into the **outboard D-half**. There the fumes enter sideways under a solid stainless deflector (radiation and splatter shield), pass a washable stainless knit cassette, and spread in the grease tray (the lower plenum). They rise through the inclined pleat pack, run along the widening upper plenum into the eye of a 60 mm scroll-less backward-curved wheel, and leave through 12 mm shadow gaps along both lower edges of the fan bay, pointing down and outward away from the pan and the cook.

**Why the inclined pack.** The inlet plenum below tapers away from the port and the outlet plenum above widens toward the fan. Plenum velocity therefore stays about constant (an ideal distribution manifold), and the 54 mm handle section is used fully.

**Clean side and dirty side.** Everything upstream of the media can be removed for washing: the dome and port insert (permanent assembly), the knit cassette and the grease tray. Only filtered air touches the module body, fan and electronics.

---

## 4. Dimensions and stack-up

**Glass.** Tempered soda-lime, 3.2 mm, OD 304 mm, rise 55 mm (sphere R = (152² + 55²)/110 = 237.5 mm). Glass height above the edge plane: h(r) = sqrt(R² - r²) - 182.5, giving 55.0 at r = 0, 50.5 at r = 46, 41.1 at r = 80, 25.9 at r = 114, 0 at r = 152. Slope at the port centre is 19.7 degrees.

**Port.** One Ø68 mm hole centred at r = 80, cut and edge-ground before bending and tempering. Hole edge to glass edge: 38 mm, which is 12 x t and well beyond the usual 2t rule *(approx.)*, though it is still a non-standard request (risk 3).

**Datum.** z = 0 is the glass top surface at the port centre, which is 41.1 mm above the glass edge plane. The dome apex is at z = +13.9 and the glass edge at z = -41.1.

| Element | Radial extent (x along handle axis, mm from lid centre; y = width) | z range (mm) | Material | Note |
|---|---|---|---|---|
| Glass dome | x -152 to +152 (Ø304) | top +13.9 (apex) to -41.1 (edge); at the port centre 0 to -3.4 | Tempered soda-lime 3.2 mm | Ø68 port at r 46-114, glass top +9.4 (inboard edge) to -15.2 (outboard edge) |
| Silicone stepped rim | Ø304 to Ø316; seats at Ø260 / 280 / 300 | -38 to -56 | Pt-cured food-grade silicone (230 C) | Seals 26/28/30 cm pans. A 24 cm pan is not supported, because the port must sit inside the seal line |
| Clamp ring + dovetail rails | x 40 to 120, y ±42 | +8 to +16 (on the 19.7 degree slope) | PPS-GF40 (prototype: machined 6061, anodised) | Threads onto the port insert neck over a silicone gasket. Permanent. Carries the slide-lock rails |
| Port insert, D-split | x 44 to 116 | +14 to -35 | SS304, 0.6 mm, deep-drawn, welded septum at x 78-82 | Inboard half: make-up (16 cm2). Outboard half: fumes (16 cm2). Dishwasher with the dome |
| Wall-jet lip | x 46 to 80, outlet faces -x, 64 mm wide | -5 to -23 | SS304 | Outlet 11.5 cm2 |
| Fume deflector (solid) | x 80 to 118 | -21 to -35 (6-14 mm below the local glass underside) | SS304 | Side-entry slot 12 mm x about 130 mm = 15.6 cm2. Lowest point is about 6 mm above the glass edge plane, so it clears a full pan |
| Knit grease cassette | x 82 to 114 (D-shaped) | -12 to 0 | 3-layer SS304 knit in SS frame | Lifts out, dishwasher |
| Module nose (make-up bay) | x 30 to 84, y ±41 | shell edge +12 to +22 (10 mm shadow gap above the glass), top +30 | PBT-GF30 matte black | Make-up inlet about 169 mm x 10 mm = 16.9 cm2 |
| Grease tray + spout | x 80 to 186, y ±36 | spout -12 to +2; floor -12 (x 116-132) stepping to -20 (x > 136) | SS304 0.4 mm, drawn | Floor slopes 3 degrees to the spout, so drips return to the pan. Dishwasher |
| Lower shell over glass | x 84 to 152 | 4-7 mm above the glass surface (stepped) | PA66-GF30 + 0.05 mm Al foil reflector underneath | At x 136 glass is at -28.9 and shell bottom at -22: 7 mm gap |
| Filter cartridge, 10 degrees inclined | x 86 to 184, y ±36 | near end +2.5 to +28; far end -14.8 to +10.6 | Combi media (MERV 14 + 400 g/m2 carbon) in a PP frame with foam edge gasket | 24 pleats x 25 mm deep at 4 mm pitch: 0.086 m2 |
| Upper plenum | x 86 to 184 | filter top to +28 (0 widening to 17.4 mm) | (cavity) | Outlet section 72 x 17.4 = 12.5 cm2 |
| Top cover (filter door) | x 86 to 184 | +28 to +30 | PBT-GF30 matte, 2 magnets | Held down and sealed by plenum suction (-90 to -110 Pa) |
| Fan bay | x 184 to 256, y ±39 | -22 to +28 | PA66-GF30 + 5 mm PU acoustic foam lining (clean side) | 72 x 78 mm square box for a Ø60 wheel |
| Fan (production) | Ø60 wheel centred at x 220 | wheel -2 to +10 (12 mm blades); outer-rotor motor -12 to -2; inlet bell +10 to +16 | Wheel PA66-GF / PBT; 3-phase 1S motor | Eye Ø36. Prototype: 75 x 75 x 30 blower at z -18 to +12 in an 80 mm bay |
| Exhaust shadow gaps | x 186 to 254, both sides | -24 to -12 | (cavity) | 2 x 68 x 12 = 16.3 cm2, aimed down and outboard |
| Heat-shield skid | x 152 to 256 | -27 to -26.5 (3 mm air gap under the shell) | SS304 0.5 mm, bright | Flue-gas and radiation shield for the handle root |
| End cap (power) | x 256 to 278 | -24 to +30 | PC/ABS-V0 + light-pipe ring | 18650 across the width at z -10 to +8; PCB at +12; button flush at +30; USB-C on the end face under a silicone flap |

**Overall.** Plan 436 x 316 mm (from the far silicone rim at x -158 to the handle tip at +278). The handle projects 120 mm beyond the rim OD. Module 248 L x 82 W. Height from the pan rim contact (z about -48) to the module top (+30) is 78 mm. The glass apex is 55 mm above the glass edge plane. Grip section is 82 x 54 mm (prototype); about 82 x 46 mm with the production fan.

**Fit checks (est.).**

- Tray floor against the glass: at x 120 the glass is at z -18.6 and the floor at -12 (6.6 mm). At x 140 the glass is at -31.7 and the floor at -20 (11.7 mm).
- Filter far-end bottom (-14.8) against the tray floor (-20): a 5.2 mm dead-end plenum, which is fine because the flow there is about zero.
- Fan inlet: 12 mm above the bell to the cover gives π x 36 x 12 = 13.6 cm2.
- Cell (18.4 mm) in the 54 mm cap with the 1.6 mm PCB above it: fits.
- Below the glass, nothing at r < 46. The deepest point is the deflector at x 114 (z -35), 6 mm above the glass edge plane.

---

## 5. Flow areas, velocities and pressure budget

Flows are given as room-air L/s (mass basis). Exhaust temperature for a 250 W pickup, with auto mode capping it at about 70 C: about 70 / 67 / 53 C. Hot-side elements use the volume factor T/298 (1.15 / 1.14 / 1.09). Media resistance also includes the viscosity factor (T/298)^0.7.

| Section | Area cm2 | Velocity m/s at 3 / 5 / 7.5 L/s |
|---|---|---|
| Nose make-up gap | 16.9 | 1.8 / 3.0 / 4.4 |
| Make-up D-half | 16 | 1.9 / 3.1 / 4.7 |
| Wall-jet lip outlet | 11.5 | 2.6 / 4.3 / 6.5 |
| Deflector side entry (hot) | 15.6 | 2.2 / 3.7 / 5.3 |
| Fume D-half / knit (hot) | 16 | 2.2 / 3.6 / 5.1 |
| Pleat channel entry (24 x 1.4 x 72 mm, hot) | 24 | 1.4 / 2.4 / 3.4 |
| Media velocity (0.086 m2, hot) | 860 | 4.0 / 6.6 / 9.5 cm/s |
| Upper plenum outlet (hot) | 12.5 | 2.8 / 4.6 / 6.6 |
| Fan eye Ø36 (hot) | 10.2 | 3.4 / 5.6 / 8.0 |
| Exhaust gaps (hot) | 16.3 | 2.1 / 3.5 / 5.0 |

**Pressure budget** (est., Pa, clean). Turbulent losses scale as K x ½ρv². The media is laminar, with k = 9 Pa per cm/s (cold) for a MERV-14-class combi sheet *(approx.)*.

| Element | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| Make-up gap + D-half + wall-jet exit (K about 1.5 + 0.5 + 1.0) | 8 | 22 | 50 |
| Fume side entry under deflector + knit cassette | 5 | 13 | 28 |
| Lower plenum + pleat-channel (laminar, about 1.4 mm gaps) | 3 | 6 | 11 |
| **Combi media** (0.086 m2) | **45** | **66** | **91** |
| Upper plenum + fan inlet bell | 2 | 6 | 13 |
| Exhaust shadow gaps | 3 | 7 | 15 |
| **Total, clean** | **66** | **120** | **208** |
| Total, end of life (media x 1.6, knit x 1.5) | 94 | 160 | 270 |
| **Dome static pressure** (= make-up path) | **-8** | **-22** | **-50** |

The dome is below -5 Pa in every mode, so every rim gap draws inward. At -22 Pa a 3 cm2 rim leak draws about 0.6 x 3 cm2 x sqrt(2 x 22 / 1.2) = 1.1 L/s inward.

**Moisture** (0.3 g/s searing): exhaust dew point about 51 / 44 / 38 C. The filter sees about 16 / 32 / 40 % RH, low enough for carbon to keep working (carbon adsorption degrades above about 50 % RH).

---

## 6. Tilt-to-vent capture

When the cook lifts the handle, the lid pivots on the far rim. The underside height is h(x) = (x + 150) sin a + z_dome(x) cos a. Its maximum is where x / sqrt(R² - x²) = tan a, which gives x = 79 mm at a = 20 degrees and x = 133 mm at a = 35 degrees. **The trapped hot layer always pools at the port (r 46-114) or just outboard of it.**

With the make-up path short-circuited by the open gap, system resistance drops to about 155 Pa at 7.5 L/s. The fan at 8,000 rpm then reaches **about 9-10 L/s** (est.) against an 8-12 L/s plume, with the inverted-cup reservoir buffering the difference for a few seconds. Est. capture is 50-80 % during a 5-10 s stir, to be measured.

A centre-port lid tilted the same way puts its port 80-130 mm away from the apex, so the hot layer spills over the lifted rim. This is the strongest physics argument for the Sidecar, and it is unproven: risk 5.

The trigger is an accelerometer (tilt over 12 degrees, or lift detected). Boost starts within about 150 ms and drops back after 8 s level.

---

## 7. Fan

**Production:** custom Ø60 mm backward-curved, scroll-less plenum wheel (b = 12 mm, 9 blades, eye Ø36) on a 1S outer-rotor 3-phase motor wound for 3.0-4.2 V, so no boost converter is needed. The in-situ pressure coefficient is taken as ψ = dp / (ρ u²) = 0.40.

| Mode | Q | dp (clean) | Tip speed | rpm | Air power | Wire-to-air | Electrical | Bare dBA (duty law) | Installed dBA 1 m (est.) |
|---|---|---|---|---|---|---|---|---|---|
| Low | 3 L/s | 66 Pa | 12.7 m/s | 4,030 | 0.23 W | 20 % | 1.3 W | 42.8 | **36** (±4) |
| Normal | 5 L/s | 120 Pa | 17.0 m/s | 5,410 | 0.68 W | 24 % | 3.0 W | 50.2 | **43** (±4); 45.5 at end of life |
| Boost | 7.5 L/s | 208 Pa | 21.9 m/s | 6,980 | 1.71 W | 26 % | 6.7 W | 56.5 | **49.5** (±4) |
| Boost, loaded | 7.5 L/s | 270 Pa | 25.0 m/s | 7,960 | 2.2 W | 26 % | 8.6 W | 58.8 | 52 |
| Tilt boost | about 9.5 L/s | about 190 Pa | 25 m/s | 8,000 | about 2 W | | about 8 W | | about 52 (seconds only) |

Flow coefficient at normal is φ = Q / (u π D b) = 0.0057 / (17.0 x π x 0.060 x 0.012) = 0.15, which suits a BC wheel.

**Installed credit, -7 ±3 dB** *(approx., from K04 reasoning)*:

- -2 dB because the inlet side radiates only through the pleat pack.
- -3 to -4 dB from the lined fan bay, with the exhaust gaps pointing down and away so the handle body blocks line of sight to the cook's ear.
- -1 dB from silicone grommet isolation, so the glass is not driven as a sounding board.

**Prototype:** a catalog 12 V, 4-wire PWM 75 x 75 x 30 mm scroll blower *(approx.: about 6 L/s free air and 167 Pa shut-off at 4,000 rpm, 5,500 rpm variants)* on a boost converter. On this system curve it tops out at **about 4.7-5 L/s at about 48 dBA, 7-8 W** (wire-to-air about 9 %), the same limit C2 documents. That is enough to prove capture, fog and odour. It is not enough to prove the noise or the 7.5 L/s boost, which need the custom fan (risk 4).

---

## 8. Filter

**Cartridge:** 24 pleats x 25 mm deep x 72 mm wide at 4.0 mm pitch, giving 24 x 2 x 25 x 72 = **0.086 m2**. It is set in a 98 x 76 x 27 mm PP frame with a closed-cell silicone-foam edge gasket.

**Media:** one combi sheet (a composite of a meltblown MERV-14-class particulate layer and about 400 g/m2 activated carbon), about 1.4 mm thick. This is the media family used in carbon cabin filters.

- Carbon mass: 0.086 x 400 = **34 g**.
- Contact time through the carbon layer (about 1.2 mm) at 6.6 cm/s: **about 18 ms in normal**, 30 ms low, 13 ms boost. Competitors manage 3-6 ms.
- Particulate, single pass: about 75-85 % at 0.3-1 µm *(approx., MERV-14 class)*. It is not H11. An optional H11 + carbon "Pro" cartridge would add about 40 Pa at 5 L/s, which the custom fan has margin for (about 160 Pa, 3.6 W, about 45 dBA).
- Grease protection: the knit cassette and the deflector take splatter and droplets above about 10-20 µm. Sub-micron oil mist loads the media; the end-of-life rule is +60 % dp, which the firmware detects from rpm at a given current.
- Est. life 40-60 cooks (unverified). Replacement price $12.99 for two (COGS about $1.65 each).
- **Heat rule for the cartridge:** pleats are held by embossed media plus a PET-thread separator, with **no EVA hot-melt** (it softens at 80-90 C). The frame is bonded with polyamide hot-melt that softens above 150 C, and the frame is PP (HDT about 100 C), clear of the port by at least 6 mm.

**Prototype media:** cut a 98 x 72 mm section from a pleated **activated-carbon cabin air filter** (25-30 mm pleat depth is common *(approx.)*), keep its pleat spacing, and pot the edges into a printed frame with food-safe RTV silicone.

---

## 9. Power electronics

**Production** (one PCB, 48 x 20 mm, in the end cap):

- Cell: 1S 18650, 3.0-3.5 Ah tier-1 cell, about 12 Wh *(approx.)*, nickel-strip welded with an NTC taped to it.
- Charging: USB-C 5 V linear/switch charger at about 1 A, with JEITA charge inhibit above 45 C.
- Protection IC and dual MOSFET. Polyfuse.
- Motor drive: sensorless 3-phase BLDC driver IC driving the 1S motor directly (1.9 A in boost).
- Control: about $0.10 32-bit MCU, a 3-axis accelerometer (lift/tilt and "placed on pan" wake), and three NTCs (exhaust in the upper plenum, cell, handle-root shell).
- UI: one tactile button behind a flush silicone dome, and 4 LEDs into a light-pipe ring at the cap seam: the "halo". White means running, amber means filter, red means hot or flue.

**Firmware.**

- **Auto:** low by default. Speed rises to hold exhaust at or below 70 C (that limit is shared with C2).
- **Boost:** hold the button, or tilt the lid.
- **Flue warning:** if the shell-root NTC goes above 90 C, the halo pulses red ("lower the flame / rotate the handle away").
- **Hard cutoffs:** cell at 60 C discharge, 45 C charge.

**Runtime** (12.6 Wh x 0.9 usable = 11.3 Wh): low 8.7 h, normal 3.8 h, boost 1.7 h. In auto (about 3 W average) that is about 15 fifteen-minute cooks per charge.

**Prototype** (all Amazon/DigiKey modules, about 25 solder joints):

- TP4056 USB-C charger board with protection.
- XL6009-class 4 A boost module set to 12 V. An MT3608 is too weak for the blower's boost current.
- A 4-wire 12 V blower, PWM'd directly from the MCU.
- Seeed XIAO RP2040 (or ESP32-C3), MPU-6050 breakout, 3 x 10k NTC, one tactile switch, 3 WS2812 LEDs.
- A 18650 holder with a high-drain cell (about 10 A rated), because the boost converter draws about 2.5 A from the cell at 8 W.

---

## 10. Thermal strategy

- **Glass and port:** the dome reaches about 90-130 C from radiation. The cross-wash wall jet (5 L/s) cools its underside and keeps it fog-free above the 44 C dew point. Everything below or in the glass is stainless or silicone.
- **Module over the dome (x 84-152):** PA66-GF30 (HDT about 250 C, RTI about 140 C *(approx.)*), with a 4-7 mm air gap and an aluminium-foil reflector on its underside. Radiation through a bare gap would be about 690 W/m2 (glass at 120 C to shell at 40 C, ε 0.9). The foil (ε about 0.05) cuts it about 15x.
- **Nose:** washed from inside by 3-7.5 L/s of make-up air. That air is drawn from 10-20 mm above a hot dome, so it is pre-heated by an est. 5-8 C. This is an accepted cost; it also cools the glass top.
- **Filter:** in the exhaust stream, at 70 C or below in operation (auto cap). During heat soak, stagnant gas from the port side can reach the near end of the pack at about 100-120 C. This is why the cartridge has no EVA and the PP frame is kept 6 mm or more from the spout.
- **Fan:** downstream of the filter in the 53-70 C exhaust. The motor and bearing must be rated 85 C (production spec). The prototype blower is rated about 70 C *(approx.)*, so prototype tests are run in auto mode only.
- **Cell, the main point of this topology:**
  - It sits at x 256-278, 104-126 mm beyond the glass edge, behind a 2 mm wall, a 4 mm air gap and 3 mm foam from the fan bay.
  - Conduction from the 110 C port region along the PA66 shells (k about 0.35 W/mK, about 380 mm2 section, 150 mm long) is about 0.08 W.
  - In heat soak, with the fan off and the lid left on a hot pan, the cap has no hot gas flowing past it. Est. cell temperature stays below 40 C. A knob on top of a centre puck sits in the dome's own convection plume (about 40-60 C air) during soak.
- **Gas stoves:**
  - Make-up is taken about 90 mm inboard of the pan wall and 50+ mm above the rim, so no flue gas is ingested.
  - The rim seals.
  - **The handle root (x 152-200) sits about 20 mm above the pan rim, right where flue gas rises along the pan wall.** It is protected by the bright stainless skid plate with a 3 mm gap, the PA66-GF shell, the root NTC with its red-halo warning, and instructions to point the handle away from the flame side and use a burner no larger than the pan. This is the weakest thermal point of the concept (risk 1).

---

## 11. Assembly, attachment, cleaning, user experience

**Factory assembly order.**

1. Glass: silicone rim pressed on. Port insert down through the hole from below with a silicone gasket. Clamp ring threaded on from above and torqued. This assembly is permanent and dishwasher-safe.
2. Module lower shell: skid plate (screws), fan (three silicone grommets), cell plus PCB plus light pipe into the end cap, potted wire channel along the side wall, end cap ultrasonically welded or screwed with a gasket. The result is IPX4.
3. Drop in the grease tray, knit cassette and filter cartridge; close the magnetic top cover.
4. End-of-line test: current at three PWM points (fan health), and a blocked-inlet check (pressure detected through rpm).

**Attachment: "slide and click".** The module's underside has dovetail grooves that slide 8 mm inward onto the clamp ring's rails until a sprung detent clicks. A thumb release under the nose lets it slide back out.

- No rotation is needed, which suits a long body.
- When the lid is held by the handle, the joint carries about 0.55 N·m (0.7 kg of glass and rim acting 80 mm from the port). Two rails 70 mm apart take about 8 N each.
- Silicone lip seals on the module underside close the outside perimeter and the septum line against the port flange.

**Cleaning.**

- **After every cook:** slide the module off. Dome (with port insert) goes in the dishwasher.
- **Every 3-5 cooks:** lift the top cover, lift out the cartridge, then lift out the grease tray with the knit cassette, and put them in the dishwasher.
- **Module:** wipe only. Its interior sees only filtered air.

User-washable parts: 3 (dome assembly, tray, knit). The lead concept has 4.

**Using it.**

- **Place:** set the lid on the pan with the handle pointing toward you or to the side, away from other burners. The accelerometer and the rising exhaust NTC start auto mode. The button overrides.
- **Stir or flip:** lift the handle and the lid tilts back on its far rim like a canopy. Boost starts automatically and pulls from the apex where the fumes pool. The glass sits between the cook's face and the pan.
- **Remove:** lift by the handle. Wrist torque is about 1.9 N·m with the glass dome, about the same as holding a 1 kg skillet by its handle. A silicone thumb tab on the far rim lets the other hand steady it.
- **Park:** the lid rests on a counter on its rim with the handle level; it is stable because the CG is 74 mm off centre, well inside the rim.
- **On the pan:** stable. The module's tipping moment about the near rim of a 26 cm pan is 27 g·m against 94 g·m restoring.

**Drips.** The tray floor falls 3 degrees to the spout, so condensate and grease return through the fume half to the pan. Off the pan, the tray holds them.

---

## 12. Mass budget (est.)

| Item | g |
|---|---|
| Tempered glass dome 3.2 mm (cap area 2πRh = 821 cm2, less the hole) | 628 |
| Silicone stepped rim | 70 |
| Port insert + clamp ring + gaskets | 75 |
| Module shells (lower PA66-GF, top cover, end cap, internal walls, 1.8 mm) | 190 |
| Stainless skid plate | 30 |
| Grease tray + spout | 38 |
| Knit cassette | 15 |
| Filter cartridge | 45 |
| Fan (Ø60 wheel + outer-rotor motor + mount) | 40 |
| 18650 cell | 47 |
| PCB, wiring, LEDs, light pipe | 18 |
| Foam, magnets, fasteners, seals | 20 |
| **Total (glass dome)** | **about 1,216** |
| Option: PPSU dome, 2.5 mm (HDT about 207 C, food- and dishwasher-safe, amber tint) | about 850 |

The module alone is about 443 g, and the prototype about 520 g because of the 75 x 30 blower and the boost module.

---

## 13. Cost

**Production at 1k (est., ex-works):**

| Part | Material / process | $ |
|---|---|---|
| Glass dome Ø304 with off-centre Ø68 port | Tempered soda-lime, cut, bend, temper | 5.50 |
| Stepped rim | Silicone, compression or LSR moulded | 1.80 |
| Port insert | SS304, drawn + welded septum, lip and deflector | 2.20 |
| Clamp ring + gaskets | PPS-GF40 moulded + silicone | 0.90 |
| Lower shell | PA66-GF30, injection moulded | 1.60 |
| Top cover | PBT-GF30 matte, moulded + 2 magnets | 1.20 |
| End cap + light pipe | PC/ABS-V0 + PC, 2-shot | 0.70 |
| Skid plate | SS304, stamped | 0.60 |
| Grease tray + spout | SS304, drawn | 1.40 |
| Knit cassette | SS knit in SS frame | 0.60 |
| Filter cartridge | Combi media, pleated, PP frame | 1.65 |
| Fan | Custom Ø60 BC wheel + 1S BLDC motor (catalog 60 mm blower at 1k) | 5.00 |
| Cell | 18650, about 3.2 Ah + strip | 3.00 |
| PCBA | MCU, BLDC driver, charger, protection, accelerometer, 3 NTC, USB-C | 3.50 |
| UI | Button, LEDs, foam, fasteners | 1.10 |
| Assembly + EOL test | | 2.00 |
| Packaging | | 1.50 |
| **Total** | | **about 34.3** |

That is **about $34 at 1k** and **about $26 at 10k**. The main 10k savings are the fan ($3.20), PCBA ($2.60), glass ($4.60) and assembly.

Tooling is about $70k: rim $8k, port insert dies $12k, three shell moulds $30k, tray die $6k, filter frame $5k, cap and light pipe $5k, wheel $4k. The glass needs a bending mould only if the supplier's existing 304 mm dome does not fit.

Against a $79-89 MSRP, $34 is too high for the launch tiers at 1k. It becomes viable at 10k, or at $89-99. Cartridges, sold at about 7.9x COGS, carry the margin.

---

## 14. Honest weaknesses and top risks

**Weaknesses (accepted).**

- **Heavy and lever-armed:** about 1.2 kg with glass and about 1.9 N·m at the wrist, which is worse in the hand than any centre-knob design. PPSU brings it to about 0.85 kg and 1.1 N·m, but scratches and amber tint are the price.
- **Long:** 436 mm overall, and the handle can intrude on an adjacent burner or a pot handle. Storage is awkward: it is flat, but long.
- **Gas stoves:** the handle root sits in the flue-gas zone. It is shielded and monitored, not immune.
- **Pan sizes:** works on 26-30 cm pans only. On a 24 cm pan the port would be outside the seal.
- **Cost:** about $34 at 1k, above the $25-28 target. It needs 10k volume or a $89-99 price.
- **Fan:** the quiet, 7.5 L/s promise rests on a custom 1S fan. The off-the-shelf prototype tops out at about 5 L/s and 48 dBA, the same ceiling as C2.
- **Asymmetric looks:** one side has a handle, which is less "Ninja-iconic" than a centred halo knob. Some will see it as a pan, some as a gadget.

**Top risks (with the test that retires each).**

1. **Flue-gas heating of the handle root on gas.** Thermocouples on the shell, skid plate and end cap on 2.5 / 3.5 / 4.5 kW burners. Pass: shell below 120 C, cell below 45 C.
2. **Wrist torque and balance acceptance.** Five-user handling test against a knob lid. Fallback: PPSU dome, or move the port to r = 70 (shorter handle, but the port must then sit inside a 26 cm seal).
3. **Glass supplier acceptance** of an off-centre Ø68 pre-temper hole 38 mm from the edge on a 19.7 degree slope. Request quotes from two lid factories in week 1, plus a breakage-rate sample of 20.
4. **Custom fan** reaching 5 L/s at 120 Pa below 3.2 W and 43 dBA. Get a 60 mm BC wheel printed (SLA) and mount it on a hobby 1S outer-rotor motor (gimbal/drone class) for an early bench curve.
5. **Side-port flow pattern and tilt capture:** whether the cross-wash covers the far side, and whether tilt boost really captures 50-80 %. Smoke-pencil and theatrical-fog tests in a clear dome, plus a 2-D CFD run.
6. Grease loading of a single combi media without a dedicated pre-filter. Bacon and stir-fry soak tests, tracking dp against cook count.

---

## 15. Prototype plan (about 6 weeks, about $700-900)

1. **Week 1:**
   - Order a 3 mm PC dome (Ø304, 55 mm rise), vacuum-formed by a local or online thermoforming shop over a printed or MDF buck. Drill the Ø68 port at r = 80 yourself.
   - Request quotes for 10 tempered samples with the off-centre hole from two Alibaba lid factories ($200-500).
   - Buy a 30 cm silicone-rim universal lid (Amazon) and cut its rim off for the seal.
2. **Week 1-2:**
   - Port insert: CNC-machined 6061 (anodised) or 316 from an online CNC service, with the septum, lip and deflector (about $80-150).
   - Clamp ring: printed PA-CF, or machined.
   - Grease tray: laser-cut and bent 0.5 mm 304 from an online sheet-metal service, sealed with food-safe RTV.
   - Knit: cut from a stainless range-hood knit filter.
3. **Week 2:**
   - Module shells: MJF PA12 (HDT about 175 C *(approx.)*) from an online print service, in three parts (lower shell, top cover, end cap).
   - Skid plate: bent 304 sheet.
   - Foil tape reflector under the over-glass floor.
4. **Week 2-3, electronics:** 75 x 75 x 30 4-wire blower (DigiKey), XL6009 boost, TP4056-C board, XIAO RP2040, MPU-6050, three 10k NTCs, button, three WS2812, high-drain 18650 plus holder. About 25 solder joints. Firmware in Arduino: auto, boost, tilt, thermal limits.
5. **Week 3:** filter. Cut and pot carbon cabin-filter media into a printed PETG frame (prototype only) with RTV.
6. **Week 3-6, tests:**
   - dp and flow with a hot-wire anemometer at the exhaust gaps and a $30 differential manometer at the dome.
   - Fog and smoke visualisation.
   - Bacon and salmon sear odour panel against no-lid and V1.
   - dBA at 1 m with a phone app calibrated against a $30 meter.
   - Thermocouples on the cell, filter and handle root on induction and on a gas burner.
   - Tilt-capture fog test.
7. **In parallel:** an SLA-printed Ø60 BC wheel on a 1S hobby outer-rotor motor plus ESC for the production fan curve.

Decision gate at week 6: if the flue test (risk 1) or the wrist-torque test (risk 2) fails, fold the learning (inclined rectangular filter, tilt-boost logic, end-cap battery) back into a centred layout.

---

## 16. Why it wins, and where it does not

Against the lead concept and C2, the Sidecar is the only layout that:

- leaves the **centre of the dome free** (55 mm headroom, unobstructed view),
- is **about 45 mm lower** overall,
- puts the **cell structurally out of the heat-soak zone**,
- turns the unavoidable lift-to-stir into a **geometric capture advantage**, since the tilt apex sits on the port,
- and uses the **cheapest filter format**: a flat rectangular pleat pack giving about 0.086 m2 and about 18 ms of carbon contact.

It does not win on mass, wrist feel, footprint, gas-stove robustness or cost at 1k. If the founder values "looks like a Ninja lid, lifts like a lid" above all, the centred puck stays the better bet. Even then, three Sidecar ideas carry over: the end-cap battery thinking, the tilt-triggered boost, and the inclined rectangular pack.
