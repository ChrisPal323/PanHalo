# PanHalo prototype P1: architecture (for the lead engineer's review)

Date: 24 November 2026. Status: complete draft for the lead's review (sections 1 to 9). Nothing in it has been built, quoted or measured. Section 9.1 lists every decision that needs the lead or the founder.

Inputs: `proto/PROTO_BRIEF.md` (sections 1 to 7, with the lead's rulings of section 7), `proto/research/R1_jlc_processes.md`, `proto/research/R2_bought_parts.md` and `bought_parts.csv`, `cad/PARAMS_v4.md`, `cad/out_v4/checks.txt`, `docs/V2_lead_decisions.md` sections 10 to 12, `docs/electronics.md` (Part A and Part B), `analysis/model/results/v2_fix.md`, `research/P01_fans_web.md`, firmware 0.4 (`firmware/panhalo_proto/panhalo_proto.ino`) and the board tool chain (`proto/pcb/TOOLING.md`). No web search was made for this document.

Calculation behind section 4: `proto/docs/P1_airpath_check.py` (run it with `python3`).

**How facts are tagged here**

| Tag | Meaning |
|---|---|
| [R1], [R2] | From the two research reports of this phase; their own source tags apply |
| [V4] | CAD V4 as built (`cad/out_v4/checks.txt`, `cad/PARAMS_v4.md`) |
| [model] | The 1-D air-path model (`v2_fix.md`) or this document's script built on it |
| (est.) | An estimate or a calculation made here |
| UNCONFIRMED | A fact nobody has checked: it is on the check list in section 9 |

Every pressure, flow, speed, temperature, power, mass and price below is an estimate.

---

## 1. P1 in one page

**What P1 is.** P1 is the first PanHalo you can hold: the V2 lid rebuilt from parts that JLC makes and parts you can buy, so that it can be ordered now, screwed together at a table and switched on. It keeps the V2 air path, because that is what the simulations support:
- fresh air comes in at the foot of the drum, goes down the hub and leaves through a 2.0 mm slot that washes the inside of the dome;
- fumes go in through the perforated cone in the basket, then through a flat pleated filter, a carbon block and the fan;
- clean air leaves through a seam round the drum, aimed 30 degrees up.

The flow areas of CAD V4 are kept, except where section 3.7 lists a change.

**How P1 differs from the design on the review page, and why.**

| On the review page (V2) | In P1 | Why |
|---|---|---|
| Glass dome | Clear polycarbonate machined by JLCCNC, with a flat flange at its edge and a 99 mm hole instead of 92 mm | Glass can only come from a lid factory; the larger hole lets the hub clamp with a printed thread |
| Moulded silicone rim with a steel trim | Flat ring of bought silicone sheet, clamped between laser-cut aluminium rings; the dome is clamped by its flange, with no holes for screws in the plastic | No JLC material survives a pan rim; screws in polycarbonate crack it |
| Custom 80 mm fan wheel in a 27 mm drum | **Module B:** a bought 75 mm blower in a drum about 28 mm taller | It is the only fan that can be bought with a datasheet today; the drum grows because the square blower needs a plenum above it to spread its one-sided jet round the seam |
| (same) | **Module W:** the V2 wheel, printed, on a bought hobby motor | It is the product's fan. It is a documented second order (section 2.4): no motor could be confirmed from here |
| Thin stainless basket, 71 g | Printed 316L stainless with 1.5 mm walls, about 306 g | JLC advises 1.5 mm walls for printed metal (ruling 7) |
| Rigid-flex head board and a Ø33 fan board | Two plain JLC-assembled boards joined by one 12-way plug-in cable, plus a thumbnail-size sensor board | Plug-in assembly with no soldering |
| Grip head Ø74 × 23 mm | Grip head Ø86 × 29.5 mm, neck Ø56 × 15 mm (est.) | The bought battery pack is 71 mm long with stiff leads, and the screw terminals are tall |
| Lid about 1,095 g | About 1.8 kg (est.) | Metal rim rings and the printed metal basket |

**What P1 does not try to show** (ruling 10):
- the V2 noise and runtime with Module B: about 55 dBA at Medium instead of 47, about 1.3 h of continuous Medium instead of 2.7 h, about 5 cooks per charge instead of 9 (estimates);
- High at the full 6 L/s with Module B: it reaches about 4.7 L/s;
- the glass dome, the production silicone rim, dishwasher life;
- food safety: no JLC material has a food-contact statement. Food cooked under P1 is for tests, not for eating.

**What you order from JLC (one order per JLC site; section 2 has every part):**
- **JLCCNC machining:** the polycarbonate dome (ask for the quote first, before anything else is ordered: ruling 6), two acetal cartridge caps (2.0 and 1.5 mm nozzles), the frosted acrylic light-ring segments, the aluminium plate under the power board.
- **JLCCNC sheet metal:** the aluminium seat ring, two silicone clamp bands and the dome clamp ring; the stainless fan guard, thermostat clip and mesh retainer; cutting templates.
- **JLC3DP:** the nylon (MJF) parts (hub, clamp nut, chimney, filter frame, drum top, Module B lower drum, neck, head shell, top cap, button, small clips, pleating press), ordered twice for spares; the printed stainless basket and a hole test coupon.
- **JLCPCB:** the head board (two sides assembled), the power board and the cartridge sensor tab (one side), two assembled copies of each.

**What you buy elsewhere:** the blower (order it first, with two spares), the battery pack, two temperature probes, the fire thermostat, the silicone sheet and cord, filter media, the carbon block, magnets, mesh cloth, the inter-board cable, M3 stainless screws and nuts, a few consumables, and the tools (section 2.5).

**What you do with a screwdriver:** cut the silicone ring with the metal ring as the template; fold and cut the filter pack on the printed press; core the carbon plug; screw the rim stack, the dome and the hub together; build the cartridge; set the blower in its drum; screw the wire ends of the blower, battery, thermostat and sensor cable into plug-in terminals; plug the two cables; screw the neck and head on; flash the firmware over USB-C. No soldering. Section 6 gives every step with its tool and the checks at first power-on.

**The gates before you pay JLC** (section 7 explains each): G1 dome quote accepted; G2 blower in hand (or confirmed with a date) and its STEP model downloaded; G3 battery pack measured; G4 the hole coupon or JLC's written answer on 316L walls and holes; G5 the parts check on JLCPCB on the day of ordering; G6 filter media thickness and resistance checked.

---

## 2. The part list

### 2.1 Names and numbers, to be used from now on

- **Made parts:** `M-<group><nn>`. Groups: **D** dome and rim; **H** hub and clamp nut; **C** cartridge; **K** basket; **T** top assembly (the parts above the fan that both fan modules share); **F** fan-module parts (F0x common to both modules, FB Module B, FW Module W); **G** grip head; **E** circuit boards; **X** tools, templates and jigs.
- **Bought parts:** `BP-nn`. BP-01 to BP-27 keep the numbers of `proto/research/bought_parts.csv`; this document adds BP-28 onward and changes three rows (2.5).
- **Spares and variants:** a letter after the number (M-C01b is the 1.5 mm-nozzle cap).
- **Files:** `P1_<number>_<short-name>_r<rev>` (for example `P1_M-D01_dome_r1.step`, `P1_M-E02_power-board_r1/`). Every drawing, order sheet, CAD body, board reference and assembly step uses these numbers.
- **Board designators** carry the board number: `E1-U1` is U1 on the head board.

### 2.2 Fit classes used in the tables

| Class | Meaning | Value | Source |
|---|---|---|---|
| **S** | Static fit between MJF parts, or MJF to a bought part | 0.3 mm per side | [R1] 0.2-0.4 |
| **M** | Moving fit in MJF (bayonets, button, threads' flanks) | 0.6 mm per side | [R1] |
| **T** | Printed coarse thread, MJF to MJF | pitch 3.0 mm, depth 1.2, 0.35 mm radial clearance, rounded crest | [R1] 6.1 |
| **L** | Located fit on a machined part | 0.1-0.2 mm per side, toleranced on the drawing | [R1] ISO 2768-m plus callouts |
| **C** | Critical machined dimension | ±0.05 mm on the PDF drawing | [R1] |
| **P** | Press fit into MJF with crush ribs | three ribs, 0.3 mm interference | (est.) |
| **G** | Gasket squeeze set by a hard stop | 20-30 % of the silicone's thickness | (est.) |
| **K** | Clearance round a bought part whose drawing is not confirmed | at least 1.5 mm, taken up by foam or silicone pads | [R2] 1.5 |
| **X** | Sheet-metal hole for an M3 screw | Ø3.4 mm | [R1] 6.4 |
| **N** | Captive M3 nut pocket in MJF | 5.8 mm across flats, depth nut + 0.3 | [R1] 6.1 |

### 2.3 Made parts (custom)

Masses are estimates from the sizes in section 3 (MJF PA12 1.01 g/cm³, POM 1.41, PC 1.20, PMMA 1.19, 5052 2.68, 6061 2.70, 316L 7.9). "Order" is 1 (the first order) or 2 (Module W, section 2.4).

**D: dome and rim**

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits |
|---|---|---|---|---|---|---|---|
| M-D01 | Dome | JLCCNC machining, clear polycarbonate, from a block about 310 × 310 × 80 mm | Both faces polished clear (mechanical polish; vapour polish only with an anneal after) | 275 g | Hub M-H01 and nut collar M-H02 at the hole; dome gaskets on the seat ring | Clamped: by the hub and nut at the hole, by the clamp ring M-D05 at the flange. **No screw holes in the PC** | Hole Ø99.0 +0.2/0 on the nut collar Ø98.0 (class L, 0.5 radial); wall 3.0 ±0.2; flange flatness 0.3 (class C on the drawing); rest ISO 2768-m |
| M-D02 | Seat ring | JLCCNC laser cut, 5052, 2.0 mm | Deburred; anodise or bead blast only if offered | 264 g | Silicone ring above the pan rims; dome gasket and flange | 12 screws at r 117.5 and 16 at r 165.5 (section 3.4) | Holes class X; profile ±0.2 [R1] |
| M-D03 | Inner silicone clamp band | JLCCNC laser cut, 5052, 1.5 mm, r 112-123 | Deburred, edges broken | 33 g | Underside of the silicone ring | The 12 inner screws | X |
| M-D04 | Outer silicone clamp band | JLCCNC laser cut, 5052, 1.5 mm, r 162.5-168 | as M-D03 | 23 g | Underside of the silicone ring | The 16 outer screws | X |
| M-D05 | Dome clamp ring | JLCCNC laser cut, 5052, 1.5 mm, r 138.5-168 | as M-D02 | 114 g | Upper dome gasket over the flange; spacers BP-29 | The 16 outer screws, lock nuts on top | Inner edge about 1.5 mm clear of the dome's curved surface at its level (it keeps the dome centred within about ±1.5 mm and lets it grow) |
| M-D06 | Fall-back air holes (feature of M-D01, not a part) | 12 × Ø10 at r 118, edges broken R0.5, taped shut with polyimide tape | - | - | - | - | Lead decision 10.7; to be confirmed (issue 9) |

Cut by you from bought sheet, with the metal ring or a template as the knife guide: silicone ring (BP-07, 3 mm, r 112-168), two dome gaskets (BP-08, 1.6 mm: the lower one r 136.5-151, the upper one r 138.5-151, which clears the dome's curved surface), hub gaskets G1 and G2 (BP-08).

**H: hub and clamp nut**

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits |
|---|---|---|---|---|---|---|---|
| M-H01 | Hub (flange, sleeve with external thread, well with three L-slots and leaf springs, six ribs, three bayonet lugs for the drum) | JLC3DP MJF PA12, black (PA12S-HP, or PA12-HP dyed) | Matte as printed | 20 g | Dome (gasket G1), nut M-H02 (thread), cartridge chimney M-C03 (ears), lower drum hooks | Thread to the nut; the cartridge and drum by bayonets | Thread class T; L-slots class M; drum lugs class M (0.6) |
| M-H01b | Hub as M-H01 with leaf springs 30 % stiffer (printed in the second MJF set; risk R-08) | as M-H01 | as M-H01 | 20 g | as M-H01 | as M-H01 | as M-H01 |
| M-H02 | Clamp nut (internal thread, collar that fills the dome hole, six posts at r 58, lip under the dome) | JLC3DP MJF PA12, black | Matte | 18 g | Hub thread; dome (gasket G2); posts face the cartridge cap | Screws on the hub until its collar stops on the hub flange underside (hard stop, class G for G1 + G2) | T; collar to dome hole class L; posts 0.7 mm clear of the cap [R1] |

**C: cartridge** (the cap, chimney and frame are reusable test parts; the pack and carbon are made by you)

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits |
|---|---|---|---|---|---|---|---|
| M-C01 | Cartridge top cap, 2.0 mm nozzle (slot-floor cone, nozzle lip, 12 ribs, skirt with 3 key ribs, 3 snap fingers and an O-ring groove, 3 tapped M3 holes for the chimney and 3 for the frame) | JLCCNC machining, POM (acetal copolymer), black or natural | As machined, edges broken | 35 g | Dome (ribs touch it), chimney, frame, basket (keys, fingers, O-ring) | Screws into its own tapped holes | Rib height above the lip crest 2.00 ±0.05 and lip radius class C; walls ≥ 1.5 [R1] |
| M-C01b | Same with a 1.5 mm nozzle (crest 0.5 mm higher, ribs 0.5 mm shorter; lead 12.5 item 11) | as M-C01 | as M-C01 | 35 g | as M-C01 | as M-C01 | as M-C01 |
| M-C03 | Chimney (tube Ø70, three bayonet ears, three magnet bosses at the top, crush ribs for the carbon, bottom flange) | JLC3DP MJF PA12, black | Matte | 7 g | Hub well (ears), cap (flange), carbon plug, magnets | 3 × M3 × 6 into the cap, through a 1.6 mm silicone gasket | Ears engage 1.5 mm, class M; carbon in crush ribs class P; magnet pockets class P |
| M-C04 | Filter frame Ø146 (wall, bottom flange, comb ribs at the 3.0 mm pleat pitch, stiffening ribs; its lower edge is the G10 face on the basket ledge) | JLC3DP MJF PA12, black | Matte | 7 g | Pleat pack (potted), cap skirt, basket ledge | 3 × M3 × 8 into the cap through a 1.6 mm gasket | G10 land 2.0, gap under 0.5 after ribbing (class S flatness checked on arrival) |

**K: basket**

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits |
|---|---|---|---|---|---|---|---|
| M-K01 | Basket: drum Ø148 inside, flange, perforated cone r 50→41 (717 holes Ø1.5 on 2.0 pitch), solid dish Ø82, ledge (G10), internal bead for the cap's snap fingers, three key notches | JLC3DP SLM 316L, **walls 1.5 mm** thickened outward (inside shape as V4) | Printed hem down so supports land on the dirty side; bead blast; passivate at home (citric acid) | 306 g (V4: 71 g) | Cap M-C01 (fingers, keys, O-ring), frame (ledge), mesh sleeve and retainer | Snaps onto the cap (pulled off by hand) | Holes modelled at Ø1.5, accepted if the open area is 12.0 cm² or more and no hole is over 2.0 mm; bead to finger class S |
| M-K02 | Mesh retainer (split spring ring) | JLCCNC laser cut, 304, 0.5 mm | Deburred | 3 g | Groove inside the basket above the cone | Springs into the groove | - |
| M-K03 | Hole test coupon: a 40 × 30 mm plate at 38 degrees with three rows of the cone's holes, printed in the basket's orientation | JLC3DP SLM 316L, 1.5 mm | As the basket | 15 g | - | - | Ordered before the basket (gate G4) |

**T: top assembly (shared by both fan modules)**

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits |
|---|---|---|---|---|---|---|---|
| M-T01 | Drum top: cap band with R4 edge, the seam's upper wall at 30 degrees, four struts that set the seam width, top skin with the plate seat and a Ø46 opening, exhaust-probe clip boss | JLC3DP MJF PA12, black | Matte; seam walls dark as printed | 25 g | Lower drum (spigot and strut stop faces), plate, neck | 6 × M3 into captive nuts in the lower drum; plate and neck by M3 into its own captive nuts | Spigot to lower drum class S; strut length sets the seam (one part) |
| M-T02 | Aluminium plate Ø54 × 3.0 (3 tapped M3 for the board, 4 Ø3.4 to the drum top, Ø8 wire hole, 2 tapped M3 for the thermostat clip, optional central counterbore for Module W) | JLCCNC machining, 6061-T6 | Anodised if offered; insulated from the board anyway (gap pad, nylon washers) | 19 g | Drum top (1.6 mm gasket), power board (gap pad), thermostat (underside) | 4 × M3 × 8 into the drum top's captive nuts | Tapped holes on the drawing; flatness 0.1 under the board (class C) |
| M-T03 | Thermostat clip | JLCCNC laser cut, 304, 0.5 mm, formed by hand on a printed former, or MJF | Deburred | 1 g | KSD9700 on the plate underside | 2 × M3 × 5 into the plate | - |
| M-T04 | Neck Ø56 × 15, wall 2.0, bottom flange, top ring, cable slot | JLC3DP MJF PA12, black | Matte | 12 g | Drum top, head shell | 4 × M3 down into the drum top; 4 × M3 from the head into the neck's captive nuts | S |
| M-T05 | Exhaust-probe clip (holds the glass bead in the seam entry) | JLC3DP MJF PA12 (or SLA JLC Temp Resin) | - | 1 g | Drum top boss | Snap | - |

**F: fan modules**

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits | Order |
|---|---|---|---|---|---|---|---|---|
| M-F01 | Fan guard Ø74, Ø4 holes on a 4.8 mm hexagonal pitch (as V4) | JLCCNC laser cut, 304, 0.5 mm | Deburred | 4 g | Deck of either lower drum | Clamped between the deck and a printed ring, 3 × M3 | - | 1 (two made) |
| M-FB01 | Lower drum, Module B: skirt and shadow-gap edge, deck with the blower's inlet spigot and the sensor-tab pocket, bayonet hooks for the hub lugs, drum wall and the seam's lower wall (30 degrees, lower lip), collector lobes and the plenum over the blower, blower pads, six captive-nut bosses for the drum top | JLC3DP MJF PA12, black | Matte | 61 g | Hub (hooks), drum top, blower, guard, sensor tab | Bayonet to the hub (30 degree turn, detent); drum top screwed on | Hooks class M (0.6); blower class K on its body, class S on its inlet ring | 1 |
| M-FB02 | Blower hold-down bars (two) | JLC3DP MJF PA12 | - | 3 g | Blower top face (through silicone pads), bosses in the collector | 2 × M3 each into captive nuts | K | 1 |
| M-FB03 | Outlet spreader arc, about 50 % open (optional; fitted only if test A7 shows the seam weak on the far side: risk R-05) | JLC3DP MJF PA12 | - | 3 g | Deck, in front of the blower's outlet | 2 × M3 into captive nuts | S | 1 |
| M-FW01 | Lower drum, Module W (bellmouth, motor spider, the same deck, hooks, seam wall and drum-top interface as M-FB01) | JLC3DP MJF PA12, black | Matte | 45 g | Hub, drum top, motor, wheel, guard, sensor tab | as M-FB01 | as M-FB01; wheel to bellmouth 1.0 mm or more (lead 9.8) | 2 |
| M-FW02 | Fan wheel, V2 geometry (section 3.5), two copies | JLC3DP MJF PA12, black | Matte; balanced by hand | 14 g | Motor through M-FW03 | Hub adapter screws | Tip to collector 17 mm or more [V4] | 2 |
| M-FW03 | Hub adapter (motor-specific) | JLCCNC machining, 6061 or POM | - | 3 g | Motor bell or shaft, wheel | M3 or M2 per the motor | C on the bore | 2 |
| M-FW04 | Module W driver board (section 5.9) | JLCPCB with assembly | - | 6 g | Power board port J-W | 7-way cable | - | 2 |

**G: grip head**

| No. | Part | Process, material | Finish | Mass | Mates with | Fastened by | Fits |
|---|---|---|---|---|---|---|---|
| M-G01 | Head shell Ø86 × 29.5: floor with the battery cradle ribs and cable slot, side wall with the USB-C opening, four board bosses, seat for the light-ring segments with three black dividers | JLC3DP MJF PA12, black | Matte | 35 g | Neck, head board, pack, light ring, top cap | 4 × M3 down into the neck; board on 4 × M3 | USB-C opening = socket + 0.3 per side; board located by bosses, not by the opening [R1] |
| M-G02 | Service top cap (holds the button; lifts off to reach the battery, BOOT and RESET) | JLC3DP MJF PA12, black | Matte | 12 g | Head shell | 3 × M3 into the shell's captive nuts | S |
| M-G03 | Button cap Ø44 with a post onto the tactile switch and a travel stop | JLC3DP MJF PA12, black | Matte | 4 g | Top cap opening, tactile switch E1-SW1 | Captive between the top cap and the board | Gap 0.6 per side (class M) |
| M-G04 | Light-ring segments (three arcs on the 45 degree chamfer, r 39-43) | JLCCNC machining, cast PMMA | Frosted by bead blast | 4 g (three) | Head shell dividers; LEDs below | Trapped between the shell and the top cap | 0.2-0.3 clearance [R1] |

**E: circuit boards** (section 5)

| No. | Board | Process | Size | Mass with parts | Order |
|---|---|---|---|---|---|
| M-E01 | Head board | JLCPCB, 2 layers, 1.6 mm FR-4, ENIG; **Standard assembly, both sides** | Ø82 disc | 15 g | 1 (5 made, 2 assembled) |
| M-E02 | Power board | JLCPCB, 2 layers (4 if the board job needs it for the boost), 1.6 mm, high-Tg FR-4 (TG155 or higher) if offered, ENIG; Economic assembly, top side only | Ø50 disc | 12 g | 1 |
| M-E03 | Cartridge sensor tab | JLCPCB, 2 layers, 0.8 mm; Economic assembly | 8 × 24 mm | 1 g | 1 |
| M-FW04 | Module W driver board | JLCPCB, 2 or 4 layers; Economic assembly | about 25 × 35 mm | 6 g | 2 |

**X: tools, templates and jigs** (all order 1)

| No. | Item | Process, material |
|---|---|---|
| M-X01 | Filter-disc cutting guide Ø138 with a knife edge | JLCCNC laser cut, 5052, 1.5 mm |
| M-X02 | Pleating press: male and female combs at 3.0 mm pitch and 10 mm depth, 170 mm wide, plus a holding comb that keeps the pitch while the pack is potted | JLC3DP MJF PA12 |
| M-X03 | Gasket templates: G1, G2, dome gaskets, chimney and frame gaskets, plate gasket, grommet | JLCCNC laser cut, 5052, 1.5 mm, one sheet |
| M-X04 | Carbon coring jig (holds the 100 × 100 mm block square under the hole saw) | JLC3DP MJF PA12 |
| M-X05 | Seat-ring punch guide (the seat ring M-D02 is itself the silicone template; this small guide centres a leather punch in each screw hole) | JLC3DP MJF PA12 |

### 2.4 Module W: why it is a documented second order

The lead's ruling 7.1 asks for Module W in the first order if it can be made safe to order. On the facts available it cannot, for three reasons:
1. **No motor is confirmed.** None of the earlier reports gives a motor with a datasheet that covers 80 C air and a 120 C soak (magnet grade, bearing grease), a speed signal and certain dimensions. The only candidates on record are a 2212 hobby outrunner with an ESC (P01: its six-step drive whines), a surplus Nidec 24H (too slow at 12 V: about 3,000 rpm) and gimbal motors (2,600 rpm at 12 V). Common hobby outrunners that are fast enough are 18-20 mm long with a 10 mm prop shaft, so the drum cannot stay at the V2 size (section 3.5).
2. **The driver depends on the motor.** A sensorless field-oriented driver chip that the ESP32 configures over I²C (TI MCF8316 class) suits any of these motors, but its settings and its current rating follow the motor actually bought, and its stock at JLC is UNCONFIRMED.
3. **The printed wheel's curve is unknown.** The firmware needs 30 % speed headroom over the design speed (ruling 7.1) to cover it: about 8,700 rpm (est., section 4.4).

So P1 ships with Module B, and **the first order already carries everything Module W needs that has a long lead time or that the boards must provide**:
- the power board's Module W port (12 V, enable, PWM, speed signal and I²C) and the 12-way cable that brings I²C down from the head;
- the firmware's Module W profile (closed-loop speed, 30 % headroom, the driver's register set written at start-up);
- the shared top assembly, hub, cartridge, basket and dome: Module W's lower drum fits the same hub and the same drum top.

**Order 2** (about 1 to 2 weeks after the motor arrives): the motor (bought first, measured), M-FW01 to M-FW04, and a 7-way cable. Section 8 gives the job.

### 2.5 Bought parts

Links, prices, second sources and the facts behind each row are in `proto/research/bought_parts.csv` and R2. This table says how P1 uses each one and what changes.

| No. | Part (R2 choice) | P1 use | Qty | Change made here |
|---|---|---|---|---|
| BP-01 | Same Sky CBM-7530BF-160-540-22 blower | Module B fan | 3 (1 + 2 spares) | None. **Order first.** Download its STEP model before CAD freezes M-FB01 (gate G2) |
| BP-02 | San Ace B97 9BMB12P2K01 | Not used (ruling 7.1) | 0 | - |
| BP-03 | BatterySpace 1-cell pack, LG 18650HG2, 15 A protection, 6 in of 16 AWG | Cell, in the head | 3 (2 + 1 spare) | Ask BatterySpace to tin the wire ends; measure the pack before CAD freezes M-G01 (gate G3) |
| BP-04 | 100K B3950 glass-bead probe, PTFE leads, 1 m, 2-pin XH-type plug, 5-pack | Exhaust probe (power board) and cell probe (head board) | 1 pack | Check the plug is a JST-XH housing (2.50 mm pitch) before the board headers are fixed |
| BP-05 | Pleat media | **Route (b) is the baseline:** flat media folded on the press M-X02 at 3.0 mm pitch (ruling 7.2). Media rule: 46 Pa or less at 5.3 cm/s as a flat sheet, never glass-fibre H13, 0.6 mm thick or less at 3.0 mm pitch (est.) | enough for 6 packs (about 1.0 m × 0.15 m each) | Route (a), a custom mini-pleat sample, is an optional parallel enquiry only |
| BP-06 | KLC honeycomb carbon 100 × 100 × 20 mm | Carbon plug Ø66 × 20, cored with BP-23 in jig M-X04 | 4 blocks | The CAD takes 20 mm (ruling 3) |
| BP-07 | RS PRO translucent silicone sheet 1 m × 1.2 m × 3 mm | Silicone ring of the rim (r 112-168) | 1 sheet | None |
| BP-08 | Zoro FDA silicone sheet 1/16 in (1.6 mm) | Dome gaskets, G1, G2, chimney, frame and plate gaskets, grommet, blower pads | 3 sheets | Quantity raised from 2 (the two dome gaskets need 305 mm squares) |
| BP-09 | Zoro silicone cord 1/8 in | O-ring on the cap skirt (joined with BP-21) | 2 | None |
| BP-10 | Littelfuse 59140 reed sensor | **Replaced** by the sensor tab M-E03 (section 5.7) | 0 | Fallback only |
| BP-11 | K&J N42SH magnets | Three in the chimney bosses | 10 | **Size changed** to 1/8 × 1/16 in (3.18 × 1.59 mm) N42SH discs, rated 150 C (K&J part number UNCONFIRMED); the 1/4 in disc does not fit the chimney wall |
| BP-12 | KSD9700 150 C, normally closed, plastic body | Fire cut-out under the plate | 9 (5 × 150, 2 × 140, 2 × 160 C) | Position: on the plate underside in the plenum gas (section 3.3) |
| BP-13 | XKB TS-1187A-B-A-B tactile switch (LCSC C318884) | User button, BOOT, RESET (fitted by JLC) | - | None |
| BP-14 | HRO TYPE-C-31-M-12 USB-C (LCSC C165948) | Head board (fitted by JLC) | - | Mounted on the head board's underside (section 5.3) |
| BP-15 | JST-XH 10-way cable | **Replaced by BP-35** (12-way) | 0 | Two more wires: I²C and a switched 3.3 V |
| BP-16 to BP-19 | M3 A2 screws, countersunk screws, nuts, lock nuts, washers | Everything | 2 × the CAD count | Lengths confirmed for the rim: M3 × 12 (inner circle) and M3 × 20 (outer circle) socket heads |
| BP-20 | Neutral-cure RTV (DOWSIL 3145 or RTV162 class) | Potting the pleat-pack edges into the frame | 1 | None |
| BP-21 | Momentive RTV108 | Joining the O-ring cord | 1 | None |
| BP-22 to BP-27 | Tools, consumables, safety kit | Section 6 | 1 set | None (BP-39 to BP-41 added below) |
| **BP-28** | 304 stainless woven wire cloth, 40 mesh, about 0.18 mm wire, 150 × 300 mm or larger | Two-layer flame-trap sleeve in the cone, held by M-K02 | 1 | New (R1 names the cloth; no product confirmed: UNCONFIRMED) |
| **BP-29** | Round spacers for M3, aluminium or stainless, Ø6 × 5.0 mm | Rim outer circle, between the seat ring and the clamp ring | 20 | New |
| **BP-30** | Thermal gap pad, electrically insulating, 0.5 mm, rated 150 C or more; and a 1.5 mm pad | 0.5 mm: power board on the plate. 1.5 mm: the charger's board thermistor to the pack | 1 sheet each | New |
| **BP-31** | Aluminium foil tape, 50 mm | Bright underside of the head floor and a shield disc at the top of the neck (lead 12.6 items 2 and 3, prototype form) | 1 roll | New |
| **BP-32** | Gauge pins Ø1.40, 1.50, 1.60, 2.00 mm (or drill-bit shanks) and a feeler gauge set | Basket and coupon holes; nozzle gap at the 12 ribs | 1 set | New |
| **BP-34** | Silicone-insulated stranded wire, 26 AWG, red, black, white | Sensor-tab cable, about 250 mm | 1 m each | New |
| **BP-35** | JST-XH 12-way: 12 pre-crimped wires (24 AWG, about 150 mm, both ends crimped) and two XHP-12 housings; or a ready-made straight-through 12-way XH cable | Head board to power board | 2 sets | New (replaces BP-15) |
| **BP-36** | Module W motor (order 2): outrunner, bell Ø 30 mm or less, body 22 mm or less long, 1,300-1,950 KV, rated for 3S (12 V) and 15 W or more, magnets of an SH, UH or H grade (120 C or more), pre-wired silicone leads 150 mm or longer | Module W | 3 | New; class only, no product confirmed (section 3.5) |
| **BP-37** | JST-XH 7-way pre-crimped wires and two XHP-7 housings (order 2) | Power board J-W to the Module W driver board | 2 sets | New |
| **BP-38** | Free plug halves of the plug-in screw terminals, in the series the board job chooses: 2-way battery (3.5 or 3.81 mm), 4-way blower, 2-way thermostat, 3-way sensor tab (×2: power board and tab) | Every bare-lead connection (ruling 5) | 3 of each | New: JLC fits only the board halves; order the plugs from LCSC with the boards |
| **BP-39** | Bench power supply 0-30 V, 3 A or more, with a current limit | Every first power-on (section 6.2) | 1 | New (electronics.md A3 lists it) |
| **BP-40** | Leather hole punch, 3.5 mm | Screw holes in the silicone ring and gaskets | 1 | New |
| **BP-41** | Nut driver or spanner, 5.5 mm | M3 nuts of the rim | 1 | New |

---

## 3. The stack, and the sizes that change against CAD V4

All sizes in mm, in the CAD frame: r from the lid's axis, z up, **z = 0 at the dome's top surface at the hole edge (r 46)**. "V4" is the value in `cad/PARAMS_v4.md` or `checks.txt`. Everything not listed here stays as V4.

### 3.1 The whole stack at a glance (Module B fitted)

| z from | z to | What | V4 | Change |
|---|---|---|---|---|
| 99.9 | - | Top of the head | 60.0 | +39.9 (drum +28.4, neck +5.0, head +6.5) |
| 70.4 | 99.9 | Grip head Ø86 × 29.5 | 37.0-60.0, Ø74 × 23 | Taller and wider (3.6) |
| 55.4 | 70.4 | Neck Ø56 × 15, the power board inside it | 27.0-37.0, Ø50 × 10 | Taller and wider (3.3) |
| 52.4 | 55.4 | Aluminium plate (3.0 thick) in the drum top's skin; the power board sits on it | 25.5-27.0 (1.5 thick) | +28.4 and thicker |
| 0.3 | 55.4 | Drum, Module B, Ø123 | 0.3-27.0 | +28.4 (3.2) |
| 46.8 | 51.4 | Exhaust seam opening on the drum face (30 degrees up, 6.5 long, 3.72 wide) | 18.45-23.0 | Moved up 28.4, shape kept |
| 13.0 | 43.0 | Blower body, lying flat, inlet down | (wheel 13.8-24.3) | New |
| 9.5 | 11.7 | Deck (inner part), guard at 9.5-10.0 | 9.5-11.5 | Deck top +0.2 (MJF 1.5 mm wall) |
| 0 | 3.7 | Hub flange (top at 3.7) on the dome | same | Same |
| -13.75 | 6.25 | Carbon plug Ø66 × 20 | -13.75 to 8.25 (22 mm) | Top 2 mm lower |
| -31.0 | -21.0 | Pleat pack, 10 mm deep | same | Pitch 2.5 → 3.0 (section 4) |
| -43.0 | - | Underside of the basket's drip dish | same | Same |
| -60.3 | -73.0 | Rim stack under the dome's flange (3.4) | rim silicone -66 to -73 | New construction |
| -73.0 | - | **Seat plane for all pans 10 to 12.5 in** | -73.0 | **Kept** |

Food room: 30.0 mm under the dish and 36-37 mm under the flange on all four pans, as V4 (the seat plane and the basket's inside shape are kept: ruling 8).

Overall height on a pan: about 173 mm above the pan rim with Module B (V4: 133) and about 155-163 mm with Module W (est.).

### 3.2 Drum, Module B (bought blower): height +28.4, diameter Ø123 if the blower's drawing allows

**Why +28.4 and not the +14 of the earlier plan.** The +14 mm came from stacking the 30 mm blower where the V4 wheel was. Two things add to it:
- **The blower's corners reach the seam.** The seam passage starts at r 55.87. A 75.7 mm square body centred on its wheel axis has its corners at r 53.5; with the axis 3 mm off the body centre (likely for a scroll housing, est.) they are at r 55.7-57.8. So the seam passage must start above the blower's top face, not beside it.
- **A one-sided outlet needs a plenum.** The blower blows out of one side; the seam is a full ring. With the drum at Ø123 the gaps at the four corners are 2-6 mm, so the air cannot get round the blower's sides. It has to spread over the top. A plenum about 11 mm high over the blower keeps the crossing speed near 2 m/s at Medium and costs about 4.5 Pa (est.; range 2-9 Pa, section 4). A plenum of 7 mm would cost about twice that and spread the jet worse.

The numbers:

| Item | z (P1-B) | Basis |
|---|---|---|
| Deck top | 11.7 | V4 11.5, raised for a 1.5 mm MJF wall without touching the under-deck channel (its underside stays at 10.2) |
| Blower gasket (BP-08, 1.6 mm squeezed to 1.3) | 11.7-13.0 | (est.) |
| Blower body | 13.0-43.0 | [R2] 30.0 high |
| Seam passage floor at its entry (r 55.87) | 44.0 | 1.0 above the blower top |
| Seam opening on the drum face | 46.8-51.4 | V4 shape moved up by 28.4 |
| Cap band | 51.4-55.4 | V4 4.0 band with the R4 edge |
| Plenum ceiling (skin underside / plate underside) | 53.9 / 52.4 | Plenum 10.9 high over the blower (9.4 under the plate) |
| Drum height | 55.1 (from 0.3) | V4 26.7: **+28.4** |

**Diameter.** The drum stays Ø123 (inner wall r 60) **if the blower's STEP model shows its body within r 58.0 of its inlet axis**; then every corner keeps class K (1.5 mm) to the wall with a pad. If the corners reach further, the drum grows to 2 × (corner radius + 1.5 + 2.0): for example Ø131 with the axis 6 mm off centre. The CAD job reads this from the STEP model (gate G2) and reports the diameter; the shadow-gap and inlet-path areas then grow with it, and the 1-D model is re-run.

**How the blower sits.**
- Located on its round inlet by a printed spigot ring on the deck (class S on the inlet's bore), with the 1.6 mm silicone gasket under its bottom face so no air bypasses the guard.
- Held down by two printed bars across its top face, on silicone pads, screwed into bosses that rise from the deck in the collector lobes. Its own corner holes are not used (their positions are UNCONFIRMED [R2]).
- Its sides keep class K (1.5 mm) from every wall, with three silicone pads.
- Its outlet faces the drum wall on a flat side, 180 degrees from the sensor tab's connector and 90 to 120 degrees before the exhaust probe in the direction of the swirl, so the probe sees mixed gas.
- Its four leads (about 300 mm, UNCONFIRMED) run up the collector wall to the plate's wire grommet.

**What stays:** the drum foot (z 0.3, r 61.5, the inner chamfer), so the 18.93 cm² shadow gap and the 17.90 cm² inlet path are unchanged; the deck underside (10.2) and the 6.5 mm under-deck channel; the bayonet hooks onto the hub's lugs (clearance 0.25 → 0.6, class M); the seam's angle, length, width, face opening and the struts' recess.

**The seam in two parts.** The seam's lower wall and lip are in the lower drum; its upper wall, the cap band and the four struts are in the drum top M-T01. The strut ends stand on stop faces on the seam floor, so the seam width (3.72 mm normal to the flow) is set inside one part (the strut length), and a spigot between the two parts centres them (class S) [R1 6.6]. Four struts of 1.5 mm (V4: three of 1.2 and the 2.5 mm service strut, which P1 does not need) keep the net seam area at 13.43 cm².

### 3.3 Top assembly, plate, neck and power board (shared by both modules)

- **Drum top M-T01:** the top 4 mm of the drum (cap band), the seam's upper wall and struts, the skin with a Ø46 opening closed by the plate. Six M3 screws from above into captive nuts in the lower drum.
- **Plate M-T02:** 6061, Ø54 × 3.0, seated in a recess so its top is flush with the skin top (55.4 with Module B), on a 1.6 mm silicone gasket. Its underside is the plenum ceiling inside r 23: the exhaust air cools it.
- **Fire thermostat BP-12:** clipped against the plate's **underside**, in the plenum gas, with thermal paste. It senses both the plate and the gas (V4 put it on the plate's top under the fan board; the earlier prototype plan put it on the guard). Its two leads come up through the plate's grommet to the power board.
- **Exhaust probe BP-04:** its glass bead held by clip M-T05 at r 55, at the seam entry, 6 mm clear of the struts; leads up through the grommet; the spare length coiled in the neck, away from the board's hot parts.
- **Power board M-E02:** Ø50, on a 0.5 mm insulating gap pad on the plate, three M3 × 8 screws into the plate with nylon washers. Board top face at plate top + 2.1; tallest part (plug-in terminal or XH plug) 11.0 above the board (est., the board job confirms).
- **Neck M-T04:** Ø56 outside, wall 2.0, 15 high (55.4 to 70.4). V4's Ø50 × 10 cannot hold a board with plug-in terminals. Finger room under the head grows from 10 to 15 mm. The neck's flange screws down into captive nuts in the drum top (4 × M3); the head screws down into captive nuts in the neck's top ring (4 × M3). The inside of the neck's top gets a disc of aluminium foil tape (BP-31) with a slot for the cable: the prototype form of the V4 heat shield.

With Module W the whole top assembly sits lower by 28.4 − Δ_W (section 3.5).

### 3.4 Dome edge, rim seal, gaskets and clamp rings (ruling 8: seat plane and food room kept, the dome's edge pays for the stack)

**The stack at the rim, from the pan up** (pans touch the silicone between r 125 and r 162; nothing hard is allowed there):

| z from | z to | Part | Radial extent |
|---|---|---|---|
| -78.0 | -74.5 | Heads of the inner and outer M3 screws (3.0) on washers (0.5), below the seat plane: inside the 10 in pan at r 117.5, outside the 12.5 in pan at r 165.5 | r 117.5, r 165.5 |
| -74.5 | -73.0 | Inner clamp band M-D03 / outer clamp band M-D04 (1.5) | r 112-123 / r 162.5-168 |
| **-73.0** | **-70.0** | **Silicone ring, cut from BP-07 (3.0): its underside is the seat plane** | r 112-168 |
| -70.0 | -68.0 | Seat ring M-D02 (5052, 2.0) | r 112-168 |
| -68.0 | -66.4 | Lower dome gasket (BP-08, 1.6) | r 136.5-151 |
| -66.4 | -63.4 | **Dome flange** (PC, 3.0) | r 136.7-150 |
| -63.4 | -61.8 | Upper dome gasket (BP-08, 1.6) | r 138.5-151 (the dome's outer surface reaches the flange top at r 138.2) |
| -61.8 | -60.3 | Dome clamp ring M-D05 (5052, 1.5) | r 138.5-168 (the dome's outer surface is at r 136-137 at this level) |
| -68.0 | -62.5 | Spacers BP-29 (5.0) plus one M3 washer (0.5) at each outer screw: they set the gasket squeeze at 0.7 mm (22 %, class G) | r 165.5 |
| -60.3 | -56.3 | Lock nuts (ISO 10511) on the outer screws; plain nuts on the inner screws on top of the seat ring (inside the dome) | - |

The z values of the gaskets, the flange and the clamp ring are before the squeeze; the spacers set the clamp ring's underside at z -62.5, which takes 0.7 mm out of the two gaskets.

**Screws:** 12 × M3 × 12 socket head at r 117.5 (inner band, silicone, seat ring; nut on top inside the dome) and 16 × M3 × 20 at r 165.5 (outer band, silicone, seat ring, spacer and washer, clamp ring; lock nut on top). None passes through the pan-contact band r 125-162, and no head or nut touches a pan rim (the 10 in pan's inside face is at r 126.5; the 12.5 in pan's outside face at about r 160-161). The dome has no screw hole: it is held by its flange between the two gaskets and can slide about 0.5 mm radially as it grows (PC grows about 0.9 mm more than aluminium on Ø280 over 75 K [R1]); the clamp ring's inner edge keeps it centred within ±1.5 mm.

**The dome's edge.** The V4 glass ends at r 140 with its underside at z -71.1, 1.9 mm above the seat plane. The stack above needs 7.0 mm from the seat plane to the flange's underside. So the PC dome keeps the V4 sphere (outer R 172, 3.0 wall, top at z 0 at r 46) down to **z -66.4, where the inner surface reaches r 136.7** (outer surface r 138.2 at the flange's top), and turns there into a flat flange from r 136.7 to r 150, 3.0 thick. The dome loses the band between r 136.7 and r 140 of V4 (about 4.6 mm of height at its rim), which the gasket, seat ring and silicone take over. R1's estimate for a 7 mm stack was r 135.0-136.4; this design gives r 136.7.

**The hole.** Ø99.0 (V4 Ø92), so that the nut's collar can fill it and carry the printed thread (3.5 below). PC at r 49.5: top at z -1.0, underside at z -4.15.

**Mass and seal pressure.** Dome 276 g, rim metal about 433 g, silicone ring 177 g, gaskets 52 g, screws about 45 g: about 980 g with the dome (V4: glass and rim 661 g). The lid presses on the silicone more than V4 did, so R1's concern about a lighter PC dome lifting off the seat does not arise (no ballast ring). A lighter option, if the lead wants it: seat ring 1.5 mm and clamp ring 1.0 mm (about −100 g); R1 preferred 3.0 mm for spreading the rim heat, so the thermocouple on the seat ring in P1's first hot test decides.

**Heat at the flange.** R1 estimates the seat ring and the PC flange at 80 to 115 C (not modelled). The flange sits on 1.6 mm of silicone over the aluminium ring; a thermocouple under the clamp ring is part of P1's first hot test. Rules for the PC dome: never on a hot pan with the fan off, never on gas, no dishwasher.

### 3.5 Hub, cartridge and basket

**Hub M-H01 and clamp nut M-H02.**
- The V4 fine thread (pitch 1.0) cannot be printed [R1]. The sleeve below the dome is too short for a coarse thread (2.7 mm between the nut and the sleeve end at z -7.0), so **the nut gets a collar** that rises into the enlarged dome hole: thread from z -7.0 up to a shoulder under the hub flange at about z 0, about 7 mm long, pitch 3.0 (class T; about 2.3 turns). The thread carries the dome, rim, basket and cartridge when the lid is lifted by its head (about 15 N, est.).
- Sleeve: outside r 44.75 as V4, thread depth 1.2 cut into it (sleeve wall left 1.55, MJF minimum 1.0). The make-up annulus inside the sleeve (r 36.5-42, six ribs) is untouched: 13.17 cm².
- Collar: thread bore minor radius 43.9 (0.35 clearance), outside r 49.0 (it centres the dome in its r 49.5 hole). The nut screws on from below until the collar's top stops on the hub flange's underside: that hard stop sets the squeeze of G1 and G2 (both 1.6 mm, class G).
- G1 land on the PC: r 49.5-54 (V4 r 46-54). G2 under the PC: r 49.5-65.7, where the nut's lip meets the dome at z -10.0 as V4.
- Nut posts Ø3 at r 58 as V4, shortened to 0.7 mm clear of the cap (V4 0.4) [R1].
- **Cartridge L-slots in the well:** 1.5 deep (V4 1.0): the well wall at the slots goes from r 37.0 to r 37.7 on the outside. Each slot's horizontal leg ends in a printed leaf spring: the cartridge's ear rides up a 1.0 mm ramp in the last 5 degrees of its 20 degree turn, lifts the cap's 12 ribs onto the dome, and then deflects the spring by about 0.5 mm into a detent. Design preload 15-25 N in total over the three ears (est.), against about 4 N of cartridge and basket weight. This is the spring that V4 left as an open item (lead 12.4 item 10, 12.6 item 13). The CAD job sizes the spring (strain 3 % or less in PA12) and sweeps the turn.
- Drum lugs (r 47.5-55.5) as V4, with class M (0.6) to the drum's hooks.

**Cartridge.**
- Cap M-C01 (POM): V4 profile; walls 1.5 (V4 1.2), thickened on the underside so the slot floor stays where V4 has it; the 12 ribs 1.5 wide (V4 1.0): nozzle 9.25 → 9.13 cm². Skirt thickened inward to r 70.5-73.2. The G5 bead becomes an O-ring of 1/8 in cord (BP-09) in a groove on the skirt. Three snap fingers (POM cantilevers about 12 mm long and 1.5 mm thick, 0.5 mm of interference, strain about 0.8 %, est.) catch an internal bead in the basket. Three key ribs as V4 (turning the basket turns the cartridge).
- POM grows about 0.8 mm on Ø146 per 50 K, the 316L basket about 0.12 mm [R1]: the fingers and the O-ring are sized to hold from 20 to 100 C (fingers engage 1.0 mm or more at both ends of that range).
- Chimney M-C03 (MJF): wall 1.5 (r 33.5-35.0), ears engage 1.5. Three bosses at its top (z 6.25-8.85, each about 5 × 3.5 mm, reaching in to r 31.5) hold the three magnets in pockets that open downward: the carbon plug, pushed in from below, closes the pockets and is itself stopped by the bosses. No glue. The bosses cover about 1 % of the carbon's face.
- Carbon plug Ø66 × 20 at z -13.75 to 6.25: the bottom (and so the clean-plenum entry, 15.03 cm²) as V4; the top 2 mm lower, so **the gap to the guard grows from 1.25 to 3.25 mm** (0.65 at the three bosses), which meets the 3 mm of spec D1 that V4 missed.
- Frame M-C04 (MJF): flange 1.2 (V4 1.0); the comb ribs at 3.0 mm pitch; ribbed so its lower edge (the G10 face, land 2.0, gap under 0.5) stays flat; screwed to the cap.
- Pleat pack: 46 pleats of 10.0 mm depth at 3.0 mm pitch in the Ø138 field, folded on M-X02, cut with M-X01, potted round its edge into the frame with BP-20. The frame accepts packs from 10 to 12 mm deep: a deeper pack sits higher and takes height from the clean plenum (about 4 Pa more at 12 mm, est.).

**Basket M-K01 (316L, ruling 7).** Inside shape, cone, holes and dish exactly as V4; walls 1.5 mm thickened outward (drum outside Ø151.3). **Mass about 306 g against 71 g in V4: +235 g** [R1]. The V4 hem snap (0.32 mm interference on a 0.35 mm sheet) cannot work on a rigid printed ring, so the hold moves to the POM cap's snap fingers (above). The cone holes print to ±0.3 mm [R1]: the coupon M-K03 comes first (gate G4), and the basket is accepted if its open area is 12.0 cm² or more (gauge pins BP-32) and no hole is over 2.0 mm.

**Module W wheel and drum (order 2, provisional).**
- **Wheel M-FW02:** the V2 wheel as in `cad/PARAMS_v4.md`: tip Ø80, blade leading edge Ø54, 11 backward-curved blades, inlet angle 25 and exit angle 40 degrees from the tangent, exit width 8.5, shroud lip r 29.1. P1 changes: blades, back plate and shroud 1.2 thick (V4 1.0 and 0.8; MJF minimum 1.0); hub adapted to the motor through M-FW03; six balance pockets on the back plate at r 32 for small M2 washers. Printed in MJF on its back plate. Static balance on two knife edges (a printed stand) to about 0.05 g at r 35 (est.); this will not reach a production balance grade, and the first spin and noise tests listen for it.
- **Expected curve:** the V2 target curve (`fans.json` `custom_bc80_v2`, a design target, not data), with a printed wheel taken at 0.85 of the target's pressure at a given speed (range 0.75-0.95, est.: rough MJF surfaces, thicker blades, a looser tip). Speeds this gives are in section 4.4.
- **Motor position:** base down on a three-arm spider in the bellmouth throat, bell and wheel above, so the motor body sits in the wheel's eye where V2's hub cup was (eye area about 14.3 cm² net, against 13.19 in V4, est.).
- **Height Δ_W:** hobby outrunners fast enough for this wheel at 12 V are about 18-20 mm long with a prop shaft standing 10-11 mm above the bell (recalled). That makes the Module W drum about **+11 mm** taller than V2 with a short shaft (3 mm or less above the bell) and about **+19 mm** with a standard prop shaft (est.). A flat motor that would keep the V2 height (under 12 mm, no prop shaft, fast enough at 12 V) was not found in the earlier reports. The CAD job sets Δ_W from the motor in hand.

### 3.6 Grip head

- **Shell M-G01:** Ø86 × 29.5 (V4 Ø74 × 23). Reason: the pack is up to 20 × 71 mm (V4 drew 19.3 × 67) and its 16 AWG leads need about 8 mm to bend sideways at the lead end (est.; R2 asked for 12 mm in line). With the pack across the head (along x) from x -39 to +32 and the bend zone to x +40, every corner clears an inner radius of 41.5 by 1.2 mm.
- **Inside, from the floor up:** floor 1.5 (z 70.4-71.9) with cradle ribs; foam 1.0; pack (z 72.9-92.9); 1.5 mm gap; head board (z 94.4-96.0), parts on **both** sides; tactile switch and LEDs on top; button cap and top cap to z 99.9.
- **Under the board, beside the pack:** the battery's plug-in terminal (its plug hangs down to about z 80), the 12-way XH header, the cell-probe header, the USB-C socket at the back (+y). Nothing above the pack's top except flat parts and a polyimide sheet (insulation gap 1.5 mm, V4 rule 1.0).
- **Light ring:** three frosted PMMA arcs on the 45 degree chamfer at r 39-43, with 4 degree black dividers in the shell; one divider at +y over the USB-C. LEDs on the board's top face at r 40.5 shine up into the arcs.
- **Top cap M-G02:** lifts off after three M3 screws for battery service, BOOT and RESET.
- **Bright underside:** aluminium foil tape (BP-31) on the underside of the head floor, outside the neck (prototype form of lead 12.6 item 3).

### 3.7 Flow areas: what is kept and what moves

| Section | V4 (cm²) | P1 | Kept or moved |
|---|---|---|---|
| Shadow gap at the drum foot | 18.93 | 18.93 (Ø123) | Kept (grows if the drum must grow, 3.2) |
| Inlet path under the skirt | 17.90 | 17.90 | Kept |
| Under-deck channel (6.5 mm) | 17.15 | 17.15 | Kept |
| Hub annulus net of the ribs | 13.17 | 13.17 | Kept |
| Slot inlet / at the posts / upstream of the lip | 17.15 / 21.98 / 19.08 | same | Kept |
| **Air-wash nozzle (2.0 mm)** | 9.25 | **9.13** | Moved: ribs 1.0 → 1.5 mm wide (−1.3 %) |
| Perforated cone, open | 12.67 | 12.67 as drawn; 12.0 or more accepted as printed | Kept as drawn; the print may move it (risk R-07) |
| Mesh face; dirty plenum (dish, flange ring) | 25.98; 30.01, 14.61 | same | Kept |
| **Pleat media** | 1,082 (0.108 m², 2.5 mm pitch) | **about 905 gross, 855 net (est.)** | Moved: 3.0 mm pitch, 46 pleats (section 4.2) |
| Clean plenum entry / under the mouth | 15.03 / 15.52 | 15.03 / about 14.8 | Entry kept; the cap's 1.5 mm wall (thickened on its underside) takes about 0.3 mm off the wedge |
| Honeycomb face | 34.21 | 34.21 (about 1 % covered by the magnet bosses) | Kept |
| Guard to carbon gap | 1.25 mm | 3.25 mm (0.65 at the bosses) | Moved: better |
| Fan eye | 13.19 | Module B: the blower's own inlet; Module W: about 14.3 (est.) | Moved by the fan module |
| Exhaust seam net of the struts | 13.43 | 13.43 | Kept (four struts of 1.5 mm) |
| Seam lower lip edge | radius 0.2 or less | 0.3-0.5 as printed [R1] | Moved: the seam smoke test A7 checks it (issue 13) |
| Plenum over the blower | - | about 12 cm² crossing section (Module B only) | New |

The CAD job recomputes every row from the model and reports each difference over 1 %.

---

## 4. The air path check

Source: `proto/docs/P1_airpath_check.py`, which takes the CAD V4 system of the 1-D model (`v2_fix.md`: 230 C pan, warm make-up air, hot gas at the fan) and adds P1's changes one by one. Fan curves follow R2's method (catalogue ratings plus the K04 curve shapes, fan laws, a ±15 % curve error). All results are estimates.

### 4.1 What P1 adds to the V4 system (Medium, clean filter, 3.0 mm pitch)

| Change | Pa | Basis |
|---|---|---|
| V4 system at Medium | 125.4 | [model] |
| Nozzle ribs 1.5 mm (9.13 cm²) | +0.4 | nozzle loss scaled with the area squared |
| Carbon 66 × 20, 160 cpsi | +0.4 | [R2] issue 7 |
| Pleat pack at 3.0 mm pitch (section 4.2) | +8.1 | media and channel losses |
| Module B only: no wheel eye (the blower's inlet is inside its curve) | −1.1 | [model] eye row |
| Module B only: plenum over the blower (K 2 on a 12.2 cm² crossing, est.; K 1 to 4 gives +2.2 to +8.9) | +4.5 | (est.) |
| **P1 with Module B** | **137.6** | |
| **P1 with Module W** | **134.3** | |

### 4.2 Pleat pitch: options, media area, pressure, and the choice (ruling 7.2)

Media 46 Pa at 5.3 cm/s flat (the media rule's upper limit), 0.45 mm thick, 10 mm pleats in the Ø138 field; "filter due" doubles the media's resistance.

| Pitch (mm) | Pleats | Media, net (m²) | Pack at Medium, clean (Pa) | Pack, filter due (Pa) | Against V4's 52.7 Pa |
|---|---|---|---|---|---|
| 2.5 (V4) | 55 | 0.102 | 53.5 | 102.2 | +0.9 |
| **3.0** | **46** | **0.086** | **60.8** | **118.9** | **+8.1** |
| 3.5 | 39 | 0.074 | 69.2 | 136.8 | +16.5 |
| 4.0 | 34 | 0.065 | 78.0 | 154.9 | +25.3 |
| 5.0 | 28 | 0.052 | 95.7 | 190.8 | +43.0 |

What each pitch asks of the fans (speed needed; Module B in % of its 6,000 rpm, Module W in rpm with the printed wheel at 0.85 of its target curve):

| Pitch | B: Medium clean | B: Medium, filter due | B: Low, filter due | W: Medium clean | W: Medium, filter due | W: High clean |
|---|---|---|---|---|---|---|
| 2.5 | 87.5 % | 96.6 % | 81.1 % | 4,985 rpm | 5,656 rpm | 6,614 rpm |
| **3.0** | **88.9 %** | **99.5 %** | **83.9 %** | **5,092 rpm** | **5,866 rpm** | **6,720 rpm** |
| 3.5 | 90.5 % | 102.5 % (not reached) | 86.7 % | 5,213 rpm | 6,080 rpm | 6,843 rpm |
| 4.0 | 92.2 % | 105.4 % (not reached) | 89.4 % | 5,335 rpm | 6,295 rpm | 6,967 rpm |

**Choice: 3.0 mm pitch, 46 pleats, 10 mm deep.** It is the coarsest pitch at which Module B (the fan that limits) still holds Medium at 4.0 L/s when the filter is due (99.5 % speed; at 100 % it gives 4.01 L/s) and keeps about 10 % of speed in hand with a clean filter. At 3.5 mm Medium with a due filter falls to about 3.9 L/s. Module W carries any of these pitches. The pleat mouths open from 1.6 to 2.1 mm with 0.45 mm media, which makes folding easier and lets media up to about 0.6 mm thick be used (est.). Ruling 12.5 item 12 (10 mm pleats) is kept. If a custom mini-pleat sample at 2.5 mm arrives (optional enquiry), it fits the same frame and gives about 7 Pa back.

### 4.3 Module B (CBM-7530BF-160-540-22) on the P1 system

| Speed | Room air | Hot flow at the fan | System, clean / filter due (Pa) | Speed needed, clean / due | Fan power, clean / due | Noise, rated and scaled (dBA) |
|---|---|---|---|---|---|---|
| Low | 3.0 L/s | 4.03 L/s at 80 C | 98 / 145 | 73.6 % / 83.9 % (4,420 / 5,030 rpm) | 3.1 / 4.4 W | 51 / 54 |
| Medium | 4.0 L/s | 5.10 L/s at 72 C | 138 / 196 | 88.9 % / 99.5 % (5,330 / 5,970 rpm) | 5.7 / 7.7 W | 55 / 58 |
| High | 6.0 L/s asked | - | 236 / 316 | **not reached** (119 % / 130 %) | - | - |
| High as delivered | **4.65 L/s** clean, **4.0 L/s** filter due | - | - | 99-100 % at the 8 W cap | 8.0 W | 58 |

Reading:
- **Low and Medium are met**, Medium with the filter due only just: a curve 15 % weaker than assumed would leave Medium with a due filter at about 3.9 L/s (R2's sensitivity). The firmware holds rpm targets read from the tach, not duty, and the ring turns amber when the filter is due.
- **High is a "best effort" speed with Module B:** the fan runs at its 8 W cap and gives about 4.65 L/s (R2 gave 4.8 on the V4 system; P1's pleat pitch and plenum take about 0.15 L/s).
- **Margins not in these numbers:** printed cone holes that come out at Ø1.2 instead of Ø1.5 would add about 11.6 Pa and need 91 % at Medium (risk R-07); a stiffer plenum (K 4) adds 2 points of speed.
- **Exhaust temperature:** as V4 for the same flows (80 / 72 / 63 C over a 230 C pan; 89 C at Low over a 260 C pan [model]). The blower is rated to 70 C [R2]: the firmware steps Low up to Medium above 72 C of exhaust (section 5.11).
- **Runtime and current:** section 5.5.

### 4.4 Module W (printed V2 wheel) on the P1 system (order 2)

| Speed | System, clean / filter due (Pa) | Speed, clean / due (rpm) | Electrical power, clean / due (W, at 24 % wire-to-air) |
|---|---|---|---|
| Low | 96 / 143 | 4,280 / 5,020 | 1.7 / 2.5 |
| Medium | 134 / 192 | 5,090 / 5,870 | 3.0 / 4.2 |
| High | 229 / 309 | 6,720 / 7,530 | 7.0 / 9.4 (held at 8 W: High with a due filter falls a little short, as in V2) |

- V2 design speeds were 3,976 / 4,741 / 6,277 rpm. The printed wheel (0.85 of the target pressure) and P1's system need about 7 % more.
- **Speed headroom asked by ruling 7.1:** 1.3 × the design speed at High = **about 8,700 rpm** (8,400 if the wheel reaches 0.95 of its target, 9,100 if only 0.75). The motor and driver must reach it at 12 V. With KV 1,300-1,950 a sensorless field-oriented drive reaches it with room to spare (est.); phase current up to about 3 A at that point for a 1,900 KV motor (est.).
- Noise: the V2 estimate of 46.9 dBA at Medium becomes about 48.5 dBA at the higher speed, plus an unknown amount for a printed, hand-balanced wheel (est.: +2 to +5 dB). Test A5 measures it.

### 4.5 What the collector and seam need with a blower that blows out of one side

- **A plenum over the whole blower:** 10.9 mm high between the blower's top face and the skin (9.4 under the plate), open all round to the seam entry at r 55.87. Nothing else in it but the two hold-down bars (3 × 6 mm section, est.), the thermostat and the probe.
- **The outlet aims at the drum wall**, on a flat side of the blower, at least 20 mm from the wall: the wall stops the jet and turns it up into the plenum. No baffle in the baseline.
- **The seam is the even-out resistance:** its loss (about 9 Pa at Medium) is about twice the plenum's spread (about 2-4 Pa between the outlet side and the far side, est.), which keeps the seam's exit speed within about ±12 % round the ring (est.).
- **Check in P1's first air tests (test A7):** smoke and tissue strips round the seam at Medium; the far side must flow. **Fallback, already in order 1:** the spreader arc M-FB03, a printed perforated arc (about 50 % open) in front of the outlet, which costs about 5-10 Pa (est.).
- **Tone:** a one-sided outlet past four struts can whistle [R2]; the struts stay unevenly spaced (23 / 107 / 197 / 289 degrees, as V4).
- **Module W needs none of this:** its wheel discharges all round, as V2.

---

## 5. Electronics

Part numbers below are the architecture's choices. LCSC numbers that are recalled are marked; every one is UNCONFIRMED until the board job's library survey (`proto/pcb/TOOLING.md` section 6) checks it in JLC's assembly library and stock on the day. Where a part is named "class", the board job may pick any part that meets the stated numbers, basic or preferred-extended first.

### 5.1 Block diagram

```
HEAD BOARD M-E01 (grip head, about 50-56 C)
  USB-C (E1-J4) --CC 5.1k x2, ESD, TVS--> VBUS --> BQ24075 charger IN
                 \-- D+ / D- -----------------> ESP32-C3 native USB (flash, log)
  VBUS present --> Q_USB --> pulls FAN_EN low (no fan on USB)
  Cell pack (E1-J1, screw plug) --> Q2 reverse-polarity FET --> F1 5 A --> BAT
      BAT --> BQ24075 BAT (charge 1.0 A, 0.5 A above 38 C; TS = board thermistor under the pack)
      BAT --> Q1 battery-rail switch (soft start; on only when FAN_EN is high) --> VBAT_SW
  BQ24075 OUT (VSYS) --> buck-boost --> +3V3 --> ESP32-C3, AW9523B LED driver, LEDs, NTC dividers
                                             \--> Q4 (AW9523B) --> +3V3_SW (off in sleep)
  FAN_EN net = ESP32 (10k) AND no USB (Q_USB) AND cartridge present (Q3), 100k pull-down
  AW9523B: 9 LED channels (3 white, 3 amber, 3 red), ISET2 select, +3V3_SW enable, CHG status
  I2C: ESP32 <--> AW9523B;  2-FET isolator (on with +3V3_SW) --> cable side
  Cell probe (E1-J3) --> ADC;  user button, BOOT, RESET

THE 12-WAY CABLE (BP-35)
  1,2 VBAT_SW   3,4 GND   5 FAN_EN   6 FAN_PWM   7 FAN_TACH   8 NTC_EXH
  9 CART   10 SDA   11 SCL   12 +3V3_SW

POWER BOARD M-E02 (neck foot, on the plate the exhaust cools)
  VBAT_SW --> TPS61088-class boost, EN = FAN_EN (100k pull-down) --> 12.0 V
      12.0 V --> E2-J3 --> KSD9700 150 C (under the plate) --> back to E2-J3
             --> 20 mOhm shunt (INA219: fan V and I) --> +12V_FAN
      +12V_FAN --> E2-J2 blower (Module B)   or   E2-J6 Module W port (order 2)
  FAN_PWM --> N-FET open drain --> E2-J2 PWM;  FAN_PWM direct --> E2-J6
  E2-J2 TACH / E2-J6 speed --> 10k to +3V3_SW --> FAN_TACH
  E2-J5 exhaust probe (100K bead at the seam entry) --> NTC_EXH
  E2-J4 sensor tab (+3V3_SW, GND, CART) <-- M-E03 Hall switch over a chimney magnet
  LM75 (board temperature), INA219 on the cable-side I2C;  E2-JP1 "RIG ONLY" (CART to GND)
```

### 5.2 Boards: outlines and positions

| Board | Outline | Where | Layers, laminate | Assembly | Parts on |
|---|---|---|---|---|---|
| M-E01 head board | Ø82 disc (head inner Ø83), 4 mounting holes Ø3.2 at r 37 | Top of the head, z 94.4-96.0, over the pack | 2 layers (4 if the board job needs a solid ground under the module), 1.6 mm, FR-4 standard Tg, ENIG | **Standard, both sides** | **Top:** user button at the centre, BOOT and RESET near +y, 15 LEDs at r 40.5, LED driver, ESP32-C3 module (antenna edge at -y, no copper under it), small parts. **Bottom:** battery terminal, 12-way and 2-way XH headers, USB-C at the +y edge, charger, buck-boost, switches, fuse, board thermistor facing the pack. No part over the pack's 20 mm strip except the board thermistor and flat passives; polyimide sheet over the strip |
| M-E02 power board | Ø50 disc, 3 mounting holes Ø3.2 at r 21 (no copper within 1 mm) | On the plate at the neck foot, top face at plate top + 2.1 | 2 layers (4 if needed for the boost), 1.6 mm, **TG155 or higher** if offered [R1], ENIG | Economic, top only | Boost and inductor over the plate's centre (heat goes down through thermal vias and the gap pad); terminals and headers round the rim, entries facing outward |
| M-E03 sensor tab | 8 × 24 mm, 0.8 mm, one Ø3.2 hole (M3) | On the guard ring at the magnet circle r 33.25, its terminal end out beyond the blower's body (routed by the CAD job) | 2 layers | Economic, top only | Hall switch at the inner end (it senses through the board), terminal at the outer end |
| M-FW04 Module W driver (order 2) | about 25 × 35 mm | In the Module W collector or on the drum top's underside | 2 or 4 layers | Economic | Driver chip, phase terminal, 7-way header |

**Why the head board is assembled on both sides (a change from R1's "all on top").** The 2-way screw plug for the bare battery leads stands about 14 mm tall with its plug (est.); on the top face it would make the head about 40 mm tall. Underneath, it hangs beside the pack. The user button must face up to the button cap. Two-sided Standard assembly costs about $51 of set-up against about $8 for Economic [R1]: about $43 more per order. If JLC will not hand-solder through-hole headers placed on the bottom side, the board job uses their surface-mount versions (JST XH has SMD headers; the battery terminal then needs an SMD-pin part), and says so.

### 5.3 Connectors, pin-outs and mating parts

All plug-in screw terminals are one series chosen by the board job (2.54 or 3.5 mm pitch for signals and the fan, 3.5 or 3.81 mm for the battery), with the free plugs ordered from LCSC with the boards (**BP-38**, added here: the plug halves are not fitted by JLC). Every terminal's silkscreen names each pin.

**Head board M-E01**

| Ref | Type | Pin: signal | Mates with |
|---|---|---|---|
| E1-J1 | 2-way plug-in screw terminal, at least 8 A, accepts 16 AWG; bottom side | 1: BAT+ (red), 2: BAT- (black) | BP-03 pack leads, tinned, cut to the length the assembly guide gives, screwed into plug BP-38 |
| E1-J2 | JST-XH 12-way header (B12B-XH-A class), bottom side | see the cable table below | BP-35 |
| E1-J3 | JST-XH 2-way header, bottom side | 1: NTC_CELL, 2: GND (no polarity) | BP-04 probe taped to the pack |
| E1-J4 | USB-C 16-pin, HRO TYPE-C-31-M-12 (LCSC C165948, recalled), bottom side, +y edge | VBUS, GND, CC1, CC2 (5.1 kΩ each to GND), D+ and D- (both rows joined) | Any USB-C charger and a USB 2.0 data cable |
| E1-SW1 | Tactile switch TS-1187A-B-A-B (LCSC C318884, recalled), top, centre | user button to GPIO4 | Button cap M-G03 |
| E1-SW2, SW3 | Same part, top | BOOT (GPIO9), RESET (EN) | Pressed with a pen tip with the top cap off |

**The 12-way cable, head board E1-J2 to power board E2-J1 (pin 1 to pin 1, straight through)**

| Pin | Signal | Current | Note |
|---|---|---|---|
| 1, 2 | VBAT_SW (switched cell supply) | up to 3.1 A on the two | Dead whenever FAN_EN is low |
| 3, 4 | GND | up to 3.1 A on the two | - |
| 5 | FAN_EN | - | 100 kΩ pull-downs at both ends |
| 6 | FAN_PWM | - | 3.3 V push-pull from the ESP32 |
| 7 | FAN_TACH (blower tach or Module W speed signal) | - | 10 kΩ pull-up to +3V3_SW on the power board |
| 8 | NTC_EXH | - | Divider at the head (47 kΩ to +3V3) |
| 9 | CART (Hall output, low = cartridge in) | - | 100 kΩ pull-up to +3V3 at the head |
| 10, 11 | I²C SDA, SCL (cable side of the isolator) | - | 4.7 kΩ pull-ups to +3V3_SW on the head board |
| 12 | +3V3_SW | 10 mA or less | Off in sleep |

24 AWG pre-crimped XH wires, 150 mm (est.; CAD gives the length). XH contacts are rated 3 A [R2]; 1.55 A per contact at Module B's worst case. **Check pin 1 to pin 1 with a meter before plugging** [R2].

**Power board M-E02**

| Ref | Type | Pin: signal | Mates with |
|---|---|---|---|
| E2-J1 | JST-XH 12-way header | as the cable table | BP-35 |
| E2-J2 | 4-way plug-in screw terminal | 1: +12V_FAN, 2: GND, 3: TACH, 4: PWM | BP-01 blower's four bare leads; their colours come from its datasheet drawing (UNCONFIRMED), the silkscreen names the functions |
| E2-J3 | 2-way plug-in screw terminal | 1: TSTAT_A (boost output), 2: TSTAT_B (to the shunt) | BP-12 thermostat leads (no polarity) |
| E2-J4 | 3-way plug-in screw terminal | 1: +3V3_SW, 2: GND, 3: CART | BP-34 three-wire cable to the sensor tab's E3-J1 (same order) |
| E2-J5 | JST-XH 2-way header | 1: NTC_EXH, 2: GND | BP-04 exhaust probe |
| E2-J6 | JST-XH 7-way header (Module W port) | 1: +12V_FAN, 2: GND, 3: FAN_EN, 4: FAN_PWM (direct, push-pull), 5: FAN_TACH, 6: SDA, 7: SCL | BP-37 cable to M-FW04 (order 2); empty with Module B |
| E2-JP1 | 2-pin header and a shunt, labelled **RIG ONLY** | CART to GND (cartridge interlock bypass for flow-rig runs without a cartridge, as electronics.md A4 JP1) | Shunt stored off the board; never fitted for cooking |

**Sensor tab M-E03:** E3-J1, 3-way plug-in screw terminal: 1: +3V3_SW, 2: GND, 3: OUT.

### 5.4 Main parts

| Ref | Function | Part (class) | Key numbers |
|---|---|---|---|
| E1-U1 | Controller | Espressif ESP32-C3-MINI-1-N4 module (LCSC C2838502, recalled) | Native USB (GPIO18/19), 4 MB flash, radio not used by default |
| E1-U2 | Charger with power path | TI BQ24075RGTR [P03: about $0.56 at LCSC] | ISET 1.0 A (two 1.78 kΩ, one switched: 0.5 A default), TS window from a 10 kΩ board thermistor, CE from the MCU (100 kΩ pull-down: charging under hardware control if the MCU hangs), safety timer about 7.5 h; input limit 500 mA by default (EN1/EN2 resistors), 1.5 A (ILIM resistor) when the firmware selects it (5.12) |
| E1-U3 | 3.3 V rail that holds from 2.5 to 5.5 V in | Buck-boost, TI TPS63802 class | 0.5 A or more; feeds the MCU, the LED driver and LEDs, the dividers |
| E1-U4 | LED driver and spare I/O | Awinic AW9523B (I²C, 16 ports, constant-current LED mode) | 9 LED channels, ISET2 select, +3V3_SW enable, CHG status in, charger EN1 and EN2 (14 of 16 ports used) |
| E1-Q1 | Battery-rail switch (head end of the fan supply, as V4 Issue 34) | P-MOSFET, R_DS(on) 8 mΩ or less at V_GS -2.5 V, 20 V, 10 A or more; RC soft start about 1-2 ms | Off unless FAN_EN is high |
| E1-Q2 | Reverse-polarity protection | N-MOSFET in the battery's negative lead, 4 mΩ or less | A reversed pack leaves the board dead |
| E1-F1 | Fuse | 5 A slow-blow SMD, 12 mΩ or less (V2 rule: 5 A) | High at 3.3 V draws about 3.1 A |
| E1-Q3, Q_USB, Q4, Q5, Q6/Q7 | Small switches | N-MOSFETs 2N7002/BSS138 (JLC basic), one small P-MOSFET | Q3: cartridge gate; Q_USB: VBUS gate (10 k / 22 k divider); Q4: +3V3_SW; Q5: ISET2; Q6/Q7: the I²C isolator |
| E2-U1 | 12 V boost | TI TPS61088 class: 2.7-12 V in, 12.0 V out, 10 A switch, EN, internal soft start, current limit set by a resistor | Current limit about 6 A valley (est.), about twice the 3.1 A of the worst normal case, so an overload or a stalled fan is limited at the boost; the 5 A slow-blow fuse protects the wiring; 2.2 µH shielded inductor rated 8 A or more; 3 × 22 µF 25 V output |
| E2-U2 | Fan supply monitor | TI INA219 class, 20 mΩ shunt after the thermostat | Fan voltage and current for the 8 W cap and the logs; reads 0 V when the thermostat is open (tells a fire cut from a stall) |
| E2-U3 | Board temperature | LM75B / TMP75 class | Logs the plate end; firmware derates above 105 C |
| E2-Q1 | Blower PWM buffer | 2N7002, open drain onto the blower's PWM wire | The firmware inverts the duty |
| E3-U1 | Cartridge sensor | Omnipolar Hall switch, open-drain active-low, **rated to 125 C ambient**, 3.3 V supply, operate point 7 mT or less (micropower preferred; for example the Allegro A321x L-grade class or TI DRV5033 class, UNCONFIRMED) | Field at the switch about 25-30 mT from the 3.18 × 1.59 mm N42SH magnet 3.3 mm away (est.), about 21-26 mT at 120 C |

### 5.5 Power tree, currents and losses (Module B, estimates)

Chain: cell → pack protection (15 A) → leads → E1-J1 → E1-Q2 → E1-F1 → BAT → E1-Q1 → cable pins 1-2 → E2 → boost (89 %, est.) → thermostat → shunt → blower. The charger and the 3.3 V rail hang off BAT. Resistances (est.): cell and pack 35 mΩ; leads, terminal, Q2, F1, Q1 and copper 35 mΩ; cable 33 mΩ (both ways).

| Speed (fan power) | Cell current at 3.7 / 3.3 V | From the cell | Heat in the head | of which the cell's own | Cable | Boost loss (into the plate) |
|---|---|---|---|---|---|---|
| Low (3.1 W) | 1.00 / 1.13 A | 3.7 W | 0.18-0.20 W | 0.04 W | 0.03 W | 0.38 W |
| Medium (5.7 W) | 1.87 / 2.13 A | 6.9-7.0 W | 0.39-0.47 W | 0.12-0.16 W | 0.11-0.14 W | 0.70 W |
| Medium, filter due (7.7 W) | 2.57 / 2.95 A | 9.5-9.7 W | 0.61-0.76 W | 0.23-0.30 W | 0.21-0.28 W | 0.95 W |
| High at the 8 W cap | 2.69 / 3.09 A | 9.9-10.2 W | 0.68-0.85 W | 0.25-0.33 W | 0.23-0.30 W | 0.99 W |
| Module W at Medium (3.0 W, order 2) | 1.04 / 1.18 A | 3.9 W | 0.22-0.24 W | 0.04-0.05 W | 0.03-0.04 W | 0.39 W |

Head electronics (MCU at 80 MHz with the radio off, LEDs, rails): 0.11-0.18 W of the "heat in the head" column.

- **Module B puts more heat in the head than V2 allows** (lead 12.1: 0.3 W at Medium, 0.6 W at High): about 0.4-0.5 W at Medium and 0.7-0.85 W at High, because it draws about twice V2's current. About half of it is the cell's own resistance, which no layout removes. The board job must keep the series path at 35 mΩ or less (22 mΩ is the target: Q1 and Q2 of 5 mΩ class, F1 of 8 mΩ class). The cell rules (5.10) and test S1, run with P1's heater values (section 6.4), decide whether it is acceptable; the firmware's step-up from Low to Medium is capped at Medium (lead 12.6 item 5). Module W meets the V2 limits.
- **Runtime with Module B** (80 % of a 3.0 Ah cell, 8.6 Wh): Low about 2.3 h, Medium about 1.25 h, High about 0.87 h continuous; a typical cook (10 min Medium, 2 min High, 5 min Low) uses about 1.8 Wh: **about 4.8 cooks per charge** (V2: 9.1). Module W at Medium: about 2.2 h.
- **Charging:** 1.0 A, or 0.5 A while the cell is above 38 C: about 3.3 h from empty in a cool room [electronics.md]; the charger's own heat in the head is about 1.2 W at 1.0 A (the fan never runs while charging).
- **Sleep:** about 0.1 mA in light sleep between the 8 s exhaust checks plus about 0.2 mA for the wake-ups (est.): a full cell lasts many months on the shelf. Unplug the battery's plug for storage.

### 5.6 ESP32-C3 pin map

| GPIO | Use | Note |
|---|---|---|
| 0 | NTC_EXH (ADC1 ch 0) | 47 kΩ to +3V3, 100 nF: 2.43 V at 19 C, 2.25 V at 25 C, 0.62 V at 85 C, 0.13 V at 150 C (B 3950). Readings are valid from about 19 C up (the ADC's calibrated range ends near 2.45 V); below that a cold probe reads like an open one, so the firmware flags "probe open" only if the exhaust stays there after 2 minutes of running. Above about 110 C the firmware reads at the 0 dB range (0-0.75 V) for resolution |
| 1 | NTC_CELL (ADC1 ch 1) | 100 kΩ to +3V3, 100 nF; 0.66-2.4 V over 60 to 5 C |
| 2 | I²C SCL | Strapping pin: the 4.7 kΩ pull-up to +3V3 holds it high at reset |
| 3 | VBAT ÷ 2 (ADC1 ch 3) | 100 k / 100 k, 100 nF |
| 4 | User button | To GND; internal pull-up, 100 nF; wakes the chip |
| 5 | PGOOD (USB power present) | 100 kΩ pull-up; wakes the chip when USB is plugged in |
| 6 | FAN_PWM | LEDC, 25 kHz, 11-bit for Module B; Module W per its driver |
| 7 | FAN_TACH | Edge interrupt (the C3 has no pulse counter); about 200 Hz at 6,000 rpm for the blower (2 pulses per revolution, recalled) |
| 8 | I²C SDA | Strapping pin: pull-up holds it high |
| 9 | BOOT button | Strapping pin: low at reset = download mode; 10 kΩ pull-up |
| 10 | FAN_EN | Into the FAN_EN net through 10 kΩ |
| 18, 19 | USB D-, D+ | ESD array |
| 20 | CART | Input; the same node drives the hardware gate Q3 |
| 21 | CHG_CE | Charger enable (high = charging held off) |
| EN | RESET | 10 kΩ and 1 µF |

All 15 usable GPIOs are used. I²C addresses: AW9523B 0x58, INA219 0x40, LM75 0x48; the Module W driver's address is set in order 2.

### 5.7 Cartridge-presence sensor: a Hall switch on a small board, not the reed switch (change)

The brief allows a reed switch and R2 chose the Littelfuse 59140. It does not fit P1:
- its body (about 25 × 14 × 6 mm, UNCONFIRMED) cannot sit within 4-7 mm of the chimney's magnets, which are at r 33 under the blower's bottom face (Module B) or under the wheel (Module W);
- with a magnet small enough for the chimney's 1.5 mm wall, its switching distance is about 4-7 mm (R2, est.);
- it is rated to 105 C [R2], the drum sees up to about 120 C in a fan-off soak.

The sensor tab M-E03 (a third, thumbnail-size JLC board) carries a surface-mount Hall switch rated to 125 C, which senses through the board about 3.3 mm above the magnet's face. Three magnets in the chimney (one under the tab in each of the three locked positions of the cartridge, as V4) and the 20 degree unlocking turn move the magnet 11.6 mm away, so the switch opens. A broken wire, an unpowered tab or a missing cartridge all read "no cartridge" and block the fan in hardware.

### 5.8 Light ring

- **LEDs:** 15 top-view 0603 LEDs from JLC's basic library, under the three frosted PMMA segments: per segment 3 white (3,500-4,000 K preferred), 1 amber, 1 red. White LEDs are chosen for a forward voltage of 2.9 V or less at 2 mA.
- **Drive:** the AW9523B's constant-current outputs (9 channels: white, amber and red of each segment), 2-4 mA per LED (est.), 256 dimming steps, from the regulated 3.3 V rail: **the ring looks the same from a full cell to an empty one**. If the AW9523B's outputs need more than 0.35 V of headroom (to be read from its datasheet by the board job), the white LEDs move to small N-MOSFETs with series resistors on the same rail.
- **What it shows** (lead decisions section 3, firmware 0.4): 1, 2 or 3 white segments for Low, Medium, High (the speed actually running); slow breathing during run-on; one white segment breathing slowly while waiting to charge; a moving segment while charging; amber pulses at switch-on when the filter is due; one amber segment for "no cartridge" and for the filter-reset window; red blinking on the lit segments for low battery; all three red for a fire stop or a latched fault.
- Light between segments is stopped by the shell's black dividers; the CAD job leaves 0.2-0.3 mm round each segment.

### 5.9 Module W driver (order 2)

- **Choice: a driver chip on its own small board (M-FW04), plugged into the power board's port E2-J6**, not a bought hobby speed controller. Reasons: a hobby controller drives the motor in six steps and whines [P01, K04], which defeats the point of Module W (noise); it usually has no speed output; and it needs throttle calibration. A sensorless field-oriented driver (TI MCF8316 class: 4.5-35 V, integrated switches, about 8 A peak, speed output, PWM or I²C speed command, configured by registers over I²C and able to measure the motor's resistance, inductance and back-EMF itself) runs quietly and is set up by the ESP32 writing its registers at power-up, with no vendor tool in the loop. TI's free GUI may be used once on the bench to find the register values; the firmware then carries them.
- **Why not on the power board in the first order:** its settings and its current follow the motor that is bought, and its stock at JLC is UNCONFIRMED. A separate board keeps the first order's power board free of an untested part and lets order 2 pick the chip for the motor in hand (TI DRV10987 is the fall-back for motors under 2 A).
- **Requirements for M-FW04:** 12 V in from E2-J6 pin 1 (after the thermostat); enable from FAN_EN (pull-down on the board); 3-way plug-in screw terminal for the motor's phase leads; speed signal to FAN_TACH; I²C at 3.3 V; all parts rated to 125 C; 8.7k rpm or more at 12 V with the chosen motor (section 4.4).

### 5.10 Protections

| # | Hazard | Hardware | Firmware | Proven by (section 6) |
|---|---|---|---|---|
| 1 | Cell over-charge, over-discharge, short | Pack protection board (15 A) [R2]; E1-F1 5 A | Voltage caps and cut-offs of 0.4 (High only above 3.50 V, Low only below 3.30 V, user stop 3.10 V, protective stop 3.00 V) | Bench supply in place of the cell |
| 2 | Battery plugged in reversed | E1-Q2 | - | Bench supply reversed, current limit 0.1 A |
| 3 | Cell too hot or too cold | Charger TS window (board thermistor under the pack, about 3.5-47 C) | Charging only at 5-43 C with "waiting to charge"; half rate above 38 C; **discharge stop at 60 C** (ruling 4, HG2 cell) with clear below 50 C; warning and test abort at 55 C; Low → Medium above 52 C, back below 48 C | Resistor plugs on E1-J3 |
| 4 | Exhaust too hot (blower rated 70 C) | - | **Module B: Low → Medium above 72 C exhaust for 60 s, back below 68 C** (new, R2 1.7); step up one speed above 85 C (as 0.4) | Resistor plugs on E2-J5 |
| 5 | Fire in the lid | KSD9700 150 C in the 12 V fan line (opens with the MCU erased) | Fire stop at 150 C or 5 K/s above 120 C, latched in flash (as 0.4); a fan voltage of 0 V on the INA219 with FAN_EN high is logged as a thermostat trip | Thermostat on a hot plate; resistor plugs |
| 6 | Fan running with no cartridge | Hall tab → Q3 holds FAN_EN low | Refuses to start, one amber segment (as 0.4) | Cartridge in and out |
| 7 | Fan running with the USB cable on the hob | Q_USB holds FAN_EN low while VBUS is present | Stops the fan, shows charging | USB in during a run |
| 8 | MCU missing, in reset, erased, or in download mode | 100 kΩ pull-downs on FAN_EN at both boards; Q1 off; the boost off | - | Hold RESET, hold BOOT, erase: the fan rail stays at 0 V |
| 9 | A damaged cable or power board in the hot drum | VBAT_SW is dead unless the fan runs (Q1 at the head end) | - | Meter on cable pin 1 while off |
| 10 | Boost or fan fault drawing too much | Boost current limit; E1-F1 | 8 W cap from the INA219; stall detection (tach) with three retries and a latch (as 0.4) | Stalled fan by hand, bench supply |
| 11 | Power board too hot | High-Tg laminate; 125 C parts | Derate above 105 C on the LM75, stop above 115 C (est.) | Hot-air gun on the plate, logged |

### 5.11 What the firmware must do differently from firmware 0.4

Firmware 0.4 (`firmware/panhalo_proto/panhalo_proto.ino`) was written for a Seeed XIAO RP2040 with modules on a perfboard and has never been compiled for any board. P1's firmware ("P1 firmware 1.0") keeps its state machine, user interface, thresholds and logs, and changes:

1. **Target:** ESP32-C3 (Arduino-ESP32 core 3.x, "USB CDC On Boot" on), the pin map of 5.6, the RP2040-specific PWM and EEPROM code replaced (LEDC; flash storage of the filter counter, fire latch and lockout in NVS).
2. **Light ring:** the AW9523B over I²C replaces the 24-pixel NeoPixel ring; the same patterns mapped onto 3 segments × 3 colours, with per-channel brightness trim stored in NVS.
3. **Fans:** two profiles replace the four: `FAN_B_7530_160` (25 kHz PWM through the inverting buffer, tach 2 pulses per revolution, closed-loop rpm targets Low 4,420 / Medium 5,330 rpm clean, held as the filter loads up to 100 %, High at the 8 W cap; all starting values to be replaced by test A1) and `FAN_W_FOC` (order 2: writes the driver's registers at start-up, speed loop on its speed signal, speed limit 1.3 × the design speed, about 8,700 rpm). `CLOSED_LOOP_RPM` on by default.
4. **Fan power:** the INA219 gives volts and amps: the 8 W cap is a measured cap, not a duty table; fan power and board temperature go into the 1 Hz log.
5. **Module B heat rule:** Low → Medium above 72 C exhaust (5.10 item 4), on top of the 85 C step-up.
6. **Cell:** a `CELL_HG2` type with the limits of 5.10 item 3 (stop at 60 C). The 30Q type stays for the second-source cell (stop at 65 C).
7. **Charging:** real fold-back by switching ISET2 through the AW9523B (no more 30 s on / 30 s off with CE); CE still gives "waiting to charge" and the 4.10 V stop; the 8 h limit stays as a backstop.
8. **USB:** "USB present" comes from PGOOD (GPIO5), not from a VBUS divider; the fan is blocked in hardware anyway.
9. **Logging when USB cannot be connected:** the fan never runs with USB in, so cooking tests cannot log over the cable. The firmware writes the 1 Hz CSV to a ring file in flash (about 3 MB: several hours) with commands to dump and erase it over USB afterwards. A Bluetooth LE log and console is optional (firmware job, second phase).
10. **Sleep:** light sleep with an 8 s timer to sample the exhaust (hot-lid guardian), wake on the button and on USB; +3V3_SW and the I²C isolator off while asleep.
11. **Rig mode:** the log shows whether CART reads present with no cartridge (E2-JP1 fitted) as a warning line every 10 s.
12. **Host harness:** `firmware/host_test` gets ESP32 stand-ins (LEDC, NVS, I²C devices) and the new scenarios (72 C rule, 60 C cell stop, INA219 thermostat trip, flash log full, Module W speed limit). It must pass before the first flash.
13. **Probes:** 100K B3950 tables for both probes (0.4 used 10 kΩ parts), with the exhaust read at two ADC ranges and the "probe open" rule of 5.6.
14. **Charger input limit:** 500 mA at start; 1.5 A only when no USB data host has appeared within 2 s (a wall charger), set through EN1/EN2 (5.12).

### 5.12 Charging and flashing through the one USB-C socket

- **The socket** (E1-J4, 16-pin USB 2.0 type) carries VBUS, ground, CC1 and CC2 (each 5.1 kΩ to ground, so any USB-C charger switches VBUS on) and D+ / D- (both rows joined) straight to the ESP32-C3's built-in USB. A power-only cable charges but cannot flash: use a data cable (BP-25).
- **Charging:** VBUS goes through a ferrite, a TVS of 20 V stand-off or more and 1 µF to the BQ24075. It charges at 1.0 A (0.5 A while the cell is above 38 C), holds off outside 5-43 C with "waiting to charge", stops at 4.10 V, and keeps its own timer. Its input draws at most 500 mA until the firmware has seen that no computer is attached (no USB data within 2 s); then it may draw up to 1.5 A from a wall charger. So a laptop port is never overloaded and a 5 V 2 A charger charges at the full rate. The fan cannot run while VBUS is present (Q_USB).
- **Flashing:** with the lid connected to a computer the board shows up as a USB serial and JTAG device. The Arduino IDE (board "ESP32C3 Dev Module", "USB CDC On Boot: Enabled") or `esptool` uploads over it and resets the chip by itself. If a bad program has stopped the USB port answering: top cap off, hold BOOT, press and release RESET, release BOOT; the chip then waits in its built-in download mode over the same USB socket. The firmware job writes the exact commands.
- **Logs:** the same port streams the 1 Hz CSV while USB is in (the fan off), and dumps the flash log of the last cooking tests.

---

## 6. Assembly order, tools and first power-on

The assembly-guide job turns this into illustrated pages from the CAD (section 8). The order matters for safety: **the electronics are proven on a bench supply before any cell is connected, and the cell is plugged in last.** Tools are R2's list (BP-22 to BP-27) plus three items added here: **BP-39** a bench power supply 0-30 V, 3 A or more, with a current limit (electronics.md A3); **BP-40** a 3.5 mm leather hole punch; **BP-41** a 5.5 mm nut driver.

### 6.1 Receiving and checking parts (before any assembly)

| Step | What | Tool | Pass |
|---|---|---|---|
| 1 | Count every part against the order sheets; read JLC's inspection photos of the boards | - | All present |
| 2 | Measure the blower (body, inlet, outlet, lead length) and the battery pack (diameter, length, lead exit) | Calipers | Inside the CAD envelopes (class K) |
| 3 | Dome: hole Ø99.0-99.2; flange flat on a table (no gap over 0.3 under a rule); clear enough to read print through it | Calipers, steel rule | As stated |
| 4 | Basket and coupon: count holes that pass the Ø1.40 pin and refuse the Ø1.60 pin on 20 holes; no hole takes Ø2.0; compute the open area | BP-32 pins | Open area 12.0 cm² or more (about 80 % of holes at 1.4-1.6 mm is the rough check) |
| 5 | Cartridge cap: rib height above the lip crest | Calipers' depth gauge | 2.00 ± 0.05 (JLC's report) |
| 6 | Drum top: strut length (it sets the seam width) | Calipers | As the drawing ± 0.2 |
| 7 | Print fits: hub to nut (thread runs by hand), chimney ears into the hub's L-slots, lower drum hooks onto the hub lugs | Hands | All run freely, none rattles more than about 0.5 mm |

### 6.2 Electronics on the bench (no cell, no fan module)

| Step | What | Tool | Pass |
|---|---|---|---|
| 8 | Unpowered: meter each rail to GND on both boards (BAT, VBAT_SW, +3V3, +12V_FAN) | Multimeter | No short (over 1 kΩ) |
| 9 | Bench supply at 3.7 V, 0.3 A limit, into the head board's battery plug (screw two leads into a spare BP-38 plug, red to +) | BP-39 | Current 20-80 mA; +3V3 = 3.30 ± 0.10 V |
| 10 | Reverse the supply (0.1 A limit) | BP-39 | No current; nothing warm |
| 11 | USB-C data cable to a computer; flash P1 firmware 1.0 (section 8.3 gives the commands) | Computer, BP-25 | The board appears as a USB serial port; the log prints the version and one line per second |
| 12 | Plug the 12-way cable (pin 1 to pin 1 checked first) and the power board; fit JP1 (rig bypass); bench supply now with a 3 A limit; unplug USB (the fan never runs with USB in) and press the user button (Medium) | BP-39, BP-24 | E2-J2 pin 1 at 12.0 ± 0.3 V; the flash log, read over USB afterwards, shows the INA219 at 12 V and 0 A and the board temperature near room |
| 13 | Interlocks, with the meter on E2-J2 pin 1 and Medium commanded: remove JP1; plug USB in; hold RESET; hold BOOT and press RESET; unplug the thermostat's plug | BP-24 | Each gives 0 V within 1 s (the thermostat case: 0 V and a "TSTAT" line in the log) |
| 14 | VBAT_SW (cable pin 1) with the fan off | BP-24 | 0 V |
| 15 | Sensor tab: bring a magnet within 3 mm, take it away | Magnet | CART reads 1, then 0 |
| 16 | Probes: both read room temperature; then 1 % resistor plugs (each on a 2-pin XH pigtail) in place of the probes. For the 100K B3950 probes (not the 10 kΩ set of electronics.md A3): exhaust on E2-J5 16.5 kΩ (72 C), 10.9 kΩ (85 C), 2.0 kΩ (150 C); cell on E1-J3 259 kΩ (5 C), 47.0 kΩ (43 C), 33.2 kΩ (52 C), 29.8 kΩ (55 C), 24.9 kΩ (60 C) (resistance at each threshold, B 3950 nominal; the firmware job lists the nearest standard values and the temperature each one gives) | Resistor plugs | Each threshold acts as section 5.10 says |
| 17 | Blower on E2-J2 (leads screwed into the plug by function label), bench supply 3.7 V, 4 A limit, guard on the inlet; press the button and step through Low, Medium, High | BP-39 | It spins up softly; the flash log shows the tach and the rpm targets reached; supply current at Medium about 1.9 A or less (free air draws less) |
| 18 | Thermostat on a hot plate with a thermocouple, wired into E2-J3, fan running | Hot plate, thermocouple | Opens at 145-155 C; the fan stops; the log names it |

### 6.3 Mechanical assembly

| Step | What | Tool |
|---|---|---|
| 19 | Silicone ring: lay the seat ring M-D02 on the 3 mm sheet, knife round its inner and outer edges, punch the 28 screw holes through the ring's own holes with M-X05 | Craft knife, steel rule, BP-40 |
| 20 | Dome gaskets, G1, G2, chimney, frame and plate gaskets, grommet: knife round the templates M-X03 on the 1.6 mm sheet | Craft knife, BP-40 |
| 21 | Rim: inner band and outer band under the silicone ring, seat ring on top; 12 inner screws M3 × 12 from below with washers, nuts on top; snug only | 2.5 mm key, BP-41 |
| 22 | Dome: lower gasket on the seat ring, dome flange on it, upper gasket, a spacer and a washer on each outer screw position, clamp ring; 16 outer screws M3 × 20 from below, lock nuts on top, tightened in a star pattern until each spacer stack is tight (that is the gasket stop) | 2.5 mm key, BP-41 |
| 23 | Hub: G1 on the hub flange's underside, hub down through the dome's hole; G2 on the nut; screw the nut up from below by hand until its collar stops | Hands |
| 24 | Basket: passivate (citric acid, BP-26), rinse; fit the two-layer mesh sleeve cut from BP-28 inside the cone; spring the retainer M-K02 into its groove | Gloves, flush cutters |
| 25 | Carbon: core a Ø66 plug from the block in jig M-X04, check 20 mm and Ø66 ± 0.5 | Hole saw and drill (BP-23), mask |
| 26 | Chimney: press the three magnets into the bosses' pockets from below; push the carbon plug up into the chimney so it closes the pockets | Hands |
| 27 | Pleat pack: fold media on the press M-X02 (46 pleats), clamp it in the holding comb, cut the Ø138 disc with M-X01, pot its edge into the frame with BP-20, cure 24 h | Craft knife, BP-20 gun |
| 28 | Cartridge: chimney onto the cap (3 × M3 × 6, gasket); frame onto the cap (3 × M3 × 8, gasket); O-ring cord ring into the skirt groove (cord joined with BP-21, cured); snap the basket on | 2.5 mm key |
| 29 | Cartridge into the hub well from below, turn 20 degrees to the detent; **check the nozzle**: lid upside down, feeler gauges into the slot between each pair of ribs | Feeler gauges (BP-32) |
| 30 | Module B lower drum: guard M-F01 with its clamp ring (3 × M3); sensor tab into its seat, its 3-wire cable screwed into its plug; blower gasket, blower onto the spigot with its outlet at the mark, side pads, hold-down bars (4 × M3); blower leads and tab cable up the collector wall | 2.5 mm key, small screwdriver |
| 31 | Top assembly: thermostat into its clip under the plate with paste; plate onto the drum top with its gasket (4 × M3 × 8); exhaust probe into its clip at the seam entry; all drum wires up through the plate's grommet | 2.5 mm key |
| 32 | Drum top onto the lower drum (6 × M3); check the seam gap at the four struts | 2.5 mm key, 3.7 mm gauge (feeler stack) |
| 33 | Power board: gap pad on the plate, board on (3 × M3 with nylon washers); blower, thermostat and tab wires screwed into their plugs and plugged in; probe plug in; 12-way cable plugged (pin 1 to pin 1 checked) | 2.5 mm key, small screwdriver |
| 34 | Neck over the board, cable through its slot; neck onto the drum top (4 × M3) | 2.5 mm key |
| 35 | Head: foil tape under the floor and inside the neck's top; foam pads; the cell probe taped to the pack's middle with polyimide tape; pack into the cradle; head shell onto the neck (4 × M3); light-ring segments into their seats | 2.0 / 2.5 mm keys |
| 36 | Head board: hold it above the head, plug the 12-way cable and the cell probe into its underside, lower it onto its bosses (4 × M3); **leave the battery unplugged**; button cap; leave the top cap off | 2.5 mm key |
| 37 | Drum onto the hub: bayonet, turn 30 degrees to the detent | Hands |
| 38 | Battery: meter the pack (3.0-4.2 V, red is +); screw its leads into the battery plug outside the head; plug it onto E1-J1; top cap on (3 × M3) | BP-24, small screwdriver |

### 6.4 First power-on, assembled (on a counter, no pan)

| Check | Pass |
|---|---|
| Press the button | One white sweep, then two white segments (Medium); the fan starts softly; the log reaches the Medium rpm target within about 5 s |
| Seam | Tissue strips flutter all round the seam, including the side away from the blower's outlet |
| Fresh air | A strip held at the shadow gap is drawn in |
| Hold the button 1 s | Off (or run-on if the exhaust reads hot) |
| Cartridge out | One amber segment; a press does not start the fan |
| USB in | Moving segment (charging); a press does not start the fan; the cell charges at about 1.0 A (log) |
| After 10 minutes at Medium, cold | Board temperature under 60 C; cell probe within 3 K of the room |

**Before the first cooking test** (unchanged from electronics.md A10 and A11, with P1's numbers): the flow rig sets the rpm targets on a hot run (test A1); the dummy-cell test S1 runs with a head heater of 0.2 / 0.4 / 0.7 W at Low / Medium / High (section 5.5) in place of V2's 0.3 W; thermocouples on the seat ring next to the dome flange, on the plate, on the dome and in the head. Electric or induction hobs only; never gas; never leave the PC dome on a hot pan with the fan off; a second person and the fire kit at hand.

---

## 7. Risk register

### 7.1 The gates: nothing is paid for at JLC until these are passed

| Gate | What | Who | Removes |
|---|---|---|---|
| **G1** | Dome quote from JLCCNC: price, a PC block of about 310 × 310 × 80 mm in stock, transparent polish on PC, the 3.0 mm wall accepted | Founder uploads M-D01 (STEP and drawing) | R-01 |
| **G2** | Blower ordered (with a delivery date) and its STEP model and datasheet drawing downloaded and given to CAD | Founder; CAD | R-02, R-03 |
| **G3** | Battery pack in hand or its outline confirmed in writing; HG2 sheet revision asked | Founder | R-11, R-12 |
| **G4** | Hole coupon M-K03 printed and checked, or JLC's written answer on 1.5 mm 316L walls and Ø1.5 holes on a 38 degree slope | Founder (coupon is a small first JLC3DP order) | R-06, R-07 |
| **G5** | Every board part in JLC's library and in stock on the day; rotations checked in the preview | Board job, then founder | R-13, R-14 |
| **G6** | Filter media chosen: thickness 0.6 mm or less, flat resistance 46 Pa or less at 5.3 cm/s (Gate 0 rig, or the maker's sheet) | Founder | R-21 |

### 7.2 Risks

L = likelihood, I = impact (H high, M medium, L low), before the action.

| ID | Risk | L / I | How it is removed before ordering | What cannot be removed |
|---|---|---|---|---|
| R-01 | Dome: no PC block, a high price, or poor clarity | M / H | Quote first (G1). Fall-back by ruling 6: an MJF nylon dome printed on its edge (the Ø300 flange fits the 370 × 276 × 360 mm envelope only that way [R1]). Polycarbonate windows in it are not simple (a sealed frame in a curved shell), so it is a plain opaque nylon dome for the first air tests. R1 also offers the same program in cast acrylic (clearer, but soft near 95 C): a question for the lead (9.1 item 21) | Machined PC is "near-clear", not glass [R1] |
| R-02 | Blower is a factory order with a long lead | H / H | Order first (G2); ask a second distributor; same-outline emergency part CBM-7530BF-150-493-22 (Low only) | The lead time itself |
| R-03 | Blower's real geometry (inlet, outlet, axis offset, leads) differs from R2's estimates | M / M | STEP model before M-FB01 is frozen (G2); located on its inlet; class K round the body; drum diameter rule of 3.2 | - |
| R-04 | Blower run above its 70 C rating | H / M | Low → Medium above 72 C exhaust; two spares; hot runs logged | Shorter bearing life [R2] |
| R-05 | Seam uneven or tonal with the one-sided outlet | M / M | 10.9 mm plenum; the outlet spreader arc **M-FB03** (MJF, a few dollars) is in order 1 to fit if test A7 shows a weak side | Final evenness only by test A7 |
| R-06 | Basket: JLC refuses 1.5 mm walls, holes close up, supports land on the food side | M / H | Coupon or written answer (G4); print hem down; fall-backs: SLM titanium TC4; a machined 6061 basket with drilled holes [R1] | Mass +235 g |
| R-07 | Cone open area off (holes ±0.3 mm) | M / M | Pin-gauge check (step 4); undersize holes opened by hand with a Ø1.5 drill in a pin vice (a few hundred holes: tedious but safe); +11.6 Pa at Ø1.2 is still inside Module B's margin at Medium clean | - |
| R-08 | Nozzle not at 2.0 mm: the leaf springs too weak, too stiff or creeping | M / H | The POM cap holds the rib height (class C); the springs take ±0.5 mm of stack-up; the second MJF set's hub is printed with springs 30 % stiffer; feeler check at every rib (step 29); the 1.5 mm cap is the next fall-back | Creep at 80 C over many hours (re-check after each test day) |
| R-09 | Printed hub thread binds or strips | L / H | Class T (0.35 mm); two sets; hand-run check on arrival (step 7); fall-back: machined POM hub and nut with a fine thread (ask for its quote with G1) | - |
| R-10 | Head too warm with Module B (0.4-0.85 W against V2's 0.3-0.6 W) | M / M | Series path 22-35 mΩ; S1 with P1's heater values; cell rules (52 / 55 / 60 C) | The cell's own resistance |
| R-11 | Battery pack longer or its leads stiffer than the cradle allows | M / M | G3; cradle sized for 20 × 71 plus the bend; foam pads | A second source with the same form (a specialist's 1-cell pack with leads) is not confirmed |
| R-12 | HG2 rated to 60 C on discharge | H / L | Firmware stops at 60 C (ruling 4) | Hot cooks may stop early |
| R-13 | Board parts out of stock or wrong LCSC numbers | M / H | Library survey by the board job, a second choice for every part in the BOM, G5 on the day | Stock on the day |
| R-14 | Rotation or polarity errors by the assembler | M / M | CPL review against the 3D view; JLC's preview checked by the founder; 5 bare boards per design as spares | - |
| R-15 | JLC will not hand-solder through-hole parts placed on the bottom of the head board | M / M | Board job checks the capability page; SMD versions of the headers and terminal as the planned alternative (5.2) | - |
| R-16 | No 125 C Hall switch in JLC's library | M / M | Several candidate families (5.4); a 2.7 mA part is acceptable because +3V3_SW is switched off in sleep | - |
| R-17 | LED driver's outputs need more headroom than the 3.3 V rail leaves for white LEDs | M / L | Empty footprints for three N-MOSFETs and resistors on the white channels (fit only if needed: no soldering, because the board job decides before ordering from the datasheet) | - |
| R-18 | KSD9700 mislabelled or poor at 12 V DC | M / M | Buy nine; hot-plate test of each (step 18) | - |
| R-19 | PC flange and seat ring hotter than PC's continuous limit on a hot pan | M / M | 3 mm silicone under an aluminium ring; thermocouple in the first hot test; use rules | Unknown until measured |
| R-20 | Hand-folded pack uneven or leaking at its edge | M / M | Press and holding comb; media for six packs (practice); 3.0 mm pitch; the pack's pressure drop compared on the rig against a reference | Pack-to-pack scatter |
| R-21 | Media's resistance unknown | M / H | G6; never glass-fibre H13 | Without the rig only the maker's sheet |
| R-22 | Large MJF parts warp (drum Ø123 × 55, head Ø86) | M / M | Ribs, 1.5-2.0 mm walls; seals never on a printed flat face alone; MJF set ordered twice | - |
| R-23 | The lid drops off the bayonet when lifted by the head: about 1.45 kg hangs from the drum's three hooks (V2: about 0.9 kg) | M / H | CAD sizes the hooks and the screws for 45 N (three times the weight, est.) at 80 C and checks the bayonet with a pull test on the first print | - |
| R-24 | CAD fit errors | M / H | The CAD checks of the brief section 4.3 (no interference, sweeps in assembly order, tool access, fit allowances by process) | - |
| R-25 | Module W | - | Documented second order (2.4) | Its motor, driver tuning and the printed wheel's curve |
| R-26 | Food safety | - | Assembly guide: food cooked under P1 is not eaten | No JLC material has a food-contact statement [R1] |
| R-27 | Separate shipments and import duty from three JLC sites | H / L | Order all JLC parts the same day after the gates | Cost and timing |

### 7.3 Cost (estimates, before shipping and duty)

| Item | Estimate |
|---|---|
| JLCCNC machining (dome, two POM caps, light ring, plate) | $350-1,050 [R1] |
| JLCCNC sheet metal (rim rings, bands, guard, clips, retainer, templates) | $60-170 |
| JLC3DP MJF set × 2, basket, coupon | $200-600 |
| JLCPCB (three designs, two assembled each; Standard assembly for the head board) | $130-300 |
| Bought parts, consumables, tools and safety kit (R2, plus the additions here, including the bench supply) | $650-1,050 |
| **Order 1 total** | **about $1,400-3,200** (R1's JLC-only estimate was $700-2,000) |
| Order 2 (Module W: motor, wheel, drum, adapter, driver board) | about $150-350 |

---

## 8. The work plan that follows

Five jobs, in this order; CAD and boards run in parallel once the lead has ruled on section 9. Each job writes its files under `proto/` (folder layout of the brief, section 6) and keeps a status file current as it works (this machine restarts without warning).

### 8.1 CAD job (`proto/cad/`)

**Inputs:** this document; `cad/panhalo_v4.py` and `cad/PARAMS_v4.md` (the V4 geometry to start from); R1 section 6 (design rules by process); the blower's STEP model (gate G2); the battery pack's outline (G3); the board outlines and 3D models from the board job; `bought_parts.csv`.

**Outputs:**
- A CadQuery source `proto/cad/p1.py` with a `PARAMS_P1.md` table in the V4 style, every value of section 3 as a named parameter.
- One STEP file per made part (`P1_M-..._r1.step`), the full assembly STEP with every bought part at its datasheet size and both boards as 3D models, and Module B and Module W (envelope) variants.
- A PDF drawing for every machined part with its class C and L callouts (dome, caps, plate, light ring, hub adapter), and for every sheet part (hole sizes, material, thickness).
- `checks_p1.txt` in the V4 style: flow areas of 3.7 with differences; clearances; sweeps; mass table.
- Order sheets ready to paste: one per JLC site, listing for each part the process, material, colour or finish, quantity, notes to the engineer (dome: stock, polish; basket: walls, holes, orientation; cap: rib callout).
- Pictures for the assembly guide (exploded views per step of 6.3).

**Acceptance (brief section 4.2 and 4.3):**
- No interference between any two parts (common volume 0.02 mm³ or less); every part sweeps in along its assembly direction in the order of 6.3; every screw has a straight path for its key (tool access); every captive nut has its pocket.
- Each process's rules of R1 section 6 checked per part and listed (walls, holes, gaps, edges, envelope, escape holes, thread pitch).
- Fit classes of 2.2 applied and listed per mating pair.
- Flow areas of 3.7 kept within 1 % where marked "kept"; every move reported.
- Seam: angle 30 ±3 degrees, length 6.5, width 3.72 set by the struts, net area 13.0-14.0 cm²; food room 30.0 mm; seat plane -73.0; dome flange and rim stack as 3.4.
- Bayonet hooks and the head-to-neck screws sized for 45 N (R-23); the leaf springs with strain 3 % or less and 15-25 N of preload; the snap fingers with strain 1 % or less.
- Mass table within 10 % of section 2.3's estimates, or explained.

### 8.2 Board job (`proto/pcb/`)

**Inputs:** section 5; the tool chain (`proto/pcb/TOOLING.md`, `tools/`); the CAD outlines (board discs, mounting holes, keep-outs, connector positions and the light-ring radius); electronics.md Part B for the circuits that carry over (charger, battery-rail switch, enable gating).

**Outputs:** three KiCad 9 projects (M-E01 head board, M-E02 power board, M-E03 sensor tab), each with schematic, layout, ERC and DRC reports, Gerbers and drill files, BOM and placement (CPL) files in JLCPCB's format, a STEP model, and a one-page design note (part choices with LCSC numbers and second choices, power and thermal budgets, every connector's pin-out). The library survey of TOOLING section 6, done first.

**Acceptance (brief section 4.4):**
- ERC and DRC clean against `tools/jlc/` rules; schematic parity.
- A schematic review by a second engineer (a separate review pass), with its findings closed.
- Every connector's pin-out checked against the mating part's datasheet and against the cable table of 5.3; pin 1 marked on silk.
- Power budget and thermal check: series path 35 mΩ or less (target 22); boost loss and its path into the plate; every power-board part rated to 125 C.
- Every part with an LCSC number, basic or preferred-extended where possible, stock over 100 on the day of the survey, and a second choice.
- Board 3D models imported into the CAD assembly without interference.

### 8.3 Firmware job (`proto/firmware/`)

**Inputs:** firmware 0.4 and its host harness; section 5.6 (pins), 5.10 (protections), 5.11 (changes); the board schematics.

**Outputs:** P1 firmware 1.0 (Arduino-ESP32 project for the ESP32-C3), the extended host harness, build and flash instructions (Arduino IDE and arduino-cli; esptool fall-back with BOOT and RESET), the resistor-plug values for the threshold checks of step 16, and a log-format sheet.

**Acceptance (brief section 4.5):** compiles for the ESP32-C3 with the real pin map, with no warnings that matter; the host harness passes all 0.4 scenarios and the new ones of 5.11 item 12; the I²C addresses and register writes match the parts' datasheets; the fan is off in every state where 5.10 says it must be.

### 8.4 Assembly-guide job (`proto/docs/`)

**Inputs:** section 6; the CAD pictures; the board and firmware notes; R2's tools and safety list; electronics.md A11 (safety rules).

**Outputs:** `P1_assembly_guide` (a page per step with its picture, tool, parts and check), the first-power-on checklist (6.2 and 6.4), the order list per supplier with links (from `bought_parts.csv` and the order sheets), and **the list of what is not verified** (stock, prices, listings, every UNCONFIRMED fact of this document and of R1 and R2).

**Acceptance (brief section 4.6):** every step names its part numbers and its tool; every check has a pass value; every link in the order list is from R2 or marked as new; the not-verified list is complete against section 9.2.

### 8.5 Final verification job

**Inputs:** everything above.

**Outputs:** a verification report: each item of the brief's section 4 (1 to 6) with its evidence (file and line), each gate of 7.1 with its status, each risk of 7.2 with its action done or open, and a cross-check of numbers between the CAD checks, the board notes, the firmware constants and this document.

**Acceptance:** no open item that blocks ordering; every open item that does not block ordering listed for the founder.

### 8.6 Order 2: Module W (after the motor is in hand)

1. Founder buys two or three motors of class BP-36 (with the leads and specifications listed); measures each (bell diameter, length, shaft height above the bell, mounting holes, lead length) and sends photos.
2. CAD: M-FW01 to M-FW03 for that motor; Δ_W set; wheel balance stand.
3. Boards: M-FW04 with the driver chip suited to the motor's current; its register set from the chip's motor-identification run.
4. Firmware: the Module W profile filled in; the speed limit at 1.3 × design.
5. Bench: wheel spin test in a guard box (lead 12.5 item 15), balance, then the flow rig.

---

## 9. Decisions for the lead, and what is not confirmed

### 9.1 Decisions that need the lead or the founder (with the recommendation)

Where this document departs from a direction of the brief or from a research report, it is listed here.

| # | Decision | Recommendation | Departs from |
|---|---|---|---|
| 1 | **Module W becomes a documented second order**; the first order carries its port, firmware support and every shared part (2.4) | Accept | Ruling 7.1 (two modules in the first order), as that ruling allows |
| 2 | **Module B's drum is +28.4 mm taller, not +14**; Ø123 if the blower's STEP model shows its corners within r 58, else up to Ø131 (3.2) | Accept | Ruling 7.1 "about 14 mm", R2 |
| 3 | **Grip head Ø86 × 29.5, neck Ø56 × 15** (V4 Ø74 × 23 and Ø50 × 10), for the 20 × 71 pack, its leads and the plug-in terminals; head top at z 99.9 with Module B, about 173 mm above the pan rim | Accept for P1 | V4 sizes; ruling 4 asked for the cradle size, which this implements |
| 4 | **Cartridge sensor: a Hall switch on a thumbnail JLC board (M-E03), not the reed switch** (5.7) | Accept | Brief 3.10 and R2 (reed acceptable, Littelfuse 59140 chosen) |
| 5 | **Dome hole Ø99 (V4 Ø92)**, so the clamp nut's collar can carry a printed thread with a hard stop (3.5) | Accept for the PC dome; glass keeps its own clamp later | V4 / lead D2 |
| 6 | **Pleat pitch 3.0 mm, 46 pleats, 10 mm deep** (4.2) | Accept: the coarsest pitch Module B can carry | V4 2.5 mm; answers ruling 7.2 |
| 7 | **Head board assembled on both sides** (JLC Standard, about +$43 of set-up) (5.2) | Accept | R1's "all parts on top" |
| 8 | **Basket held by three POM snap fingers on the cap** (with the V4 keys); **nozzle preload from printed leaf springs in the hub's L-slots** (3.5) | Accept; the CAD job sizes both | V4 hem snap; closes lead 12.4 item 10 and 12.6 item 13 for P1 |
| 9 | **The fall-back hole ring of lead 10.7** (12 × Ø10 at r 118, taped shut) machined into the PC dome | Include (nearly free [R1]); its edges broken R0.5 | - |
| 10 | **Lid mass about 1.8 kg** (V4 1,095 g): rim rings and the printed basket. A lighter rim (1.5 / 1.0 mm rings) saves about 100 g | Keep the 2.0 mm seat ring until the rim's temperature is measured | R1 recommended a 3.0 mm seat ring; 2.0 mm is chosen here for mass |
| 11 | **Head heat with Module B over V2's limits** (about 0.4-0.5 W at Medium, 0.7-0.85 W at High) (5.5) | Accept for P1; S1 with P1's heater values decides; the board job targets 22 mΩ | Lead 12.1 head limits (V2) |
| 12 | **Food cooked under P1 is not eaten** [R1 issue 8] | Accept; the assembly guide says so | - |
| 13 | **Seam lower lip as printed (edge about 0.3-0.5 mm)**; test A7 doubles as lead 12.4 item 15's comparison; a machined lip ring is the fix | Accept (R1's proposal) | Lead 12.1 item 1 (0.2 mm edge) |
| 14 | **Module B: Low steps up to Medium above 72 C exhaust** [R2 1.7] | Accept | Firmware 0.4 |
| 15 | **Test logs go to flash** because the fan never runs with USB connected; a Bluetooth log is optional (5.11 item 9) | Accept | - |
| 16 | **Fire thermostat under the plate, in the plenum gas, in both modules** (3.3) | Accept | Electronics.md A7 (guard in the Rev A plan, plate top in the Rev B plan) |
| 17 | **12-way cable** (adds I²C and a switched 3.3 V) instead of R2's 10-way | Accept | R2 BP-15 |
| 18 | **Module W driver on its own board (MCF8316 class, configured by the ESP32 over I²C)**, not a hobby speed controller and not on the first-order power board (5.9) | Accept | Ruling 7.1 allows a bought controller plugged into the power board or a chip on the power board; this is a JLC-made controller plugged into the power board, so the same two boards still serve both modules |
| 19 | **Order sequence:** blower and battery packs now; the hole coupon and the dome quote next; the JLC order only after gates G1-G6 (7.1) | Accept | - |
| 20 | **Rig-only interlock bypass jumper** on the power board (as electronics.md A4 JP1) | Accept, labelled and stored off the board | - |
| 21 | **Dome fall-back if the PC quote fails:** ruling 6 says a plain MJF nylon dome (opaque). R1 also offers the same machining program in cast acrylic, which is clearer and probably cheaper but softens near 95 C (fan on, pan at 230 C or below, short runs only) | Ask JLCCNC to quote acrylic with the PC dome; the lead chooses on the two quotes | R1 put acrylic first; ruling 6 does not list it |

### 9.2 Not confirmed (the check list for the founder and the jobs)

**Bought parts**
1. Blower CBM-7530BF-160-540-22: stock and lead time; its drawing (inlet diameter, outlet size and position, wheel-axis offset, holes, lead length and colours); its duty-to-speed curve, PWM frequency and tach pulses per revolution.
2. BatterySpace pack: outline, where and how the leads leave, wire type, HG2 sheet revision (60 or 75 C), price, lead time.
3. KSD9700: the trip temperature printed on each part; its rating at 12 V DC.
4. 100K probes: plug is a JST-XH housing; bead size.
5. Silicone: RS PRO 205-537 available to the US; its FDA certificate.
6. Magnets: a K&J (or other) part number for 1/8 × 1/16 in N42SH discs.
7. Products for BP-28 (40-mesh cloth), BP-29 (spacers), BP-30 (gap pad rated 150 C), BP-35 and BP-37 (pre-crimped XH kits), BP-38 (plug halves matching the board job's terminal series).
8. Filter media for route (b): thickness and flat resistance (gate G6).
9. Module W motor class BP-36 (order 2): any real product, its magnet grade, bearing grease, KV and dimensions.

**JLC**
10. JLCCNC: a PC block of about 310 × 310 × 80 mm; transparent polish on PC; the dome's price; a cast PMMA block of the same size; POM bar for Ø150 caps; anodising and bead blasting offered; sheet thicknesses 1.5 and 2.0 mm in 5052 and 0.5 mm in 304.
11. JLC3DP: 316L walls of 1.5 mm over Ø151 and Ø1.5 holes on a 38 degree slope; the metal build envelope; MJF in black (PA12S-HP, or PA12-HP dyed); the MJF envelope 370 × 276 × 360 mm.
12. JLCPCB: Standard two-sided assembly and its fee; through-hole parts on the bottom side; TG155 laminate; each part's stock on the day.

**Board parts** (all from memory or class descriptions; the board job's survey confirms or replaces each)
13. ESP32-C3-MINI-1-N4 (LCSC C2838502), HRO TYPE-C-31-M-12 (C165948), XKB TS-1187A-B-A-B (C318884): recalled numbers.
14. BQ24075RGTR, TPS63802 class, AW9523B (and its LED-mode headroom), TPS61088 class (and its temperature grade), INA219, LM75 class, a 125 C omnipolar Hall switch, a P-MOSFET of 8 mΩ or less at -2.5 V, an N-MOSFET of 4 mΩ or less, a 5 A fuse of 12 mΩ or less, the plug-in terminal series and its height, the XH headers (and SMD versions), the MCF8316 class driver (order 2).

15b. Facts about the chips used here from memory: the ESP32-C3's strapping pins (GPIO2, 8, 9), its ADC's calibrated range (about 0-2.45 V at the highest attenuation), its lack of a pulse counter, its wake pins (GPIO0-5) and its USB download mode; the BQ24075's EN1/EN2 table and its ISET, ILIM and timer formulas; the AW9523B's address and LED mode; the TPS61088's output disconnect (none: hence Q1).

**Design numbers** (every one an estimate until measured)
15. All pressures, flows, fan speeds and powers of section 4, including the plenum's loss (K 1-4) and the printed wheel's 0.85.
16. The head's heat, the cell temperatures, the runtimes and the charge times of section 5.5.
17. The seat ring's and PC flange's temperature (80-115 C [R1]).
18. Masses (section 2.3) and costs (7.3).
19. The cone's open area as printed; the nozzle gap after assembly; the leaf springs' preload and creep.
20. The blower's corner radius about its inlet axis (decides Ø123 or more).
