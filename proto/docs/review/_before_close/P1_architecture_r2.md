# PanHalo prototype P1: architecture, revision 2 (the low head, the flat motor, gas)

Date: 28 November 2026. Status: complete design definition for everything **above the lower lid** (fan drum, motor and wheel, neck, grip head, the four circuit boards, firmware plan, assembly order, gates). It replaces `proto/docs/P1_architecture.md` for these parts. The lower lid (glass dome, rim, hub, cartridge, basket) is defined in `proto/docs/P1_r2_lid_group.md`; this document takes its interface and does not change it. Nothing here has been built, bought or measured.

- **One source for every number:** `python3 proto/docs/P1_r2_checks.py` recomputes and asserts the numbers of this document (it ends with the count of checks; all pass) and prints its tables. If the script and the text differ, the script is right.
- **Sketches, to scale:** `python3 proto/docs/P1_r2_figs.py` writes `fig/arch_stack.svg` (the whole stack), `fig/arch_drum.svg` (drum, motor, hat, hub cup, wheel), `fig/arch_neck.svg` (the neck), `fig/arch_head_x.svg` and `fig/arch_head_y.svg` (the head in two sections at right angles), `fig/arch_boards.svg` (each board's faces and zones), `fig/arch_harness.svg` (the sensor boards and the cable route in the drum, seen from above).
- **Frame:** r from the lid's axis, z up, mm. **z = 0 is the dome's top surface at the hole edge (r 46).** The pans sit on the seat plane, z -73.0. Angles are counter-clockwise from +x seen from above; **+y is the back of the lid (USB-C), -y faces the cook.**
- **Rulings followed:** `proto/PROTO_BRIEF.md` section 10, and inside it 10.7 where it differs from 10.2 to 10.5. Where a ruling could not be met, section 9.1 shows why with numbers and gives a recommendation.

**How facts are tagged**

| Tag | Meaning |
|---|---|
| [brief] | `proto/PROTO_BRIEF.md` |
| [V4] | CAD V4 as built (`cad/PARAMS_v4.md`, `cad/out_v4/checks.txt`, `cad/panhalo_v4.py`) |
| [lid] | `proto/docs/P1_r2_lid_group.md` and its numbers file |
| [R1] to [R8] | the research reports in `proto/research/`; their own source tags apply |
| [E-B6], [E-B7] | `docs/electronics.md` sections B6 and B7 and their script `firmware/host_test/e1_rev3_calcs.py` |
| [gas] | `analysis/cfd/gas/gas_exterior.md` and `gas_interior.md` (models of still air; not measured) |
| (est.) | an estimate or a calculation made here (the script shows the method) |
| UNCONFIRMED | a fact nobody has checked: it is on the list in section 9.2 |

Every pressure, flow, speed, temperature, power, mass and price below is an estimate.

---

## In plain words

1. **P1 is now lower than the review design.** The top of the grip head is **127.6 mm** above the pan rim (review page 133.0; target 128; limit 133.0). With the tallest and thickest glass dome the lid ruling allows and every printed part at its worst, it reaches exactly 133.0 mm; with the 3.0 or 3.2 mm glass that is planned, 132.4 mm at worst.
2. **The fan is the review design's wheel on a small drone motor.** The motor (FlyFishRC Flash 2004) hangs upside down from a machined aluminium "hat" in the middle of the drum's top and sits wholly inside the wheel's hub. The drum's outside and its air path are exactly those of the review design: 123 mm across, 27 mm tall, the same fresh-air gap and the same seam aimed 30 degrees up.
3. **There are two main boards and two kinds of small sensor board.** The head board (battery, charging, controller, lights, button) is in the grip head. The fan board (the 9.0 V supply and the motor driver) sits on the motor's hat inside the neck, so its heat goes down into the fan's air and not up into the battery. Everything plugs or pushes in. You solder nothing.
4. **The neck must be 56 mm across, not 50.** Three things need it, each shown with numbers: the fan board with its three push-in terminals needs a 50 mm board; the wires need a 4 mm slot beside the battery inside the neck; the fire thermostat needs room on the hat. 56 mm is the largest the lead allowed. The finger room under the head is 12 mm deep, the same as the review design's.
5. **The head is 80 mm across and 17.6 mm tall.** From the bottom: nylon floor, a 1 mm aerogel disc over the neck, a thin aluminium plate, the flat battery pack, the board, the button.
6. **The battery will run warmer than hoped.** The fan board at about 80 to 88 C is only 5 mm under the pack, and its three wire terminals stand to within 0.5 mm of the head's floor. With the best floor I could fit, the pack settles at about **54 C at Medium** in a long cook in still air on induction (52 to 57 C), 58 C at Low before the firmware steps Low up to Medium. The review design's figure was 51 C. With the stack exactly as the brief drew it, the figure would be about 62 C.
   - The 60 C pack (Jauch) is inside its limit with 3 to 6 K to spare. It is the pack for the first tests, as the lead ruled.
   - The 55 C pack (the 3,000 mAh one) reaches 50 C after about half an hour at Medium. It is a pack for short cooks until the dummy-cell test says otherwise.
7. **High is held back by the battery plug.** The plug is rated 2 A. At 2 A the fan gives about 5.6 L/s at High instead of 6.0 (5.3 on a low battery, about 5.0 with a loaded filter). Low and Medium are met in full.
8. **On a gas flame P1 protects itself within minutes.** In the gas study's worst case the air round the head is 130 C at a medium flame. The fan board's own sensor then stops the fan within a few minutes, and a dummy pack in the head would reach 55 C in about 7 minutes and 60 C in about 9. Gas tests are run with a dummy pack and USB power, never with a lithium cell.
9. **The lid is over its mass target.** Drum, neck and head weigh about 242 g. With the lower lid's 1,180 g (3.0 mm glass) the lid is about **1,420 g** against a target of 1,300 g, and about 1,595 g with 4.0 mm glass. The rim and the aluminium cartridge are the extra mass [lid].
10. **Three things are not proven, and each has a fall-back already in the order:** the printed wheel has never run (two wheel designs and a spare are ordered; the firmware can run it 30 % faster); the motor driver chip's set-up is known only from search results (pads for a bought hobby speed controller are on the fan board); the gas case is a model (the gas test with its rules measures it).
11. **Buy first, measure, then order:** three Flash 2004 and two Flash 1804 motors and both battery packs are bought now and measured with calipers. The glass dome enquiry goes out at the same time. The JLC orders follow the gates in section 7.

---

## 1. P1 in one page

**What P1 is.** The first PanHalo you can hold: the review design (V2, CAD V4) rebuilt from parts that JLC makes and parts you can buy. It keeps the V2 air path, because that is what the simulations support:
- fresh air enters at the foot of the drum, goes down the hub and leaves through a 2.0 mm slot that washes the inside of the glass;
- fumes enter through the slotted cone of the basket, pass a flat pleated filter and a carbon block, and reach the fan;
- clean air leaves through a seam round the drum, aimed 30 degrees up.

**P1 in numbers** (all from the check script; estimates until measured)

| What | Value | Where |
|---|---|---|
| Top of the head above the pan rim | 127.6 mm; worst case 133.0 (limit 133.0); 132.4 at worst with 3.0 to 3.2 mm glass | 3.1 |
| Drum | Ø123, z 0.3 to 27.0; outside and air path as CAD V4; two printed parts joined by 4 screw columns | 3.2 |
| Neck | Ø56 × 10, wall 2.0, one part with the drum top | 3.5 |
| Head | Ø80 × 17.6; finger room under it 12 mm deep and 10 mm high | 3.6 |
| Motor | FlyFishRC Flash 2004 1800KV inside the wheel's hub cup; second source Flash 1804 2450KV | 3.4 |
| Wheel | CAD V4 blades: Ø80, 11 blades, exit width 8.5; a second design with 13 blades in the same order | 3.4 |
| Fan speed, clean filter, induction | Low 4,295, Medium 5,116, High 6,756 rpm for 3, 4 and 6 L/s of room air | 4.2 |
| Fan supply | 9.0 V from a step-up converter on the fan board; MCF8316A driver; battery current held at 2.0 A | 4.3 |
| High with the 2.0 A limit | 5.6 L/s at 3.7 V (5.7 full, 5.3 nearly empty); 5.0 with a loaded filter | 4.3 |
| Heat released in the head | 0.17 W at Low, 0.32 W at Medium, 0.89 W at High | 5.7 |
| Fan board and hat on induction | 82 to 88 C (pessimistic 88 to 91 C); limit 95 C | 5.8 |
| Battery pocket, long cook on induction, still air | Low 58 C (then the firmware steps up), Medium 54 C (52 to 57), High 54 C | 5.9 |
| Gas, 130 C round the head, dummy pack | 55 C after about 7 min, 60 C after about 9 min | 5.9 |
| Mass of drum, neck and head | 242 g; whole lid about 1,420 g with 3.0 mm glass (target 1,300) | 7.4 |
| Screws, plugs, wire ends | 15 M3, 9 M2; 9 plugs; 9 wire ends; no solder joints | 2.5 |

**What is in the upper lid** (section 2 has every part):

| Group | Made by JLC | Bought |
|---|---|---|
| Drum | Lower drum and drum top with the neck (printed nylon, MJF PA12), inlet guard (laser-cut stainless) | 4 screws with nuts, a silicone sponge ring |
| Fan | Hat and hub cup (machined aluminium), wheel (printed nylon; two designs) | Motor, fire thermostat, thermal pad |
| Head | Shell and button cap (printed nylon), top ring that is also the light ring (machined frosted polycarbonate), spreader plate (laser-cut aluminium) | Battery pack, aerogel sheet, silicone sheet, foil tape |
| Electronics | Head board M-E01, fan board M-E02, Hall board M-E03, probe board M-E04 (JLCPCB, assembled) | Four ready-made cables, two wires |

**What you do with your hands:** push three motor wires, two thermostat wires and four supply-wire ends into terminals; push in nine plugs; drive 15 M3 screws and 9 M2 screws; stick foil tape; balance the wheel with small pieces of foil tape while the firmware tells you where. No soldering, no crimping.

**What P1 does not try to show:** the production silicone rim, dishwasher life, food safety (food cooked under P1 is not eaten), runtime on a high gas flame (P1 must not be used on a high gas flame at all).

**The gates before you pay JLC** (section 7.1): G1 motors measured; G2 battery packs measured; G3 dome quote and sample accepted [lid]; G4 board parts in stock on the day; G5 filter media measured [R5]; G6 the board job's and CAD job's own checks clean.

---
## 2. The part list (upper lid)

### 2.1 Names and numbers

Made parts `M-<group><nn>`, bought parts `BP-nn`, files `P1_<number>_<short-name>_r<rev>`, board designators with the board number (`E2-U1` is U1 on the fan board). Groups used here: **F** fan parts (FW: the wheel module), **T** top assembly, **G** grip head, **E** boards, **X** tools. Numbers that exist in earlier files and are not used again: M-FB01 to M-FB03, M-T03 to M-T05, M-FW04, M-G04, BP-01 to BP-03, BP-15, BP-35 to BP-38. The lower lid owns M-D, M-H, M-C, M-K, M-X03, M-X06, M-X07 and BP-43 to BP-49 [lid]. New bought parts here start at BP-50.

### 2.2 Fit classes

| Class | Meaning | Value |
|---|---|---|
| **S** | Static fit between printed parts, or printed to bought | 0.3 mm per side |
| **M** | Moving fit in printed nylon (bayonet, button cap) | 0.6 mm per side |
| **L** | Located fit on a machined part | 0.1 to 0.2 mm per side, toleranced on the drawing |
| **C** | Critical machined dimension | ±0.05 mm on the PDF drawing |
| **K** | Clearance round a bought part whose size is not confirmed | 0.5 mm or more, taken up by foam |
| **N** | Captive M3 hex nut pocket in nylon | 5.8 mm across flats, depth nut + 0.3 |
| **X** | Hole for an M3 screw: nylon Ø3.5, sheet metal and boards Ø3.2 to 3.4 | [R1 6.1, 6.4] |

### 2.3 Made parts

Masses are estimates from the sizes in section 3 (MJF PA12 1.01 g/cm³, 6061 and 5052 2.70, PC 1.20, FR-4 1.85).

| No. | Part | Process, material, finish | Mass (g) | Mates with | Fastened by | Fits and critical sizes |
|---|---|---|---|---|---|---|
| **M-FW01** | Lower drum: skirt with the fresh-air chamfer, deck, bellmouth, drum wall, seam floor with the sharp lower lip, three bayonet hooks, three seat ribs, the recess for the guard with six pips, three snap hooks for the inlet sleeve, four column stubs, the lower half of the service channel, a pocket with one window for M-E03, two rails and a plug hole for the intake probe | JLC3DP MJF PA12, black (PA12S-HP, or PA12-HP dyed), matte as printed | 27 | Hub lugs and hub top [lid]; drum top (column faces); guard; inlet sleeve; M-E03; the intake probe | Bayonet on the hub (turn 30 degrees); 4 × M3 × 14 into the drum top | Outside exactly [V4] (3.2). Hooks class M to the lugs. Column faces: flat within 0.1 (they set the seam). Bellmouth R5 as printed |
| **M-F01** | Inlet guard: plain disc Ø73.9, Ø4 holes on a 4.8 mm hexagonal pitch [V4] | JLCCNC laser cut, 304, 0.5 mm, deburred | 8 | Recess under the bellmouth (z 9.5 to 10.0) | Trapped between six pips of the recess and the flange of the inlet sleeve | - |
| **M-F02** | Inlet sleeve: flange Ø72 to Ø77 × 1.0 with a tube Ø72 / Ø74.4 below it, 3.6 tall in all. It holds the guard up and carries the fresh-air seal: a ring of 3.2 mm silicone sponge under its foot that presses on the rim of the hub's well | JLC3DP MJF PA12, black | 1.5 | Deck land of M-FW01; guard; hub well rim [lid] | Three snap hooks of the lower drum and a bead of sealant, which also makes the joint airtight | Class S in the snap hooks. Foot at z 5.9 ±0.2 |
| **M-T01** | Drum top with the neck: top skin 1.5 with the R4 edge and 0.5 crown [V4], cap band, seam roof, four column heads with nut slots, neck Ø56 × 10 with the collar and four nut pockets, four pilasters in the bore that stop the hat and carry sponge pads, the upper half of the service channel, a hole in the skin, a cable groove on the skin, a cable hole in the neck foot, two rails for the exhaust probe | JLC3DP MJF PA12, black, matte | 28 | Lower drum; hat; fan board (its rim on the pilasters' sponge pads); head shell (collar); the exhaust probe | 4 × M3 × 14 from below (columns); head shell by 4 × M3 × 8 | Opening Ø52.1 for the hat flange (class L to Ø51.8). Skin flat within 0.3 over the wheel (checked on arrival). Neck bore Ø52.0 |
| **M-T02** | Hat: flange Ø51.8 × 1.5, boss Ø30 with the motor pocket Ø27.6, ceiling 1.5 or more (set at gate G1), three posts Ø6.5 tapped M3, lead slot, centre relief Ø7, seat pocket for the thermostat, key notch | JLCCNC machining, 6061-T6, black anodise (bare on the post tops and in the motor seat) | 11 | Motor base; drum top (flange top against the four pilasters; key); fan board (posts, thermal pad); thermostat | Pushed up against the pilasters by the sponge pads under the fan board, which is screwed to its posts (3 × M3 × 6); a sealant bead round the flange. Motor by 4 × M2 countersunk | **Released after the motors are measured** (3.4). Motor seat to flange underside: class C. Hole circle and lead slot from the measured motor |
| **M-FW02** | Fan wheel A: the V2 wheel [V4], 11 blades | JLC3DP MJF PA12, black; two pieces | 10 | Hub cup flange | 3 × M2 × 4 countersunk into the cup | Hub ring bore Ø30.3 on the cup's spigot Ø30.0 (class S); printed on its back plate; balanced in place |
| **M-FW02b** | Fan wheel B: 13 blades, exit angle 60 degrees, same envelope (3.4) | as M-FW02; one piece | 10 | as M-FW02 | as M-FW02 | as M-FW02 |
| **M-FW03** | Hub cup: floor 1.2 with the Ø1.50 H7 bore, wall Ø28 inside / Ø30 outside, top flange with 3 × M2 tapped | JLCCNC machining, 6061-T6, clear anodise; two pieces | 5 | Motor shaft stub and bell face; wheel | 2 × M2 countersunk into the bell face | **Released after the motors are measured.** Bore Ø1.50 H7; flange face square to the bore within 0.02 |
| **M-G01** | Head shell: floor 1.5 with a Ø54 × 0.5 recess over the neck, two kidney slots, pocket ribs, wall, four post pilasters with nut slots, USB-C notch | JLC3DP MJF PA12, black, matte | 15 | Collar of M-T01; pack; head board; top ring | 4 × M3 × 8 with washers and 3.0 mm spacers into the collar's nuts | Pocket 63.0 × 41.5 (class K to the pack). USB-C opening = plug overmould + 0.3 per side |
| **M-G02** | Top ring, which is also the light ring: flat ring Ø48.6 to Ø80, 1.2 thick, 0.8 chamfer on the outer top edge, four bosses Ø8 down to the board with counterbores for the screw heads, a 0.6 × 0.6 spigot inside the wall | JLCCNC machining, clear polycarbonate, bead-blasted on all faces (frosted). Second choice if JLC declines the part: SLS white nylon 3201PA-F, same model | 5 | Shell wall top; button cap; board (through its bosses); the 18 LEDs glow through it | 4 × M3 × 10 button head through its bosses and the board into the four posts | Class S to the shell; 0.3 all round to the button cap. **Not acrylic** [brief 10.7] |
| **M-G03** | Button cap Ø48 × 1.2 with a rim flange, a centre pad that rests on the switch, three feet that stop it 0.5 mm down, and two pockets over the BOOT and RESET switches | JLC3DP MJF PA12, black, matte | 3 | Switch E1-SW1; top ring; board (feet) | Captive under the top ring's inner edge | 0.3 all round to the ring (class S, it only moves 0.5 mm axially) |
| **M-G05** | Spreader plate Ø75 with two windows over the kidney slots and the screw bosses, six slots for the pocket's ribs and four post notches (3.6) | JLCCNC laser cut, 5052, 0.5 mm, deburred, edges broken, bright | 6 | Floor (on the silicone ring and the aerogel disc); pack | Lies loose under the pack; polyimide tape on its top face | Flat within 0.3 |
| **M-E01** | Head board (5.2) | JLCPCB, 4 layers, 1.0 mm FR-4 TG155, ENIG, black mask; **Standard assembly, both sides** | 14 | Posts; pack; cables; button cap; top ring | The four M3 × 10 screws that also hold the top ring | Outline Ø74.6 |
| **M-E02** | Fan board (5.3) | JLCPCB, 4 layers, 1.0 mm FR-4 TG170, ENIG; **Standard assembly, both sides** | 9 | Hat posts and thermal pad; pilasters of M-T01 (sponge pads); cables; wires | 3 × M3 × 6 with washers into the hat posts | Outline Ø50.0 with one slot and two edge notches |
| **M-E03** | Hall board (5.4): Hall switch, deck sensor, sockets for the drum cable and the intake probe | JLCPCB, 2 layers, 0.8 mm FR-4 TG155; Economic assembly, one side | 1 | Deck pocket of M-FW01 | Two printed snap tabs; a bead of sealant round its edge | 26 × 12; parts on the top face |
| **M-E04** | Probe board (5.4): a socket, and a sensor at the end of a narrow neck; five assembled, two fitted | JLCPCB, 2 layers, 0.8 mm; Economic assembly, one side | 0.5 each | Rails under the skin of M-T01 (exhaust air); rails under the deck of M-FW01 (intake air); the dummy pack; taped anywhere (test probe) | Slides into its rails behind a snap bump; polyimide tape elsewhere | 22 × 8, neck 2 × 10 |
| **M-X08** | Balance guard: a ring Ø100 inside, 30 high, with four feet that fit the drum top's four column heads; it is the stand while the fan board is fitted and the guard round the wheel while it is balanced | JLC3DP MJF PA12 | - | Drum top | Stands by itself | - |
| **M-X10** | Cutting template for the upper lid's sheet parts: seal ring r 35.6 / 37.2, pilaster pads 3 × 8, kidney plugs, plug for the deck hole, aerogel disc Ø53, spacers for the smaller packs | JLC3DP MJF PA12, one flat plate 2 thick | - | Sheets BP-42, BP-56 | - | - |
| **M-X09** | Dummy pack 62 × 40.5 × 8.0 with a recess in its top face for an M-E04 lying sensor-down (6.6) | JLCCNC machining, 6061, as machined | 54 | Pocket of the head | - | Its heat capacity (about 48 J/K) is close to the pack's |

**Sixteen made designs for the upper lid** (fifteen fitted: wheel B is a spare design), 16 made pieces fitted (two probe boards).

### 2.4 Bought parts (upper lid)

Links, prices and second sources for BP-04 to BP-27 are in `proto/research/bought_parts.csv`; for the motors in R6 section 4; for the packs in R7 sections 3 and 8.3; for board-level parts and cables in R8 and `R8_parts.csv`. Rows marked **new** are added by this document; every listing is UNCONFIRMED until the founder opens it (9.2).

| No. | Part | Use | Qty | Note |
|---|---|---|---|---|
| **BP-50** (new) | FlyFishRC Flash 2004 1800KV motor (26.0 × 16.5 mm, 4 × M2 base, 22 AWG leads 150 mm, N52SH stated) | Fan motor, first choice | 3 | [R6 4.1]. WREKD (US) showed stock at $20.49. **Buy first** (gate G1) |
| **BP-51** (new) | FlyFishRC Flash 1804 2450KV motor (23.8 × 16.5 mm) | Second source, same hat and hub cup | 2 | [R6 4.2]. Amazon.com B0DR8PRZ44 (single-motor option) |
| **BP-52** (new) | Jauch LP103450JH+PCM+PTC+2 WIRES 70MM, 1,920 mAh, discharge to 60 C | Pack for the first heat tests and every test near the pack limit | 1 | [R7 8.3]. DigiKey. Bare wires into E1-J2 |
| **BP-53** (new) | US Electronics USE-104060-3K-PCBJST, 3,000 mAh, discharge to 55 C, JST PH plug | Runtime pack, after the dummy-pack test | 1 | [R7 3]. **Zoro**, not DigiKey (the $350 shipping fee) |
| BP-12 (changed) | KSD9700 fire thermostat, **130 C**, normally closed, automatic reset, **metal case 20 × 7.4 × 3.6**, leads 150 mm, 24 to 18 AWG | On the hat, in series with the motor driver's supply | 5 at 130 C, 2 at 125 C, 2 at 135 C | [brief 10.7, R8 3.11]. Each one is tested on a hot plate (6.2) |
| **BP-54** (new) | Molex PicoBlade ready-made cables, both ends plugged, 28 AWG (15134 series): 6-circuit 100 mm; 5-circuit 100 mm; 2-circuit 100 mm; 2-circuit 50 mm; 2-circuit 300 mm | Head board to fan board; M-E03 to fan board; exhaust probe; intake probe; test probe | 2; 2; 3; 2; 2 | DigiKey or Mouser. Part numbers UNCONFIRMED. If PicoBlade cannot be had: JST SH with the lead's waiver [brief 10.7] |
| **BP-55** (new) | Silicone-insulated stranded wire, 22 AWG, red and black | Two supply wires, 110 mm each | 1 m each | Stripped 8 mm at both ends by you (wire stripper BP-22) |
| BP-30 | Thermal gap pad, electrically insulating, 0.5 mm, 3 W/mK class, rated 150 C or more | Fan board on the hat boss (disc Ø30 with holes) | 1 sheet | - |
| **BP-56** (new) | Aerogel insulation sheet 1.0 mm (thermal conductivity about 0.02 W/mK, rated 200 C or more) | Disc Ø53 in the head floor's recess | 1 sheet 100 × 100 or larger | Second choice: closed-cell silicone foam 1.0 mm (the pack then runs about 0.5 K warmer, est.) |
| **BP-57** (new) | Solid silicone rubber sheet 0.5 mm, 60A | Ring on the outer head floor (r 27 to 37.5) with the slot and post cut-outs | 1 sheet 150 × 150 | Cut with scissors round the spreader plate as the template |
| BP-42 | Closed-cell silicone sponge sheet 3.2 mm (the earlier CAD job's number) | Seal ring under the inlet sleeve; four pads on the neck's pilasters; plugs for the kidney slots and for the plug hole in the deck; spacers for the smaller packs | 1 sheet | - |
| BP-31 | Aluminium foil tape 50 mm, adhesive rated 150 C or more | Bright underside of the head floor; cover of the cable groove; holding the thermostat on the hat; **balance weights** | 1 roll | Check the adhesive's rating [R6 8] |
| BP-26 | Polyimide (Kapton) tape | On the spreader plate; holding probes | 1 roll | As R2 |
| **BP-58** (new) | Round spacers for M3, unthreaded, Ø5 outside × 3.0 long, stainless | Compression limiters in the head floor (4) | 8 | - |
| **BP-59** (new) | M2 A2 screws: countersunk ISO 10642 M2 × 3, × 3.5 or × 4 (motor base; the length is chosen at gate G1), M2 × 3 (bell face), M2 × 4 (wheel to cup); M2 shim washers 0.1, 0.2 and 0.3 mm | Motor, hub cup, wheel | 20 of each length; one shim set | - |
| BP-16 to BP-19 | M3 A2 screws and nuts: button head ISO 7380 M3 × 6, M3 × 10 and M3 × 14; socket cap ISO 4762 M3 × 8; hex nuts ISO 4032; washers ISO 7089 | Everything else (2.5) | 2 × the count | As R2 |
| **BP-60** (new) | Medium threadlocker rated 150 C or more (Loctite 243 class) | The two bell-face screws and the four motor-base screws | 1 small bottle | - |
| **BP-61** (new) | Silicone thermal paste rated 200 C | Motor base to hat; thermostat to its seat | 1 small tube | - |
| BP-20 | DOWSIL 748 neutral-cure silicone sealant [R5] | Bead round the hat's flange rim; the inlet sleeve to the deck; the edge of M-E03; the motor-lead slot in the hat; the sponge ring to the sleeve | (shared with the cartridge) | - |
| **BP-62** (new) | Milligram scale (0.001 g) | Weighing the balance weights | 1 | About $20 (est.) |
| BP-24, BP-25, BP-39 | Multimeter; USB-C charger 5 V 3 A and data cable 2 m; bench power supply | Section 6 | 1 each | The charger must give 3 A for bench mode |

### 2.5 Screws, nuts, plugs: the count

| Joint | Screw | Count | Thread in | Tool |
|---|---|---|---|---|
| Lower drum to drum top (four columns) | M3 × 14 button head, from below | 4 | Captive nut in each column head (class N) | 2.0 mm key |
| Fan board and hat to the drum top | M3 × 6 button head with washer, from above | 3 | Hat posts (aluminium, 5.5 mm of thread) | 2.0 mm key |
| Head shell to the neck collar | M3 × 8 socket cap with washer and 3.0 spacer, from inside the head | 4 | Captive nut in the collar (class N) | 2.5 mm key |
| Top ring and head board to the four posts | M3 × 10 button head, in the ring's counterbored bosses | 4 | Captive nut in each post | 2.0 mm key |
| **M3 total** | | **15** (12 nuts) | | |
| Motor to hat | M2 countersunk, length from gate G1 | 4 | Motor base | 1.3 mm key |
| Hub cup to the bell face | M2 × 3 countersunk | 2 | Bell face | 1.3 mm key |
| Wheel to hub cup | M2 × 4 countersunk | 3 | Cup flange (aluminium) | 1.3 mm key |
| **M2 total** | | **9** | | |

Plugs to push in: 9 (battery 1; head cable 2; drum cable 2; exhaust probe 2; intake probe 2); a test probe adds 2. Wire ends into push-in terminals: 9 (motor 3, thermostat 2, supply wires 4). **Solder joints: 0. Crimps: 0. Heat-set inserts: 0.** One screw family (M3 A2) plus the motor's M2 screws.

---
## 3. The stack, and every size

Sketches: `fig/arch_stack.svg`, `fig/arch_drum.svg`, `fig/arch_neck.svg`, `fig/arch_head_x.svg`, `fig/arch_head_y.svg`, `fig/arch_harness.svg`. All sizes in mm, nominal, in the frame of the first page. Fit classes as 2.2. The CAD job models these numbers; where the sketches and this text differ, the text and the check script are right.

### 3.1 Height, layer by layer

| Layer | Thickness | z from | z to | Above the pan rim (top of layer) |
|---|---|---|---|---|
| Pan-rim seat plane to the dome's top at the hole edge [lid] | 73.0 | -73.0 | 0.0 | 73.0 |
| Drum (foot at z 0.3; its top skin is the ceiling of the fan chamber) | 27.0 | 0.0 | 27.0 | 100.0 |
| Neck | 10.0 | 27.0 | 37.0 | 110.0 |
| Head floor, nylon (1.0 thick over the neck's bore, where a Ø54 recess takes the aerogel disc) | 1.5 | 37.0 | 38.5 | 111.5 |
| Silicone sheet on the outer floor; the 1.0 aerogel disc fills the recess and this layer over the bore | 0.5 | 38.5 | 39.0 | 112.0 |
| Aluminium spreader plate | 0.5 | 39.0 | 39.5 | 112.5 |
| Battery pack (first choice 10.0 at most) | 10.0 | 39.5 | 49.5 | 122.5 |
| Room for the pack to swell | 1.4 | 49.5 | 50.9 | 123.9 |
| Head board | 1.0 | 50.9 | 51.9 | 124.9 |
| Button switch on the board (LEDs 1.1, chips 1.0) | 1.5 | 51.9 | 53.4 | 126.4 |
| Button cap, resting on the switch; the top ring is flush with it | 1.2 | 53.4 | 54.6 | **127.6** |

| Tolerance, each at its worst | Adds |
|---|---|
| Lower lid: the tallest dome the lid ruling allows (+2.0 tall, 4.2 thick, +1 wide) and the lid's own stack [lid section 5] | +4.1 |
| Drum seat on the hub top (hub ±0.1, gasket) | +0.2 |
| Lower drum, printed: seat face to column face (MJF ±0.3) | +0.3 |
| Drum top with neck, printed: column face to collar top | +0.3 |
| Head shell, printed: floor underside to post tops | +0.3 |
| Board, switch and button cap | +0.2 |
| **Worst case** | **133.0** (limit 133.0) |
| Likely spread (root sum of squares) | ±4.1 |
| With the design glass (3.0 to 3.2 mm) the lower lid adds 3.5 at most | worst case 132.4 |

The head is 17.6 tall, 0.4 less than the brief's target of 18.0 [brief 10.3], because the lid's tolerance is larger than the brief knew. It is found by letting the button cap rest directly on the switch (no clearance layer) and giving the pack 1.4 instead of 1.5 mm to swell (14 % of the first-choice pack). **Nothing may be added to this stack.** A printed part that arrives over its tolerance is filed or re-ordered, not accepted (6.2).

### 3.2 The drum

**Outside and air path: CAD V4, unchanged.** The CAD job takes these from `cad/panhalo_v4.py` (`deck_profile`, the shell profile and the seam) and checks them against this table.

| Feature | Size |
|---|---|
| Drum outside | Ø123.0 (r 61.5), foot z 0.3, top z 27.0 at the neck, crowned 0.5 (z 26.5 at r 57.5), top edge radius 4.0 |
| Skirt | Inner r 60.0; inner chamfer from (r 60.0, z 2.3) to (r 61.0, z 0.3) |
| Deck underside | z 10.2 from r 38.6 to r 60.0; z 9.5 from r 37.0 to r 38.6 (the land the inlet sleeve seats on; V4 to r 38.5); z 11.0 from r 31.0 to r 37.0 (the recess over the guard) |
| Bellmouth | Throat r 26.0, top z 16.0; underside lip radius 5.0 about (r 31.0, z 16.0); wall 1.0 |
| Deck top | z 12.0 from r 31 to r 38; z 11.5 from r 38 to r 60 |
| Inlet guard M-F01 | Ø73.9 × 0.5 at z 9.5 to 10.0 in the recess (r 37.0): held 1.0 below the recess's ceiling by six printed pips (Ø2 at r 35.5), and up by the inlet sleeve |
| Inlet sleeve M-F02 | Flange r 36.0 to 38.5, z 8.5 to 9.5; tube r 36.0 to 37.2 from z 8.5 down to its foot at z 5.9. It stays inside the envelope of CAD V4's seal lip (r 36.0 to 37.4), so the entry to the hub's annulus beside it is 11.94 cm² (V4 11.47) |
| Fresh-air seal | Ring of 3.2 mm silicone sponge, r 35.6 to 37.2, bonded under the sleeve's foot; squeezed 1.0 mm (31 %; 22 to 41 % over the print tolerance) on the rim of the hub's well (r 35.45 to 36.6, z 3.7 [lid section 10]); about 9 N (est.); 0.35 clear of the cartridge's chimney |
| Seam, lower wall | From (r 61.5, z 18.58) down at 30 degrees to (r 55.87, z 15.33); wall 1.5 thick; sharp lower lip as printed |
| Seam, upper wall | From (r 61.5, z 22.87) to (r 55.87, z 19.62); roof 1.5 thick |
| Seam passage | 3.715 wide measured square to the flow, 6.5 long, open all round: **no struts in it** |
| Top skin | 1.5 thick; underside z 25.5 at r 26, z 25.0 at r 59; cap band r 59.0 to 61.5 |
| Bayonet hooks | 3, at 90, 205 and 330 degrees, 24 degrees long: foot r 52.0 to 57.5, **z 1.95 to 2.95** (1.0 thick; V4 1.75 to 2.75); leg r 56.0 to 57.5. They pass under the hub's lugs (underside z 3.0) and lock by a turn of 30 degrees clockwise seen from above [lid section 10] |
| Seat ribs | 3, at 0, 120 and 240 degrees: radial ribs 1.5 thick from r 42.5 to 46.5, hanging from the deck to z 4.2, which is 0.5 above the hub top |
| How the drum sits | The sponge ring pushes the drum up until the hook feet meet the lugs; that is its working height. To fit or remove it you press it down 0.5 mm onto the seat ribs (0.55 free under the lugs) and turn. A push of more than about 7 N on the head also moves it down that 0.5 mm |

**Construction: two printed parts (MJF PA12) that meet only at five faces.**

| Feature | Lower drum M-FW01 | Drum top M-T01 |
|---|---|---|
| What it carries | Skirt, deck, bellmouth, seat ribs, seam floor, hooks; the inlet guard and the inlet sleeve are fitted to it | Top skin, cap band, seam roof, neck, collar |
| Four screw columns at r 51.5, at 40, 125, 225 and 310 degrees | Stubs Ø6.0 from the deck top (z 11.5) to the joint face z 17.0, hole Ø3.5 | From the skin down to z 17.0. The lowest 5.7 mm (z 17.0 to 22.7) is a head 7.8 radial × 8.65 along the rim with a slot for the nut (5.8 across, 2.7 high, at z 19.0 to 21.7, open on one side along the rim, with a 0.3 snap bump); Ø6.0 above it; hole Ø3.5 to z 24.5 |
| Screws | M3 × 14 button head from below; the head lies under the deck in the fresh-air channel | Captive M3 nut in each column head |
| Service channel (for the drum cable) | U-section 10.0 along the rim × 6.0 radial, walls 1.0, centred r 52.5 at 285.8 degrees, open toward 270 degrees; from the deck top to z 17.0 | The same section from z 17.0 to the skin; two 0.5 lips at its open side hold the cable in; at its top a hole 9.6 × 4.3 through the skin |
| What sets the seam's width | The joint faces at z 17.0 (flat within 0.1 on each part) | The same |

- The columns' heads end 0.47 inboard of the seam entry (r 55.87) and 7.6 from the wheel's tip (the Ø6 stubs: 8.5). CAD V4 kept 12 mm between the wheel and its struts; this is closer and is a noise risk (R-6 in 7.2). The four angles are unequal on purpose (spans 85, 100, 85, 90 degrees) and keep every screw head 8 degrees or more from a hook foot, so the key reaches it.
- Why no struts in the seam and why the cable does not cross the seam [brief 10.7 asked for a widened service strut]: a strut that lets a cable plug through is 11.6 wide and 6.4 deep; the passage is only 5.63 long in plan, so the strut reaches the seam's entry and the entry's area falls from 13.04 to 12.61 cm², under the 13.0 the ruling requires. Without struts the smallest section is the entry at 13.04 cm² (CAD V4: the same). The cable goes up the service channel inboard of the seam and crosses the drum's top in a groove (3.3).

**Flow areas (cm²)**

| Section | P1 | CAD V4 | Note |
|---|---|---|---|
| Fresh air: shadow gap at the drum foot | 19.51 | 18.93 | The P1 glass has no printed band under the drum [lid] |
| Fresh air: path under the skirt | 17.90 | 17.90 | |
| Fresh air: under-deck channel at r 42 | 17.15 | 17.15 | Further out, of about 29 at r 52: four screw heads take 0.38, the intake probe with its rails about 0.7, M-E03's pocket floor 0.07. The three seat ribs take 0.27 just outside r 42 |
| Fresh air: entry to the hub's annulus beside the inlet sleeve | 11.94 | 11.47 | Annulus itself 13.01, nozzle 9.13 [lid] |
| Wheel eye, net of the hub cup | 14.17 | 13.19 | Cup r 15.0 (V4 16.0) |
| Seam entry (r 55.87) | 13.04 | 13.04 | The smallest clean-air section; ruling: 13.0 or more |
| Seam at r 58.5 | 13.66 | 13.43 | V4 net of its four struts |
| Seam exit on the drum face | 14.36 | 14.36 | |
| Columns and service channel in the fan chamber | 14 % of the rim at the column heads, 11 % at the stubs | - | Chamber section there about 44 cm², three times the seam |

### 3.3 Sensor boards and the cable route in the drum

Sketch: `fig/arch_harness.svg`. Everything sits near 270 degrees (the cook's side), over one of the cartridge's three magnets. Positions along the rim are given as **t**, in mm from the 270 degree line at r 52.5, positive in the direction the wheel turns (counter-clockwise seen from above).

| Item | Where | Sizes |
|---|---|---|
| **M-E03 Hall board**, 26 × 12 × 0.8, parts on its top face | Radial, on the 270 degree line, from r 30.5 to r 56.5, in a pocket of the deck: **top face flush at z 11.5** | Pocket 26.4 × 12.4, floor at z 10.7. Outboard of r 38.6 the deck is thickened 0.5 downward under the pocket (floor z 9.7 to 10.7). Inboard of r 38 the pocket is a window through the deck and the board bridges it. Two snap tabs; sealant round the edge |
| Hall switch on M-E03 | r 32.75, on the magnet's radius; sensing element at z 11.7 (0.2 above the board, UNCONFIRMED) | 3.55 above the magnet's face with 3.0 mm glass. The lid definition asked for exactly this [lid 7.6]. Chip 0.4 and capacitor 0.5 tall: nothing stands above z 12.0, so the wheel's clearance is CAD V4's |
| Deck sensor on M-E03 | r 40, top face | 0402 thermistor: the temperature of the drum's floor |
| J1 on M-E03, 5 circuits | r 43.0 to 54.4, t +1.8 to +6.0, mouth at t +6.0 | Side-entry socket 3.4 tall (top z 14.9, mated plug to z 15.4): outside the wheel's tip by 3.0 and below the blade exit (z 15.0 to 23.5) |
| J2 on M-E03, 2 circuits (the intake probe) | r 43.0 to 50.65, t -6.0 to -1.8, mouth at t -6.0 | As J1 |
| Plug hole in the deck | r 44.0 to 49.6, t -11.7 to -7.5 | 5.6 radial × 4.2 along the rim: the intake probe's plug comes up through it; then closed with a plug of silicone sponge |
| **Intake probe**, an M-E04 under the deck | In two printed rails, along the rim at r 48 to 56, t -36 to -14 (231 to 255 degrees); socket end at t -14, sensor at t -35 | Parts face up; board underside z 5.3, sensor at z 6.1 to 6.6 in the middle of the fresh-air channel, 3.9 or more above the hub flange (at z 2.2 or lower outboard of r 48, est. from [lid section 10]); rails hang to z 4.5 with a snap bump; one cable hook beside the plug hole |
| **Exhaust probe**, an M-E04 under the skin | In two printed rails 1.5 below the skin, along the rim at r 47 to 55, body t -3 to +9, sensor at t -12 (257 degrees) | Parts face down; socket mouth at t +9 toward the skin hole; socket underside z 19.4; 7.0 from the wheel's tip, 0.5 inboard of the seam entry. The sensor is upstream of the service channel, in the air that is about to enter the seam |
| Service channel and skin hole | r 52.5, 285.8 degrees (t +14.5) | 3.2 |
| Cable groove on top of the skin | From the skin hole to the neck's foot, radial at 285.8 degrees, r 28 to r 50.4 | 7.0 wide, 1.0 deep: floor 1.0 thick, two ridges 1.0 wide standing 0.5 above the skin. The floor rises to z 27.0 over its last 3 mm. Covered with a strip of aluminium foil tape 12 × 30, which also closes the skin hole |
| Cable hole in the neck's foot | 285.8 degrees, 275.2 to 296.4 degrees | 9.6 wide × 4.3 high (z 27.0 to 31.3): a 5-circuit plug passes flat |

**Why the parts are where they are**
- Nothing may hang under the deck where a hub lug passes when the drum is turned to lock. The drum goes on turned 30 degrees and is turned back, so the lugs (20 degrees wide at 90, 205, 330 [lid]) sweep 50 to 100, 165 to 215 and 290 to 340 degrees of the drum. The intake probe, its rails, the plug hole and the cable loop lie between 228 and 276 degrees.
- The intake sensor must stand in the fresh air on a long thin neck. A sensor on the Hall board itself would read the board, which the exhaust heats from above (most of the way from the intake's temperature to the exhaust's, est.). The probe board's neck is 10 mm of bare laminate with two 0.1 mm tracks; the reading is within about 10 % of the difference between the board's body and the air (est.), and under the deck the body is in the same fresh air.
- The exhaust probe's body hangs in the discharge near the columns' radius, 7 mm from the wheel. It blocks 2 % of the chamber's section.

**Cables in the drum** (ready-made, plug at both ends; BP-54)

| Cable | From | Route | To | Path | Bought length | Slack |
|---|---|---|---|---|---|---|
| Drum cable, 5 wires | J1 of M-E03 | Into the service channel, up to the skin hole, along the groove, through the cable hole | J5 on the fan board's underside | 64 | 100 | 36 |
| Exhaust cable, 2 wires | Exhaust probe under the skin | Skin hole, groove, cable hole | J6 on the fan board | 64 | 100 | 36 |
| Intake cable, 2 wires | Intake probe under the deck | Up through the plug hole | J2 of M-E03 | 20 | 50 | 30 (one loop under the deck, in the hook) |

The slack of the two long cables lies in the neck, in the ring-shaped space round the hat's boss. A 100 mm intake cable also works: its loop takes both hooks.

### 3.4 Motor, hat, hub cup and wheel

Sketch: `fig/arch_drum.svg`. The stack is R6's (its section 6), with the wheel of CAD V4. **The hat and the hub cup are released only after gate G1** (the motors measured, R6 section 10); the sizes marked G1 are then set from the calipers.

| Level | z | Rule |
|---|---|---|
| Fan board underside = top of the hat's three posts | 31.0 | |
| Hat boss top (thermal pad 0.5 between it and the board) | 30.5 | [brief 10.7] |
| Motor seat in the hat (the ceiling's underside) | **15.2 + H** = 28.7 for H 13.5 | G1. H is the motor's height from its base face to its bell face. The ceiling is then 1.8 thick; it must not be under 1.5 (H up to 13.8) |
| Hat flange (flush in the drum's top skin) | 25.5 to 27.0 | Its underside is 1.0 above the wheel's back plate |
| Wheel back plate | 23.5 to 24.5 | [V4] 23.5; 1.0 thick |
| Hub cup flange (the wheel sits on it) | 21.2 to 22.7 | |
| Motor bell face = hub cup floor, inside | 15.2 | R6 |
| Hub cup floor, outside (the "nose") | 14.0 | R6: 13.5 or higher |
| Shaft tip | 12.2 (stub 3.0) | R6: 11.0 or higher. Guard top at 10.0 |

| Motor (R6 figures; UNCONFIRMED until measured) | Ø | H | Stub | Seat for this motor | Gap bell to cup wall | Gap bell to hat pocket |
|---|---|---|---|---|---|---|
| FlyFishRC Flash 2004 1800KV, first choice | 26.0 | 13.5 | 3.0 | z 28.7 | 1.0 | 0.8 |
| FlyFishRC Flash 1804 2450KV, second source | 23.8 | 13.5 | 3.0 | z 28.7 | 2.1 | 1.9 |
| T-Motor F2004 1700KV (induction only) | 26.0 (est.) | 13.8 | 3.5 | 0.3 too high: the wheel sits 0.3 low, which the clearances allow, or a hat is machined for it | 1.8 | 1.7 |

R6 sets this height with laser-cut shim rings under the motor. Here the seat is machined to the measured height instead, so that the motor's base lies with its whole face on the hat, with thermal paste: one thermal joint instead of two, and one made part fewer. M2 shim washers (0.1, 0.2, 0.3) are bought only to trim a motor that differs from the batch that was measured; with washers the contact is four small rings and the motor runs hotter.

**Hat M-T02** (6061-T6, turned and milled, black anodised except the motor seat and the post tops)

| Feature | Size |
|---|---|
| Flange | Ø51.8 (in the skin's opening Ø52.1), z 25.5 to 27.0; a notch 3.2 wide × 1.2 deep in its rim at 180 degrees fits a key of the skin and fixes its angle |
| Boss | Ø30.0, from z 27.0 to 30.5 |
| Motor pocket | Ø27.6, from the flange's underside up to the seat |
| Motor screws | 4 × M2 countersunk from above (holes Ø2.2, countersink Ø4.0), on the motor's hole circle (Ø12, G1), heads flush in the boss top. The pattern is turned about the axis so that the motor's leads leave at 0 degrees (G1, item 13 of R6's list) |
| Screw length | Overall length = ceiling + thread reach, with the reach 0.3 short of the usable thread in the motor's base (G1): for a 1.8 ceiling M2 × 3.5 if the thread is 2.0 deep, M2 × 4 if 2.5, M2 × 4.5 if 3.0. A screw that is too long touches the winding (R6) |
| Centre relief | Ø7 through the ceiling (shaft end and clip, R6); the thermal pad above closes it |
| Lead slot | 4.6 wide, at 0 degrees, through the boss wall and the ceiling from r 8.0 to r 15.0, full height of the boss. Closed with sealant after the leads are through |
| Posts | 3 × Ø6.5 on r 21.0 at 15, 135 and 255 degrees, from the flange top to z 31.0, tapped M3 × 5.5 deep |
| Thermostat seat | Pocket 21 × 8 × 0.4 deep in the flange top, centred r 19.2 at 75 degrees, long side along the rim |
| How it is held | From below into the skin's opening until the flange top meets the four pilasters of the neck (3.5). The fan board is screwed to the posts; four pads of 3.2 mm silicone sponge between the board's rim and the pilasters' tops (z 29.0), squeezed to 2.0 (28 to 47 % over the tolerance), push the hat up against the pilasters with about 3 N (est.; hat, motor and wheel weigh 0.45 N). A bead of sealant round the flange's rim, laid from inside the neck, makes the joint airtight and stops any rattle |

**Hub cup M-FW03** (6061-T6, turned; clear anodised)

| Feature | Size |
|---|---|
| Floor | 1.2 thick, z 14.0 to 15.2, Ø30.0 outside; bore Ø1.50 H7 for the shaft stub (G1); 2 × M2 countersunk from below on the bell face's holes (5.0 apart, G1); a recess Ø9 × 0.3 in its top face if the bell face has a raised centre (G1); six Ø3 holes on a Ø18 circle let air through the motor |
| Wall | Ø28.0 inside, Ø30.0 outside, from the floor to z 23.7 |
| Flange | r 15.0 to 19.0, z 21.2 to 22.7; 3 × M2 tapped through on a Ø34 circle; top face square to the bore within 0.02 |
| Spigot | The top 1.0 of the wall, above the flange, enters the wheel's hub ring |

**Wheel A, M-FW02** (MJF PA12, printed standing on its back plate)

| Feature | Size |
|---|---|
| Blades [V4] | 11, backward-curved, leading edge r 27.0, tip r 40.0, 25 degrees at the inlet and 40 degrees at the exit from the tangent, 1.2 thick, exit width 8.5 (z 15.0 to 23.5 at the tip). The wheel turns counter-clockwise seen from above |
| Back plate | z 23.5 to 24.5 (1.0), r 19.5 to 40.0 |
| Hub ring | r 15.15 to 19.5, z 22.7 to 24.5 (1.8), on the cup's flange and round its spigot (0.15 per side); 3 × M2 × 4 countersunk from above into the flange |
| Shroud [V4] | 1.0 thick; lip r 29.6 to 30.6 at z 13.8 to 14.8; z 14.0 to 15.0 at the tip |
| Balance rib | r 24.0 to 25.0, 1.5 high, on the underside of the back plate (z 22.0 to 23.5), with a tick every 15 degrees and a double tick at zero. Weights of foil tape are stuck to the back plate against its inner face, where the spin presses them on |
| Mass | 9.6 g (est.) |

**Wheel B, M-FW02b:** the same envelope, hub ring, shroud and balance rib; **13 blades with 60 degrees at the exit** (25 at the inlet, 1.2 thick). The simple blade theory gives 10 % more work at the same speed; allowing for losses, 5 to 8 % more pressure (est.), which is about 3 % less speed for the same duty. It is the spare design in case wheel A needs more speed than the supply gives (4.5), and a second tone to compare (13 blades against four columns).

**Clearances** (worst case = nominal less the tolerance stack; 0.5 is the least allowed)

| Pair | Nominal | Stack | Worst | CAD V4 |
|---|---|---|---|---|
| Shroud lip to the bellmouth, radial | 1.94 | 0.85 | 1.09 | 1.09 with its lip at r 29.1 |
| Back plate to the hat flange | 1.00 | 0.45 | 0.55 | 1.20 |
| Shroud underside to the deck top | 2.50 | 0.50 | 2.00 | - |
| Cup floor to the guard | 4.00 | 0.50 | 3.50 | 4.5 |
| Wheel tip to the column heads | 7.60 | 0.60 | 7.00 | 12 to its struts |
| Motor bell to the cup wall / to the hat pocket (first choice) | 1.0 / 0.8 | 0.2 | 0.8 / 0.6 | - |

**Balancing** (R6 section 8; routine in 5.11, steps in 6.5): the wheel is balanced in place, on its own motor, with the lower drum off and the drum top standing upside down in the guard ring M-X08. 1 g·mm of unbalance at 9,000 rpm is 0.89 N of shaking force. Target 0.2 g·mm or less, which is 8.3 mg at r 24.

### 3.5 The neck

Sketch: `fig/arch_neck.svg`. The neck is one printed part with the drum top (M-T01). It is nylon over its whole height: **no screw runs from the hat to the head**, because four M3 stainless screws 12 mm long would carry 27 mW/K, as much heat as the whole air gap in the neck (5.9).

| Feature | Size |
|---|---|
| Neck | Ø56.0 outside (the largest the ruling allows), bore Ø52.0, wall 2.0, z 27.0 to 37.0; fillet R3 at its foot on the skin |
| Why 56 and not 50 | With a Ø50 neck (bore Ø46, board Ø44): the row of three terminals needs a corner radius of 24.3 against 21.5 allowed; the board's top has 560 mm² for the power stage against 700 needed; the sectors under the board are too short for the sockets (104 and 100 degrees needed of 96); and the slot for the wires beside the pack inside the bore would be 1.25 wide, less than one supply wire (1.7) |
| Finger room | Under the head, round the neck: 12 deep (r 28 to r 40). It is 10 high outside the collar (r 35 to 40) and 6 to 8 high under the collar; the four nut bosses, at the front and the back, hang 1.5 lower |
| Collar | At the neck's top: r 28.0 to 35.0, top at z 37.0; its underside is a shallow cone from z 33.0 at the neck to z 35.0 at its edge. Four bosses under it at (±16.0, ±26.5) (r 30.96), Ø9.0, merged into the neck's wall and trimmed flush with the collar's edge, down to z 32.5, each with a hexagonal pocket from below for a captive M3 nut (5.8 across flats, 2.9 deep, roof 1.6 thick to the collar's top; a 0.2 snap rim keeps the nut in) and a Ø3.5 hole |
| Pilasters in the bore | 4, at 35.5, 114.5, 205 and 350 degrees, each 20 degrees long: r 23.3 to 26.0, z 27.0 to 29.0. Their undersides stop the hat's flange (z 27.0); a pad of 3.2 mm silicone sponge on each top carries the fan board's rim |
| Key for the hat | 3.0 wide, 1.0 proud, on the skin's opening at 180 degrees, z 25.5 to 27.0 |
| Cable hole | 9.6 × 4.3 through the wall at the foot (z 27.0 to 31.3), centred 285.8 degrees |
| Fan board in the bore | Ø50.0 at z 31.0 to 32.0; 1.0 clear of the wall all round. Tallest parts on top 4.5 (to z 36.5): **0.5 under the head's floor** |
| Under the board's rim | 4.0 free (z 27.0 to 31.0) round the boss (Ø30): the four sockets (3.4), the thermostat (3.6 to 3.8 in its 0.4 seat, held down by thermal paste and a piece of aluminium foil tape) and the slack of the cables |
| Heat shield | Bright aluminium foil tape on the underside of the head's floor over the whole bore; the 1.0 aerogel disc above the floor; the two kidney slots closed with plugs of silicone sponge after wiring (3.6) |

### 3.6 The head

Sketches: `fig/arch_head_x.svg` (along the pack), `fig/arch_head_y.svg` (through the USB-C socket), `fig/arch_boards.svg`.

**Shell M-G01** (MJF PA12)

| Feature | Size |
|---|---|
| Outside | Ø80.0; bottom edge chamfer 1.0 × 45 degrees; z 37.0 to 53.4 |
| Floor | 1.5 thick (z 37.0 to 38.5). A recess Ø54 × 0.5 deep in its top face over the neck leaves 1.0 over the bore. Four bosses Ø8 at (±16.0, ±26.5), 3.0 tall (to z 40.0), with Ø5.2 holes for the steel spacers |
| Fixing to the neck | 4 × M3 × 8 socket cap screws with washers from inside the head, through the spacers (Ø5 × 3.0, they take the clamp load) into the collar's nuts. Reached with a 2.5 mm key through the two spaces beside the pack |
| Kidney slots | Two, in the floor inside the neck's bore, beside the pack: from y ±21.75 to the bore's wall (4.25 wide at the middle), cut off at x ±14.0 (28 long). **Back slot (+y): the two supply wires. Front slot (-y): the head cable and the probe cable.** A 6-circuit plug (about 9.2 × 3.6) passes flat at the middle (3.84 wide there) |
| Wall | r 38.5 to 40.0, from the floor to z 53.4 |
| Pocket for the pack | 63.0 × 41.5, long side along x. Four rib pieces 1.0 thick and 10 long at y ±20.75 to ±21.75, x ±15 to ±25, and two end stops at x ±31.5, all from the floor to z 44.5 |
| Posts | Four pilasters on the wall at (±24.5, ±24.5) (r 34.65), Ø7.0, top at z 50.9; hole Ø3.5 × 9 deep; a slot for an M3 nut (5.8 across, 2.7 high) at z 44.0 to 46.7, open toward the middle of the D-space |
| USB-C notch | In the wall at +y: 13.1 wide, from z 45.7 to the wall's top; the top ring closes it. The socket's mouth is 0.5 inside the wall's inner face; a plug with an overmould up to 12.5 × 6.5 seats fully |

**Layers on the floor** (not fixed; they lie under the pack)

| Part | Size |
|---|---|
| Aerogel disc (BP-56) | Ø53 × 1.0, in the recess; cut with scissors |
| Silicone ring (BP-57) | 0.5 thick, r 27 to 37.5, with cut-outs for the slots, ribs, posts and screw bosses; cut with the spreader plate as the template |
| Spreader plate M-G05 | 5052, 0.5 thick, Ø75, with two windows (each is a kidney cut-out run together with the two Ø9 holes for the screw bosses beside it), four slots 1.4 × 11 for the rib pieces, two for the end stops, four notches for the posts. About 1,650 mm² of it lies on the outer floor. Polyimide tape on its top face (insulation under the pack). It carries the pack's heat sideways to the outer floor and the wall |

**Packs in the pocket** (11.4 from the plate to the board's underside)

| Pack | L × W × T | Corner to the wall | Room to swell | Spacers (silicone sponge) |
|---|---|---|---|---|
| US Electronics USE-104060-3K (runtime) | 62.0 × 40.5 × 10.0 | 1.47 | 1.4 (14 %) | none |
| Jauch LP103450JH+PCM+PTC (first tests) | 54.0 × 34.5 × 10.5 | 6.46 | 0.9 (9 %) | end block 8 mm, side strips 3 mm |
| YDL 804060 (alternate, R7) | 62.0 × 40.0 × 8.0 | 1.61 | 1.4 (18 %) | 2.0 mm sheet under it |
| 104050 (alternate, R7) | 54.0 × 40.5 × 10.2 | 4.75 | 1.2 (12 %) | end block 8 mm |

The two D-shaped spaces beside the pocket (16.75 deep, 63.5 long) hold everything that hangs under the board (5.2) and the slack of the cables.

**Top: board, top ring, button cap**

| Feature | Size |
|---|---|
| Head board M-E01 | Ø74.6 × 1.0, z 50.9 to 51.9, on the four posts; 1.2 clear of the wall |
| Top ring M-G02 (frosted polycarbonate; it is the light ring) | r 24.3 to 40.0, z 53.4 to 54.6; chamfer 0.8 on its outer top edge. Four bosses Ø8 at the posts, down to the board (z 51.9), each counterbored Ø6.2 × 1.75 for a button-head screw. A spigot 0.6 × 0.6 under it, inside the wall, centres it |
| Screws | 4 × M3 × 10 button head through the ring's bosses and the board into the posts' nuts. They clamp ring and board together onto the posts |
| LEDs | 18 on the board's top at r 36.1, in three groups of six at 12 degree pitch: left (150 to 210 degrees), front (240 to 300), right (330 to 30). Every LED is 15 degrees or more from a post. They shine up through the ring; the ring's 1.2 mm edge glows too |
| Button cap M-G03 | Ø48.0 × 1.2 (z 53.4 to 54.6), 0.3 clear of the ring. Its underside rests on the switch at the centre. A rim flange (to r 25.3, 0.5 thick) under the ring's inner edge keeps it in. Three feet Ø3 at r 20 (at 90, 210 and 330 degrees) end 0.5 above the board. Two pockets Ø7 × 0.7 deep clear the BOOT and RESET switches |
| Button | Switch TS-1187A class (1.5 tall, 1.57 N, 0.25 travel) at the board's centre. A 10 N press bends the board 0.22 mm at most (span 49 between the post rows), which leaves 1.18 of the 1.4 mm above a new pack |
| Parts on the board's top | 1.5 at the switches, 1.1 at the LEDs, 1.0 elsewhere; 0.9 at most under the button cap outside its pockets |
| BOOT and RESET | Reached after the top ring and the cap are lifted off (four screws) |
| Opening the head | Four screws: ring and cap off. Lift the board on its cables (62 and 44 mm of slack). Unplug and lift the pack. The plate, the silicone ring and the disc lie loose. Four more screws: the shell comes off the neck, the plugs pass the slots |

**Materials of the top.** The ring is polycarbonate because it is the light ring, must not be acrylic [brief 10.7] and stays stiff to 125 C or more. The cap is nylon. Aluminium has no thermal use now that the power stage is in the neck; on gas a metal cap would be the hottest thing the cook touches, and a metal lid over the board cuts the Bluetooth range to a slot antenna's (the module's antenna is under the ring at the -y edge; with plastic above it the radio sees out through the top and the side). So no metal in the top.

### 3.7 The load path when the lid is lifted by its head

The lower lid hangs from the head through: collar nuts, neck, top skin, cap band, four columns, lower drum wall, three hooks, hub lugs. Load 15 N (a 1.5 kg lid). Nylon at 130 C is taken at a yield stress of 10 MPa (est.; MJF PA12 has 48 MPa at 23 C [R1]). The ruling asks for a factor of 4 or more.

| Element | Stress (MPa) | Factor |
|---|---|---|
| Collar: bearing under each captive nut (the steel spacers take the screws' clamp load) | 0.22 | 46 |
| Collar: shear of the 1.6 roof round each nut | 0.12 | 81 |
| Neck wall in tension | 0.04 | 226 |
| Neck wall in bending, lid carried on edge (15 N at 90 mm) | 0.31 | 33 |
| Top skin 1.5 as a ring plate between the neck (R3 fillet) and the cap band | 2.22 | **4.5** |
| Cap band as a ring on four columns, longest span 100 degrees | 1.62 | 6.2 |
| Column head: bearing under each captive nut | 0.22 | 46 |
| Bayonet hook foot 1.0 × 22.6, three hooks, load 1.6 from the leg | 2.12 | **4.7** |
| Bayonet hook leg 1.5 × 5.9 in tension | 0.56 | 18 |

The skin and the hook feet are the weak links, and both pass. Each printed drum is pull-tested at 45 N (three times the lid, as the lid definition asks) when it arrives (6.2). The hooks are nylon on aluminium lugs, as the lid definition requires.

### 3.8 Wires and cables between the head and the neck

| Link | From | Route | To | Path | Length | Slack |
|---|---|---|---|---|---|---|
| Supply, 2 × 22 AWG silicone wire, red and black, stripped 8 mm at each end | E1-J3 (two-pole push-in terminal under the head board, back D-space; its wire entries face the middle, x 0) | Down the back kidney slot | E2-J2 (middle push-in terminal on the fan board), along the corridor on the board's top | 66 | 110, cut by you | 44 |
| Head cable, 6 wires | E1-J5 (socket under the head board, front D-space) | Down the front kidney slot, past the board's edge in notch N2 | E2-J4 under the fan board | 38 | 100 | 62 |
| Probe cable, 2 wires (bench mode and tests) | An M-E04 in the dummy pack, or anywhere | Front kidney slot, notch N2; or out through the cable hole in the neck's foot | E2-J7 under the fan board | - | 300 | - |
| Pack | Pack's plug (USE) or two bare wires (Jauch) | In the head | E1-J1 (JST PH socket) or E1-J2 (two-pole push-in terminal) | - | as bought | - |

The slack of the head cable and the supply wires folds into the front and back D-spaces. After wiring, each kidney slot is closed round its wires with a plug cut from silicone sponge, so that the neck's hot air does not rise into the head.

---
## 4. The air path and the fan

All numbers in this section are calculated (the one-dimensional model of `analysis/model`, the fan laws and R6's motor model, in `P1_r2_checks.py`). Nothing has been measured. The motor's resistance and no-load current are estimates until gate G1 (R6 section 10).

### 4.1 What the fan has to overcome

Pressure across the fan with hot gas on induction, in Pa. Room-air flows 3, 4 and 6 L/s are 4.03, 5.10 and 7.21 L/s at the fan.

| | Low | Medium | High |
|---|---|---|---|
| CAD V4, clean filter [V4] | 89 | 125 | 216 |
| + pleated pack at 3.0 mm pitch, media at the 46 Pa rule [R5] | 6.4 | 8.1 | 11.4 |
| + carbon block 20 mm, 160 cells per square inch [R2] | 0.3 | 0.4 | 0.6 |
| + basket cone with 1.5 mm milled slots [lid] (est.) | 1.1 | 1.7 | 3.4 |
| + nozzle 9.13 cm² instead of 9.25 [lid] | 0.2 | 0.4 | 0.8 |
| **P1, clean filter** | **97** | **136** | **232** |
| P1, filter due for change (media resistance doubled) | 144 | 194 | 313 |
| Gas hob with 125 C at the fan (R6's case), clean / due | 116 / 173 | 167 / 241 | 293 / 401 |
| Gas hob with 150 C at the fan (medium flame in still air, the interior gas study), clean / due | 126 / 190 | 182 / 264 | 318 / 438 |

The drum, the wheel and the seam add nothing: they are CAD V4's (3.2). The hub cup is 1 mm slimmer than V4's, so the wheel's eye is 7 % larger.

### 4.2 Fan duty

First-choice motor (Flash 2004 1800KV), 9.0 V supply. "W at 9 V" is what the motor driver draws, with its own loss.

| Hob | Speed | Filter | Gas at the fan (C) | Pa | rpm | Torque (mN·m) | Shaft W | Motor current (A rms) | Motor loss W | Driver loss W | W at 9 V | Electrical Hz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Induction | Low | clean | 80 | 97 | 4,295 | 2.48 | 1.12 | 0.61 | 0.72 | 0.26 | 2.10 | 501 |
| Induction | Low | due | 80 | 144 | 5,037 | 3.13 | 1.65 | 0.73 | 0.93 | 0.31 | 2.90 | 588 |
| Induction | Medium | clean | 72 | 136 | 5,116 | 3.70 | 1.98 | 0.81 | 0.99 | 0.35 | 3.32 | 597 |
| Induction | Medium | due | 72 | 194 | 5,887 | 4.59 | 2.83 | 0.97 | 1.27 | 0.43 | 4.53 | 687 |
| Induction | High | clean | 62 | 232 | 6,756 | 6.76 | 4.78 | 1.32 | 1.73 | 0.65 | 7.16 | 788 |
| Induction | High | due | 62 | 313 | 7,557 | 8.14 | 6.44 | 1.55 | 2.16 | 0.83 | 9.43 | 882 |
| Gas | Low | clean | 125 | 116 | 4,952 | 2.90 | 1.50 | 0.74 | 0.95 | 0.31 | 2.76 | 578 |
| Gas | Medium | clean | 125 | 167 | 6,041 | 4.43 | 2.80 | 1.03 | 1.41 | 0.46 | 4.66 | 705 |
| Gas | High | clean | 125 | 293 | 8,188 | 8.34 | 7.15 | 1.74 | 2.76 | 0.99 | 10.90 | 955 |
| Gas | High | due | 125 | 401 | 9,243 | 10.13 | 9.80 | 2.07 | 3.57 | 1.32 | 14.69 | 1,078 |
| Gas | Medium | clean | 150 | 182 | 6,484 | 4.78 | 3.24 | 1.14 | 1.64 | 0.52 | 5.41 | 757 |
| Gas | High | clean | 150 | 318 | 8,771 | 8.99 | 8.26 | 1.93 | 3.31 | 1.17 | 12.73 | 1,023 |

- The three induction speeds are within 1 % of R6's (4,276, 5,092 and 6,720 rpm).
- The second source (Flash 1804 2450KV) does the same duties at 0.77, 1.05 and 1.73 A rms and within 3 % of the same power; the same hat and hub cup take it.
- The gas rows show what full flow would need. They are not promised: the battery limit (4.3) and the heat rules (5.11) cut in first. The interior gas study (`analysis/cfd/gas/gas_interior.md`) gives 150 C at the fan on a medium flame in still air. At 150 C, Medium is held in full down to a cell voltage of about 3.4 V; High at the 2.0 A limit gives about 4.5 L/s (4.6 full, 4.3 nearly empty).

### 4.3 The supply, and what the 2.0 A limit does

| Item | Value | Basis |
|---|---|---|
| Fan supply | **9.0 V, fixed**, from a step-up converter on the fan board (TPS61088; feedback 200 kΩ / 30.9 kΩ) | [brief 10.7, R6] |
| Speed headroom wanted | 30 % above R6's hardest duty (gas at 125 C, High, filter due): 12,016 rpm, 1,402 Hz electrical | R6; the driver's limit is 1,500 Hz. With 150 C at the fan that duty would be 9,933 rpm, which the current limit does not allow anyway |
| Voltage that needs: first choice | 7.9 V on realistic assumptions, 8.3 V with 5 % in hand, **9.02 V on the cautious ones** | 9.0 V gives 29.9 % instead of 30 % in that one corner |
| Voltage that needs: second source | 6.2 V realistic, 7.0 V cautious | |
| Battery current limit | **2.0 A**, held by the firmware through the driver's speed command (the pack plug's rating [brief 10.7]) | Hardware behind it: electronic fuse at about 0.92 A on the 9 V side (about 8.3 W) |
| Path from the cell to the step-up converter | 202 mΩ: cell 60, protection board 27, pack leads 41, plug 20, head board 34, supply wires 20 (est.) | 192 mΩ of it is inside the head |

What the fan really does with the current held at 2.0 A (first choice; "asked" is the table of 4.2):

| Speed | Filter | Cell voltage (open) | rpm | % of the speed asked | Battery A | W at 9 V | Room-air flow (L/s) |
|---|---|---|---|---|---|---|---|
| Low | clean | 3.3 to 3.9 | 4,295 | 100 | 0.78 to 0.64 | 2.10 | 3.0 |
| Low | due | 3.3 to 3.9 | 5,037 | 100 | 1.09 to 0.88 | 2.90 | 3.0 |
| Medium | clean | 3.3 to 3.9 | 5,116 | 100 | 1.25 to 1.01 | 3.32 | 4.0 |
| Medium | due | 3.3 to 3.9 | 5,887 | 100 | 1.76 to 1.40 | 4.53 | 4.0 |
| High | clean | 3.9 | 6,415 | 95 | 2.00 | 6.22 | 5.7 |
| High | clean | 3.7 | 6,259 | 93 | 2.00 | 5.82 | 5.6 |
| High | clean | 3.3 | 5,937 | 88 | 2.00 | 5.05 | 5.3 |
| High | due | 3.9 | 6,494 | 86 | 2.00 | 6.22 | 5.2 |
| High | due | 3.7 | 6,336 | 84 | 2.00 | 5.82 | 5.0 |
| High | due | 3.3 | 6,010 | 80 | 2.00 | 5.05 | 4.8 |

**Low and Medium are met in full at every cell voltage. High is 5 to 12 % short of 6.0 L/s with a clean filter and 13 to 20 % short with a loaded one.** The brief expected "a few per cent" [10.7]; the difference is the pack's own resistance and its thin leads. The limit also sets the heat in the head (5.7). Decision D-4 in section 9.1 asks whether to lower the limit to 1.6 A for the first tests.

### 4.4 Runtime

70 % of each pack's minimum capacity, battery power at 3.7 V (est.).

| Pack | Wh used | Low | Medium | High (at the limit) | Cooks of 10 min Medium + 2 min High + 5 min Low |
|---|---|---|---|---|---|
| USE-104060, 3,000 mAh (2,950 minimum) | 7.64 | 3.1 h | 1.9 h | 1.0 h | 6.8 |
| Jauch LP103450JH, 1,920 mAh | 4.97 | 2.0 h | 1.2 h | 0.7 h | 4.4 |

### 4.5 What is not proven about the fan, and the fall-back for each

| Not proven | What the design does about it | Already in the order |
|---|---|---|
| The printed wheel has never run. Its pressure may be lower than CAD V4's model | 30 % of speed in hand at 9.0 V (4.3). The bench command `fan rpm N` sets any speed up to 12,000 rpm; the log gives rpm and watts, so the real fan curve is measured on the first evening (6.4) | Wheel A twice; **wheel B** with 13 blades and more exit angle (3.4) once |
| The motor's resistance, no-load current and magnet grade are from web listings | Gate G1: three motors measured before the hat, the cup and the board are released; the driver's set-up measures the motor itself (5.11) | Three Flash 2004, two Flash 1804 |
| The MCF8316A's set-up for a 7 pole-pair motor at 500 to 1,400 Hz is known from search results only [R6, R3] | All its settings are written from the firmware over I2C and can be changed on the bench; start-up has a retry | **Pads on the fan board for a bought model-shop speed controller** (three motor pads, supply, speed signal; 5.3): it drives the same motor from the same 9 V if the chip cannot be made to work |
| Noise: the columns are 7.6 mm from the wheel's tip, CAD V4 kept 12 | Unequal column angles; nothing else in the blade's exit band but the service channel and the exhaust probe at the same radius | Wheel B (13 blades) as a second tone; the column heads can be filed slimmer |
| Balance of a printed wheel on a 1.5 mm shaft stub | Balanced in place with the head's accelerometer (5.11, 6.5); a guard ring for the bench | Foil tape, a milligram scale, M-X08 |

---
## 5. Electronics

Four board designs, all made and assembled by JLCPCB. The board job starts from the earlier schematics in `proto/pcb/` (head board, power board, Hall board: each has a design note with its calculations) and changes what this section lists. Every LCSC number is UNCONFIRMED until it is opened on jlcpcb.com/parts on the day of the order (gate G4). Sketch of all faces: `fig/arch_boards.svg`.

### 5.1 Block diagram

```
                       GRIP HEAD                                  NECK (on the motor's hat)                 DRUM
 USB-C --- charger with power path ---+--- VSYS                 
 (5 V)     BQ24075                    |
                                      +--- 3.3 V converter --- controller ESP32-C3-MINI-1 --- light ring (LED driver)
 pack --- fuse --- reverse-polarity --+                        |        |                    button, accelerometer
 (PH plug or 2 wires)   switch        |                        |        |
                                      +--- fan supply switch --|--------|--- 2 supply wires --- step-up to 9.0 V
                                           (three vetoes)      |        |                          |
                                                               |        |                       fuse chip, current monitor
                               3.3 V switched, I2C (isolated), |        |                          |
                               speed signal, speed feedback  --+--------+--- 6-wire cable        fire thermostat on the hat (130 C)
                                                                             |                     |
                                                                             |                  motor driver MCF8316A --- 3 leads --- motor
                                                                             |                     ^ held off unless the cartridge is in
                                                              two converters for the sensors       |
                                                              (hat, exhaust, intake, deck,   <-- 5-wire cable --- Hall board M-E03 (Hall switch,
                                                               spare probe, supply checks)   <-- 2-wire cable        deck sensor) <-- intake probe M-E04
                                                                                                 --- exhaust probe M-E04
```

### 5.2 Head board M-E01

| Item | Value |
|---|---|
| Outline | Round, Ø74.6; four holes Ø3.4 at (±24.5, ±24.5) for the screws that also hold the top ring |
| Build | 4 layers, 1.0 mm, FR-4 TG155, 1 oz outer copper, ENIG, black mask; JLCPCB Standard assembly on both sides |
| Position | z 50.9 to 51.9, on four posts; top face under the top ring and the button cap, underside over the pack |
| Top face | Parts 1.5 at most at the three switches, 1.1 at the LEDs, 1.0 elsewhere, 0.9 under the button cap outside its two pockets |
| Underside, over the pack (\|y\| under 21.9) | No parts except the cell sensor RT2 at (18, 0) |
| Underside, the two D-zones | Parts up to 9; everything tall |
| No through-hole part whose pins stand more than 2.0 above the top face [brief 10.7] | The USB-C socket's pegs and the pin header JP1 are the only through-hole parts: their pins are cut to 1.0 or the parts are surface-mount types |

**Fixed positions** (x, y in mm from the board's centre; +y is the back)

| Ref | Part | Face | Position | LCSC |
|---|---|---|---|---|
| U1 | ESP32-C3-MINI-1-H4X (105 C, 4 MB), 13.2 × 16.6 × 2.4 | under | x -6.0 to 10.6, y -35.1 to -21.9; **antenna at its -x end**. No copper on any layer and no parts from x -11 to -0.5, y below -21.9 | C41349510 (equal: -H4, C2934569) |
| J1 | JST S2B-PH-SM4-TB, pack plug (USE pack) | under | x 11.1 to 19.0, y -29.8 to -22.2; plug enters from -y | C295747 |
| J2 | WAGO 2060-452/998-404, two poles: the pack's two bare wires (Jauch) | under | x -18.6 to -5.5, y 22.2 to 30.1; wire entries at x -5.5, facing the middle | C2765055 |
| J3 | WAGO 2060-452/998-404, two poles: supply to the fan board | under | x 5.5 to 18.6, y 22.2 to 30.1; wire entries at x 5.5, facing the middle | C2765055 |
| J4 | GCT USB4105-GF-A, USB-C, 16 pins | under | x ±4.5, y 30.2 to 38.0: the mouth overhangs the board's edge and stops 0.5 inside the shell's wall | C3020560 |
| J5 | Molex PicoBlade 53261-0671, 6 circuits, side entry: head cable | under | x -13.0 to -8.8, y -34.4 to -21.9; plug enters from -x; 2.8 from the module's antenna end | JLC parts sourcing |
| JP1 | 2-pin 2.54 mm header with a shunt, "BENCH ONLY" | under | x 6.5 to 11.6, y 31.0 to 33.5 | C124375 |
| SW1 | TS-1187A-B-A-B, user button | top | (0, 0) | C318884 |
| SW2, SW3 | TS-1187A-B-A-B, BOOT and RESET | top | (-9.5, -0.5) and (10.0, -6.5), under the cap's two pockets | C318884 |
| D1 to D18 | 0603 LEDs at r 36.1: three groups centred at 180 (left), 270 (front) and 0 degrees (right); in each group, from its clockwise end: white -30, amber -18, white -6, white +6, red +18, white +30 degrees | top | 12 white, 3 amber, 3 red | C2290, C72038, C2286 |
| RT1 | Board sensor (10 kΩ NTC, 0402) | top | beside the charger | below |
| RT2 | Cell sensor (10 kΩ NTC, 0402) | under | (18, 0); a stack of three 10 × 10 pieces of the 0.5 thermal pad between it and the pack | below |
| U6 | LIS2DH12TR accelerometer | top | within r 15 to 30, x axis along the board's x | C110926 |

The pack's wires and the supply wires all come up through the 11 mm gap between J2 and J3 and turn into the entries. Collar screws are below the board at (±16, ±26.5); they are driven before the board goes in.

**Circuit blocks.** Kept from the earlier head-board design note unless a change is listed.

| Block | Parts | Change for revision 2 |
|---|---|---|
| Controller | U1 | MINI-1-H4X instead of the WROOM-02 (which is 20 mm long and does not fit beside the flat pack). Its land pattern is taken from Espressif's drawing or JLC's own library entry for C41349510, never drawn from memory (9.2). Pin map 5.6 |
| USB-C, protection, charger | J4, USBLC6-2SC6 (C7519), BQ24075RGTR (C15464) with its temperature window on RT1 | Socket type. The charger's programming as before: 1.0 A, 0.5 A above 38 C, input 0.5 A until no data host is seen, then 1.29 A |
| Pack input | J1 and J2 in parallel; fuse 5 A 1206 (C57525); reverse-polarity N-MOSFET in the negative lead (CSD17581Q3A, C2866708) | Two connectors for the two packs. **Only one pack connector is ever used at a time** |
| 3.3 V | TPS63001DRCR (C28060) with a 2.2 µH inductor 3 mm tall, on the underside in a D-zone | None |
| Fan supply switch | P-MOSFET CSD25402Q3A (C111356) from the battery rail to J3, soft start 0.8 ms; driven by FAN_EN | Output goes to J3 (two wires), not to a cable |
| FAN_EN vetoes (hardware) | USB present (VBUS turns a transistor on); switched 3.3 V off; controller not running (pull-downs) | The cartridge veto moves to the fan board (5.3). JP1 removes the USB veto for bench mode |
| Switched 3.3 V and bus isolator | AO3401A switch driven by the LED driver's port P1_3; two 2N7002 between the controller's bus and the cable's bus, gates on the switched rail; 4.7 kΩ pull-ups on both sides | None: this is what keeps an unpowered fan board from holding the head's bus [brief 10.7] |
| Light ring | AW9523BTQR (C148077, address 0x58), nine LED ports: white, amber and red for each of the three groups | LED positions only |
| Accelerometer | U6 on the controller's side of the bus, address 0x19 (SA0 high), INT1 to GPIO20 | New |
| Sensors | RT1 and RT2, each with 10 kΩ 0.1 % to 3.3 V and 100 nF, to GPIO0 and GPIO1 | On-board parts instead of plugged probes |
| Test pads, top face, Ø1.5, under the top ring between r 26 and r 33 | VBUS, VSYS, VBAT, GND (two), +3V3, +3V3_SW, VBAT_SW, FAN_EN, SDA, SCL, SPEED, FG, EN, GPIO9 | Reachable with the top ring off |

### 5.3 Fan board M-E02 (new design)

| Item | Value |
|---|---|
| Outline | Round, Ø50.0; one slot 7.5 × 5.2 for the motor's leads (x 8.0 to 15.5, y -2.4 to 2.8); two edge notches: N1 4.5 wide × 2.2 deep at 151 degrees (thermostat leads), N2 7.0 × 1.5 at 235 degrees (head cable and probe cable); three holes Ø3.4 at r 21.0, at 15, 135 and 255 degrees, plated and tied to ground |
| Build | 4 layers, 1.0 mm, FR-4 TG170, 1 oz outer copper, ENIG; JLCPCB Standard assembly on both sides. Capacitors X7R or better; every part rated 105 C or more, the connectors included |
| Position | z 31.0 to 32.0 in the neck. Underside on the hat: a ground copper area from r 4 to r 14.5 without solder mask lies on the 0.5 thermal pad on the boss; thermal vias under the driver, the converter and the inductor |
| Top face | Parts 4.5 at most (the terminals); 0.5 remains to the head's floor |
| Underside | Parts only on the ring from r 15.5 to r 24.3, 3.5 at most (the sockets are 3.4) |

**Top face: fixed features and zones** (mm from the board's centre; the board job places the parts inside the zones)

| Feature | x | y | Tallest part |
|---|---|---|---|
| J3 thermostat (WAGO 2060-453/998-404, C2765056; poles 1 and 3 used) | -17.85 to -5.95 | -16.5 to -3.4 | 4.5 |
| J2 supply from the head (same part; pole 1 +, pole 3 -) | -5.95 to 5.95 | -16.5 to -3.4 | 4.5 |
| J1 motor U, V, W (same part) | 5.95 to 17.85 | -16.5 to -3.4 | 4.5 |
| Wiring lane: the wire entries of all three terminals face it | -24 to 24 | -3.4 to 3.6 | 1.0 |
| Slot for the motor leads | 8.0 to 15.5 | -2.4 to 2.8 | - |
| Corridor for the two supply wires (they come down the back kidney slot) | -2.5 to 2.5 | 3.6 to 22.0 | 1.2 |
| Z1 motor driver with its capacitors | -11.5 to -3.0 | 4.6 to 12.0 | 1.0 |
| Z2 step-up: inductor (7.0 × 6.6 × 3.0) | 3.0 to 10.0 | 4.6 to 11.6 | 4.0 |
| Z2 step-up: converter chip, feedback, capacitors | 3.0 to 13.0 | 12.6 to 17.0 | 2.0 |
| Z3 fuse chip, current monitor and shunt, the two converters for the sensors, bus isolator | -10.5 to -3.0 | 13.0 to 19.5 | 1.2 |
| Z4 pads for a model-shop speed controller; test pads | 13.5 to 18.5 | 9.5 to 15.0 | 0.1 |
| Three screw heads with washers Ø7 | at r 21.0, 15 / 135 / 255 degrees | | 2.2 |
| Hat sensor RT1 (10 kΩ NTC, 0402) | in the corridor at (0, 8), on a copper island stitched by vias to the underside's pad area | | 0.5 |

**Underside ring** (degrees counter-clockwise from +x, seen from above; the sockets are side-entry, 4.2 deep, centred on r 20.8, their mouths facing along the rim)

| Feature | From | To | Sector |
|---|---|---|---|
| Thermostat on the hat's flange (not on the board): body 20 × 7.4 centred r 19.2 | 44 | 106 | A (27 to 123) |
| J7 spare probe, PicoBlade 53261-0271; plug enters from the 190 degree side | 152.5 | 173.6 | B (147 to 243) |
| J4 head cable, 53261-0671; plug enters from the 243 degree side, under notch N2 | 192.0 | 226.8 | B |
| J5 drum cable, 53261-0571; plug enters from the 270 degree side, beside the cable hole in the neck's foot | 286.6 | 318.0 | C (267 to 363) |
| J6 exhaust probe, 53261-0271; plug enters from the 321 degree side | 337.9 | 359.0 | C |

Each socket has 6.0 mm free in front of its mouth for the plug and the bend of its wires. The thermostat's two leads leave its 106 degree end, pass the post at 135 degrees on the inside (between the post and the boss, 2.75 wide), come up through notch N1, run along the board's left rim to the wiring lane and enter J3. The sectors need 75, 89 and 86 degrees of the 97 between two posts.

**Parts**

| Ref | Part | LCSC | Use and setting |
|---|---|---|---|
| U1 | TI MCF8316A1VRGFR, sensorless field-oriented motor driver, VQFN-40 | C3681167 | Motor driver. I2C address 0x01. Supply VM = 9 V after the thermostat. DRVOFF from the Hall switch (below). SPEED/WAKE from cable pin 5 through 10 kΩ, with 100 kΩ to ground on the board (no cable, no wake). FG (open drain, 10 kΩ to +3V3_SW) to cable pin 6 |
| U2 | TI TPS61088RHLR step-up converter | C87357 | 3.0 to 4.4 V in, **9.0 V out**: feedback 200 kΩ / 30.9 kΩ; switch-current limit about 4.3 A (resistor from the data sheet's formula, UNCONFIRMED); enabled when the supply wires are live |
| L1 | Sunlord MWSA0603S-3R3MT, 3.3 µH, 7.0 × 6.6 × 3.0 | C408446 | Step-up inductor |
| U3 | TI TPS259621DDAR electronic fuse | C2155774 | In the 9 V line: limit about 0.92 A (8.3 W), over-voltage clamp, retry |
| U4, R1 | TI INA219AIDCNR + shunt 20 mΩ 1 % 1206 | C87469 | Volts, amps and watts of the 9 V line after the fuse chip. Address 0x40 |
| U5 | TI ADS1115IDGSR, address 0x48 | C37593 | Inputs: exhaust (J6), intake (J5 pin 4), deck (J5 pin 5), spare probe (J7). Each sensor has 3.3 kΩ 0.1 % to +3V3_SW and 100 nF |
| U6 | TI ADS1115IDGSR, address 0x49 | C37593 | Inputs: hat sensor RT1; the Hall switch's level; VM through 100 kΩ / 33 kΩ (shows an open thermostat); +3V3_SW through 10 kΩ / 10 kΩ (the reference for the sensor readings) |
| Q1, Q2 | 2N7002 pair | C8545 | Bus isolator for U1 alone: gates on U1's own 3.3 V output (AVDD), 4.7 kΩ pull-ups on U1's side to AVDD. U1 has no supply when the thermostat is open or the fan is off; the other chips stay on the bus |
| RT1 and all sensors on M-E03 and M-E04 | NTC 10 kΩ, B about 3380, 0402, **rated 150 C** (Murata NCU15XH103 class) | UNCONFIRMED; second choice the 125 C NCP15XH103F03RC | |
| J1 to J3 | WAGO 2060-453/998-404, 105 C, 24 to 18 AWG, 9 A | C2765056 | Second source DORABO DB2062-4.0-3P (C7435486) only with the lead's waiver |
| J4 to J7 | Molex PicoBlade 53261 side-entry headers, 105 C | JLC parts sourcing | If they cannot be had: JST SH (C160405, C160402 and a 5-pole type) with the lead's waiver and other cables [brief 10.7] |
| Pads P1 to P6, 2 × 3 mm | - | - | Motor U, V, W; 9 V after the thermostat; ground; the speed signal. For a bought model-shop speed controller if U1 cannot be made to drive the motor. **Using them needs six solder joints: they are the fall-back, not part of the normal build** |
| Test pads Ø1.5 | - | - | VBAT_SW, +9V, 9V after the fuse chip, VM, GND (two), +3V3_SW, AVDD, SDA, SCL, FG, SPEED, DRVOFF, nFAULT |

**The hardware interlock.** The Hall switch's output (push-pull, low when a cartridge magnet is under it) goes through 1 kΩ straight to the driver's DRVOFF pin, with 10 kΩ from DRVOFF up to the driver's own 3.3 V. Cartridge in: DRVOFF low, the driver may run. Cartridge out or turned 20 degrees, the Hall board unplugged, or its cable broken: DRVOFF high, the power stage is off, whatever the firmware says. If the switched 3.3 V is off, the Hall switch is unpowered and could hold its output low; the head board's veto "switched 3.3 V off" then keeps the fan supply off, so the motor has no power either.

**The supply path on the fan board:** J2 (from the head) to the step-up converter, 9.0 V, fuse chip U3, shunt R1, J3 pole 1, out to the thermostat on the hat, back on J3 pole 3, bulk capacitors, VM of the driver. An open thermostat takes the driver's supply away; the measuring chips stay alive and report it.

### 5.4 The small boards

| Board | Outline | Build | Parts (all on one face) | Connector |
|---|---|---|---|---|
| **M-E03 Hall board** | 26.0 × 12.0, corners R1; frame: x from its inner end (r 30.5), y across (+y with the swirl) | 2 layers, 0.8 mm, TG155, ENIG; Economic assembly | U1 TMAG5231C1DQDMRR Hall switch (C5220594) at x 2.25, y 0; C1 100 nF beside it; RT1 deck sensor at x 9.5, y 0; nothing over 0.5 tall inboard of x 9.5 | J1 PicoBlade 53261-0571 at x 12.5 to 23.9, y 1.8 to 6.0, mouth at the +y edge. J2 53261-0271 at x 12.5 to 20.15, y -6.0 to -1.8, mouth at the -y edge |
| **M-E04 probe board** | Body 12.0 × 8.0 with a neck 2.0 wide × 10.0 long from the middle of one short side (22.0 long in all) | 2 layers, 0.8 mm, TG155, ENIG; Economic assembly | RT1 sensor at the neck's tip. On the neck: no copper but two tracks 0.10 to 0.13 wide, one on each face | J1 PicoBlade 53261-0271 across the body's free end, mouth at the edge |

The Hall board's design note (`proto/pcb/hall_board/DESIGN.md`) stays valid for the switch and its margins, with the new outline and connectors. With the sensing element 3.55 above the magnet the field is about 27 mT cold on the axis against a 4.0 mT operate point; the lid definition gives 4.3 times at worst with 3.0 mm glass and 2.2 times with 4.2 mm. With the cartridge unlocked (magnet 11.4 away) the field is under about 0.7 mT (est.) against a release point of about 1.0 mT (UNCONFIRMED).

Five M-E04 are assembled: exhaust, intake, the dummy pack, two spares. Five M-E03 are assembled (JLC's minimum); one is fitted.

### 5.5 Connectors, cables and pin-outs

| Link | On the head board | On the fan board | Cable or wire | Pins |
|---|---|---|---|---|
| Supply | E1-J3, two-pole push-in terminal | E2-J2, three-pole push-in terminal | Two 22 AWG silicone wires, 110 mm, red and black | Red: pole 1 (+) at both ends. Black: pole 2 on E1-J3, pole 3 on E2-J2 |
| Head cable | E1-J5, 6 circuits | E2-J4, 6 circuits | PicoBlade 6-wire, 100 mm | 1 +3V3_SW, 2 GND, 3 SDA, 4 SCL, 5 SPEED, 6 FG |
| Drum cable | - | E2-J5, 5 circuits (to E3-J1) | PicoBlade 5-wire, 100 mm | 1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK |
| Exhaust probe | - | E2-J6, 2 circuits | PicoBlade 2-wire, 100 mm | 1 sensor, 2 GND |
| Intake probe | - | E3-J2 on the Hall board | PicoBlade 2-wire, 50 mm | 1 sensor, 2 GND |
| Spare probe | - | E2-J7, 2 circuits | PicoBlade 2-wire, 300 mm | 1 sensor, 2 GND |
| Motor | - | E2-J1, three-pole push-in terminal | The motor's own three 22 AWG leads, cut to length and stripped 8 mm | Any order; swapping two leads reverses the wheel |
| Thermostat | - | E2-J3, poles 1 and 3 | The thermostat's own two leads, cut to about 70 mm and stripped 8 mm | Either way round |
| Pack | E1-J1 (PH plug: pin 1 +) or E1-J2 (pole 1 +, pole 2 -) | - | As bought | **Checked with a meter before every first connection** (6.2): plug polarity has no standard [R7] |
| USB-C | E1-J4 | - | Any charger; a data cable for flashing and logs | - |

- The signal cable has six wires, not the four of the ruling [brief 10.7]: the fifth carries a speed signal from the controller (the driver's SPEED/WAKE pin, and the model-shop controller if that fall-back is used), the sixth the driver's speed feedback (FG). Speed and faults are still commanded and read over I2C; the two extra wires let the firmware cross-check the speed without the bus and keep the fall-back possible. Decision D-6.
- **The ready-made cables decide the pin order.** A bought cable may join pin 1 to pin 1 or pin 1 to pin N. The cables are bought first and beeped through with the meter (gate G4), and the board job sets the socket pin order of the fan board and the Hall board to suit before the boards are ordered.
- Wire current: the supply wires carry up to 2.0 A (22 AWG silicone: rated far above); each signal wire under 20 mA.

### 5.6 Controller pins and the I2C bus

| GPIO | Net | Use |
|---|---|---|
| 0 | NTC_BOARD | Board sensor RT1 (analogue) |
| 1 | NTC_CELL | Cell sensor RT2 (analogue) |
| 2 | SCL | I2C clock, 4.7 kΩ to 3.3 V (also holds this strapping pin high) |
| 3 | BATSENSE | Battery voltage through a divider (analogue) |
| 4 | BTN | User button, active low |
| 5 | PGOOD_N | Charger: USB power present |
| 6 | CHG_CE | Charger enable (high = charging off) |
| 7 | FG_IN | Speed feedback from the motor driver (cable pin 6) |
| 8 | SDA | I2C data, 4.7 kΩ to 3.3 V (strapping pin, high) |
| 9 | BOOT | BOOT switch (strapping pin) |
| 10 | FAN_EN | Fan supply switch, through 1 kΩ; three hardware vetoes pull it low |
| 18, 19 | USB D-, D+ | Built-in USB: flashing, logs, console |
| 20 | ACC_INT | Accelerometer interrupt |
| 21 | SPEED_PWM | Speed signal to cable pin 5 |

| Chip | Address | Where | Powered from |
|---|---|---|---|
| AW9523B LED driver and port expander | 0x58 | Head, controller's side of the isolator | 3.3 V |
| LIS2DH12 accelerometer | 0x19 | Head, controller's side | 3.3 V |
| INA219 fan supply monitor | 0x40 | Fan board | +3V3_SW |
| ADS1115 no. 1 (exhaust, intake, deck, spare probe) | 0x48 | Fan board | +3V3_SW |
| ADS1115 no. 2 (hat, Hall level, VM, reference) | 0x49 | Fan board | +3V3_SW |
| MCF8316A motor driver | 0x01 | Fan board, behind its own isolator | Its own 3.3 V, from the 9 V after the thermostat |

- **Speed 100 kHz.** The cable side has about 115 pF with 4.7 kΩ: rise time about 460 ns (standard mode allows 1,000 ns; fast mode 300 ns would be broken).
- **An unpowered fan board cannot hold the head's bus:** with +3V3_SW off the head's isolator is open. **An unpowered driver cannot hold the fan board's bus:** its own isolator is open until its 3.3 V is up. If a chip holds the bus low anyway, the firmware switches +3V3_SW off and on.
- The accelerometer is on the controller's side so that it works with the fan board off. During balancing it is read at 400 samples a second, which takes 22 % of the bus.
- Cable length on the bus: 100 mm plus about 60 mm of tracks.

### 5.7 Power tree and the heat on each board

First-choice motor, clean filter, battery current held at 2.0 A. All in W (est.).

| Speed | Cell voltage (open) | Battery A | W at 9 V | Motor loss | Driver | Step-up | Fuse chip, thermostat, shunt | **Fan board** | **Head** | of which in the cell |
|---|---|---|---|---|---|---|---|---|---|---|
| Low | 3.7 | 0.67 | 2.10 | 0.72 | 0.26 | 0.21 | 0.01 | **0.49** | **0.17** | 0.03 |
| Low, filter due | 3.7 | 0.94 | 2.90 | 0.93 | 0.31 | 0.30 | 0.02 | 0.64 | 0.25 | 0.05 |
| Medium | 3.9 | 1.01 | 3.32 | 0.99 | 0.35 | 0.29 | 0.02 | 0.67 | 0.30 | 0.06 |
| Medium | 3.7 | 1.08 | 3.32 | 0.99 | 0.35 | 0.31 | 0.02 | **0.69** | **0.32** | 0.07 |
| Medium | 3.3 | 1.25 | 3.32 | 0.99 | 0.35 | 0.37 | 0.02 | 0.75 | 0.40 | 0.09 |
| Medium, filter due | 3.7 | 1.50 | 4.53 | 1.27 | 0.43 | 0.43 | 0.04 | 0.93 | 0.53 | 0.14 |
| High (at the limit) | 3.7 | 2.00 | 5.82 | 1.48 | 0.54 | 0.58 | 0.07 | **1.23** | **0.89** | 0.24 |

- **Head:** controller, 3.3 V converter and light ring 0.08 to 0.12 W; the rest is current squared times the 192 mΩ between the cell's chemistry and the supply wires (cell 60, protection board 27, leads 41, plug 20, fuse, switches and copper 34, half the wires 10).
- **The ruling's limits for the head are 0.3 W at Medium and 0.6 W at High** [brief 10.7]. Medium is 0.30 to 0.40 W, over the limit below about 3.9 V. High at 2.0 A is 0.89 W. To hold 0.6 W the battery current would have to be held at 1.58 A, which gives 5.1 L/s at High. Decision D-4.
- **Fan board:** all of it goes down into the hat through the thermal pad (0.26 K/W, est.), together with about half of the motor's loss through its base.

### 5.8 How hot the fan board runs, and how big the hat must be

The hat is cooled by the fan's own air: by the wheel's back plate spinning 1.0 mm under its flange, and through the motor. On induction that air is the exhaust, at 80 C (Low), 72 C (Medium) and 62 C (High). Central estimate, with the pessimistic one in brackets; no heat is counted as lost upward.

| Hat flange | Area facing the wheel (mm²) | Low | Medium | High at the 2.0 A limit |
|---|---|---|---|---|
| Ø40 (CAD V4's plate) | 658 | 92 (96) | 90 (95) | 92 (101) |
| Ø46.8 (the most a Ø50 neck allows) | 1,122 | 90 (93) | 86 (90) | 85 (93) |
| **Ø51.8 (P1)** | 1,509 | **88 (91)** | **83 (88)** | **82 (88)** |

- The ruling's limit is 95 C or less on induction: the smallest flange that holds it is Ø38 on the central estimate and Ø45 on the pessimistic one. P1's Ø51.8 fills the neck and has 4 to 7 K in hand.
- Hottest parts at High with the hat at 88 C: driver junction about 102 C, step-up junction about 103 C, inductor about 100 C, against ratings of 150, 125 to 150 and 125 C. The terminals and sockets are 105 C parts at about 85 to 90 C.
- The firmware stops the fan at 115 C on the hat sensor; the thermostat on the hat opens at 130 C [brief 10.7].
- On gas the exhaust is hotter than the hat can shed: on a medium flame in still air (150 C at the fan) the hat would settle at about 154 C. The firmware stops long before (5.11).

### 5.9 The battery pocket: heat balance

This is `docs/electronics.md` section B7 redone with its own script (`e1_rev3_calcs.py`: the same air temperatures round the head and the same surface coefficients) for the new head. Model: the pack with the board as one mass, the shell as a second, the hat as a third; induction, still air (the worst case), fixed speed, start at 25 C. Model estimates, not measured; the brackets are the optimistic and pessimistic sets of the same script.

**How heat reaches the pocket from below.** The fan board is at 82 to 88 C, 5 mm under the pack, and its tallest parts stand to 0.5 mm from the floor.

| Path through the neck's bore | Baseline floor (mW/K) | The brief's stack: 0.5 mm pad under the whole pack, no plate |
|---|---|---|
| Over the three terminals (gap 0.5) | 6.9 | 10.2 |
| Over the inductor | 0.4 | 0.5 |
| Over the other parts | 1.7 | 2.0 |
| Over the bare board (gap 5.0) | 5.9 | 6.5 |
| Radiation (bright foil facing the board) | 0.7 | 0.7 |
| **Sum** | **15.6** | **19.9** |
| The wires and the cable | 3.0 | 3.0 |
| Pack to shell (how well the pack can lose heat sideways) | 340 | 70 |

The terminals carry almost half. The aerogel disc is twice as thick over them as the brief's pad, and the aluminium plate with the silicone ring ties the pack to the cooler outer floor, which the single pad cut off.

**Pocket temperature, C**

| Floor | Speed | Heat in the head (W) | Heat from the neck (W) | After 20 min | After 60 min | Settles at | Minutes to 50 C | Minutes to 55 C |
|---|---|---|---|---|---|---|---|---|
| **Baseline** | Low | 0.17 | 0.47 | 48 | 57 | **58** (56 to 59) | 23 | 40 |
| **Baseline** | Medium | 0.32 | 0.46 | 46 | 53 | **54** (52 to 57) | 32 | never |
| **Baseline** | High at 2.0 A | 0.89 | 0.43 | 46 | 54 | **54** (51 to 59); the cell itself 55.5 | 30 | never |
| The brief's stack | Medium | 0.32 | 0.40 | 47 | 60 | 62 (58 to 68) | 24 | 35 |
| Baseline with the fan board 0.6 lower | Medium | 0.32 | 0.42 | 45 | 53 | 53 (51 to 56) | 34 | never |
| "Gas head": 3.0 mm of aerogel, head 2.0 taller [brief 10.6] | Medium | 0.32 | 0.33 | 44 | 52 | 52 (51 to 55) | 39 | never |

Low is the warmest speed because its exhaust is the hottest (80 C). The firmware's step-up rule deals with it:

| Pack and rule | Case | Started at Low: steps up to Medium after | Peak | After 90 min | Stops? |
|---|---|---|---|---|---|
| 60 C pack (Jauch): step up at 55, stop at 60 | central | 40 min | 55.2 | 53.9 | no |
| 60 C pack (Jauch) | pessimistic | 38 min | 56.6 | 56.6 | no |
| 55 C pack (USE): step up at 50, stop at 55 | central | 23 min | 53.8 | 53.8 | no |
| 55 C pack (USE) | pessimistic | 24 min | 56.5 | 56.5 | **at 48 min** |

**What follows**
- The 60 C pack is inside its limit in every case, with 3 to 6 K in hand at Medium. It is the pack for the first tests [brief 10.7].
- The 55 C pack is inside its limit on the central estimate and stops after about 50 minutes on the pessimistic one. The ruling's condition for it, "the dummy-pack test shows the head under 50 C", is **not expected to be met in a long cook**: 50 C is passed after 23 to 32 minutes. It is a pack for cooks under half an hour until measurements say otherwise. Decision D-3.
- The review design's balance gave about 51 C at Medium [E-B7]. The new head is smaller, sits 5 mm above a board at 83 C instead of 11 mm above a plate, and its own heat is a little over the ruling's limit; that is the 3 K.

**How sure.** The gas study of the parts (`proto/docs/P1_gas_thermal.md`, a draft when this was written) finds from new simulations that on gas the air round the head heats it three to five times more strongly than the surface coefficients of [E-B7] used above. If the same were true on induction, with the same air temperatures round the head, the pocket would settle at:

| Outside convection | Low | Medium | High |
|---|---|---|---|
| As [E-B7] | 57.7 | 53.9 | 54.3 |
| × 3 | 60.3 | 54.6 | 52.0 |
| × 5 | 61.2 | 54.9 | 51.2 |

Medium moves by under 1 K, because the air round the head is about as warm as the shell; Low is 3 K warmer, which only brings the step-up to Medium forward. The dummy-pack test (6.6) is the check.

**Gas, bench mode** (dummy pack, power through USB-C, Medium, head heat 0.70 W because the charger chip drops 0.35 W more in bench mode). Minutes from 25 C; in brackets the fast set.

| Air round the head | Exhaust (est.) | Pocket at 55 C after | at 60 C after | Pocket would settle at | Hat would settle at |
|---|---|---|---|---|---|
| 80 C | 90 C | 15 min (14) | 20 min (18) | 75 C | 98 C |
| 100 C | 114 C | 10 min (9) | 13 min (11) | 90 C | 120 C |
| 130 C (the studies' medium flame in still air [gas]) | 150 C | 7 min (6) | 9 min (8) | 112 C | 154 C |

In that worst case the fan is stopped by the exhaust rule or the hat sensor within the first minutes (5.11), and the head then heats without the fan's air. **No design of this head runs for long over a gas flame in still air**; the gas test (6.7) measures how far the real kitchen is from the model. The "gas head" gains about 1 minute.

### 5.10 Protections

| Event | What stops it in hardware | What the firmware does |
|---|---|---|
| **Cartridge out, or turned to unlock** | The Hall switch's output rises: the driver's DRVOFF pin switches the power stage off within about 50 ms | Reads the Hall level (ADS1115 no. 2) and the driver's state; stops the fan command; one amber segment; log |
| **Wheel stalled or rubbing** | The driver's lock detection and its current limit; the fuse chip at 0.92 A | Speed feedback under half the command for 2 s: stop, three tries 5 s apart, then a latched fault (red) |
| **Motor lead shorted** (to another lead or to the hat) | The driver's over-current protection switches the bridge off; behind it the fuse chip; behind that the head board's 5 A fuse and the pack's own protection | Reads the fault bits; latched fault; log |
| **Pack connected the wrong way round** | The reverse-polarity transistor in the negative lead stays off: nothing on the board is powered | - (and the guide has the meter check before every first connection) |
| **Pack flat** | The pack's protection board at about 2.5 to 2.8 V; the 3.3 V converter works down to 1.8 V | Speeds stop at 3.10 V, the run-on at 3.00 V; two red blinks; sleeps |
| **USB plugged in while the head is hot** | The charger's own temperature window (RT1) holds charging off above about 47 C; the fan supply is vetoed while USB is in | Cell over 43 C: charger enable off, "waiting to charge"; charging starts by itself below 43 C |
| **USB plugged in while the fan runs** | The USB veto pulls FAN_EN low within microseconds: the fan supply is off | Shows charging |
| **Thermostat open** (hat at 130 C) | The 9 V to the driver is cut; it closes again by itself when the hat has cooled by about 30 to 45 K (UNCONFIRMED, measured in 6.2) | VM reads zero while the fuse chip's output is live: "fire thermostat open", fan command off, red, latched until the button is pressed with the exhaust under 60 C |
| **Head cable unplugged** | The driver's SPEED/WAKE input is pulled low on the fan board and no command can reach it: it does not start (UNCONFIRMED until the chip's set-up is proven on the bench) | No answer on the bus: FAN_EN off within 1 s, which removes the driver's supply; fault "fan board not found" |
| **Drum cable unplugged** | DRVOFF is pulled high: the power stage is off | "No cartridge" |
| **A supply wire out of its terminal** | No supply, no fan | INA219 reads no voltage with FAN_EN on: fault |
| **A probe unplugged or broken** | - | Reading above the range: "probe open". Exhaust or hat sensor open: the fan is not started |
| **Hat too hot** | Thermostat at 130 C | Stop at 115 C on the hat sensor; restart under 90 C |
| **Battery current over 2.0 A** | Fuse chip at 0.92 A on the 9 V side (about 2.6 A at the battery, 3.7 V); 5 A fuse | Holds the current at the pack setting's limit by lowering the speed; logs "limited" |
| **Wheel badly out of balance** | - | Accelerometer above 1.5 g at the rotation frequency for 2 s: stop, fault "balance" (the limit is set after the first runs) |
| **Controller erased, in reset or hung** | FAN_EN pulled low by its resistors; the charger works under its own hardware limits | A watchdog restarts it |

### 5.11 What the firmware must do (P1 firmware 1.0)

It keeps the state machine, the user interface, the thresholds and the logs of firmware 0.4 (`firmware/panhalo_proto/panhalo_proto.ino`, written for another controller and never compiled for a board). Everything that differs is in this table.

| No. | Item | What to do |
|---|---|---|
| 1 | Pins and bus | 5.6. I2C at 100 kHz. SDA and SCL also are strapping pins: never drive them low at start |
| 2 | Motor profile `FAN_W_2004` | At every start write the driver's whole register set from a table in the source and read it back (never rely on its memory). 7 pole pairs. Motor resistance, inductance and back-EMF constant from the driver's own measurement (command `mpet`, run once per motor, stored). Speed command over I2C. Maximum-speed register 8,404 (electrical Hz × 6: 1,400 Hz, 12,000 rpm; the chip's limit is 9,000). PWM 60 kHz (40 to 75 allowed [R3]; the motor has only about 37 µH). Phase current limit 3 A. FG: one pulse per electrical cycle, seven per turn. Start-up profile and retry from R3's table. All values UNCONFIRMED until the bench (6.3). A second table `FAN_W_1804` for the second source |
| 3 | Speeds | Closed loop on the speed feedback. Start values, clean filter, induction: Low 4,295, Medium 5,116, High 6,756 rpm; they are replaced by the measured fan curve (6.4). The loop holds the flow as the filter loads by the rule of firmware 0.4, up to the battery limit |
| 4 | Battery current limit | Battery current = W at 9 V / (0.92 × cell voltage) + 0.03 A. When it reaches the pack setting's limit the speed command is lowered until it holds. While the cell is above 50 C the limit is 1.6 A. The log shows "limited" |
| 5 | Pack setting, command `pack` | `jauch`: Low steps up to Medium at 55 C, stop at 60 C, 2.0 A. `use`: step-up 50 C, stop 55 C, 1.5 A until its data sheet has been read, then 2.0 A. `dummy`: bench mode. Stored; shown at start |
| 6 | Heat rules [brief 10.5, 10.7] | Exhaust 110 C or more for 60 s: go to High, amber. Exhaust 130 C or more, or intake 120 C or more: stop the fan, red, "take the lid off the flame". Hat 115 C or more: stop. Cell at the pack's step-up temperature: Low becomes Medium. Cell at the pack's stop temperature: stop. Every stop is written to the log with all temperatures. Deck sensor 110 C or more: a line in the log (the nylon's continuous limit) |
| 7 | What the hat rule means on gas | With the electronics on the hat the fan stops at about 100 C of exhaust at Medium, before the 130 C rule [brief 10.7]. The log says which rule fired |
| 8 | Log, once a second | Time, state, speed asked, rpm from FG, rpm from the driver, V and A and W at 9 V, cell voltage, battery current (calculated), exhaust, intake, deck, hat, cell, board, spare probe, Hall level, VM, fault bits, shaking at the rotation frequency, "limited", "BENCH". To the flash ring file while cooking; over USB when plugged in |
| 9 | Console commands over USB | `fan rpm N`, `fan off`, `speed low/med/high`, `mpet`, `reg r A`, `reg w A V`, `bal`, `temps`, `i2c scan`, `pack ...`, `bench on/off`, `led test`, `log dump`, `log erase`, `fault clear`, `esc on/off` (a servo pulse on the SPEED wire for the fall-back controller) |
| 10 | Bench mode | For gas tests and bench work: power from USB-C, the dummy pack in the pocket, the JP1 shunt fitted. The fan may run with USB present; charging is held off; the input is 1.29 A at most, so the firmware holds the fan under about 5 W at 9 V; every log line carries "BENCH". The normal build refuses to start the fan with USB present even if JP1 is on |
| 11 | Balancing, command `bal` (R6 section 8) | Four runs at 4,800 rpm (80 turns a second). In each: 4 s of accelerometer samples at 400 a second; the size of the shaking at the rotation frequency is taken (the frequency comes from FG; the driver gives no once-a-turn mark, so the four runs find the angle). Run 0 as built; runs 1 to 3 with a trial weight of about 30 mg at the ticks 0, 120 and 240 degrees. It prints the weight and the tick for the correction, then asks for a check run. Done when the remaining unbalance is under 0.2 g·mm (8 mg at the rib) |
| 12 | Start-up self-test | All six bus addresses answer (the driver once the fan supply is on); every sensor in range; Hall level; thermostat closed; pack voltage and pack setting printed |
| 13 | Host harness | `firmware/host_test` gets stand-ins for the ESP32's timers, flash storage and the bus chips. New scenarios: battery limit, both pack settings, hat stop, thermostat open, drum cable out, bench mode, flash log full, balancing arithmetic (the four-run self-test of `R6_motor_calc.py`: 39.4 mg at 255 degrees). It passes before the first flash |
| 14 | Target | ESP32-C3, Arduino core 3.x with "USB CDC On Boot" on. Timers through LEDC; the filter counter, the fire latch, the pack setting and the motor data in flash storage (NVS) |
| 15 | Light ring | The AW9523B over I2C: three groups (left, front, right) × three colours (white, amber, red), brightness trim per port stored in flash. One, two or three white groups show Low, Medium, High |
| 16 | Charging | The charger's own hardware does the charging. The firmware sets the input limit (0.5 A at start; 1.29 A only when no USB data host has appeared within 2 s), halves the rate above 38 C, holds charging off outside 5 to 43 C ("waiting to charge"), stops at 4.10 V, and keeps an 8 h backstop. "USB present" comes from the charger's PGOOD pin |
| 17 | Flashing and recovery | Over the USB-C socket (built-in USB serial). If a bad program stops the port answering: top ring off, hold BOOT, press and release RESET, release BOOT |
| 18 | Log storage | The fan never runs with USB in (outside bench mode), so cooking logs go to a ring file in flash (about 3 MB, several hours) and are dumped over USB afterwards. A Bluetooth log is optional |
| 19 | Sleep | Light sleep with an 8 s timer to sample the hat and the cell (a hot lid is noticed), wake on the button and on USB; the switched 3.3 V off while asleep |

---
## 6. Assembly order, tools and first power-on

This is the plan the guide job turns into the illustrated guide. Every step names its tool and its check. Order matters: the wheel is balanced before the drum is closed, and no lithium pack is connected before the boards have passed on a bench supply.

### 6.1 Tools and consumables

| Tool | For |
|---|---|
| Hex keys 1.3, 2.0 and 2.5 mm (ball end) | M2; M3 button head; M3 socket cap |
| Calipers 0.01 mm with depth rod; steel rule | Gate G1, checks on arrival |
| Multimeter with continuity beeper (BP-24) | Cables, pack polarity, first power-on |
| Bench power supply with current limit (BP-39) | Boards before any pack; the induction heat test |
| USB-C charger 5 V 3 A and a data cable (BP-25) | Flashing, logs, bench mode |
| Wire stripper 24 to 18 AWG, flush cutters (BP-22) | Motor leads, thermostat leads, supply wires |
| Tweezers, scissors, craft knife, cutting mat | Cables through holes; sheet parts |
| Milligram scale (BP-62) | Balance weights |
| Luggage scale or a 5 kg weight | Pull tests |
| Hot plate or oven with a probe thermometer | Thermostat test |
| A ring 85 to 115 mm inside and 35 mm or more tall (a roll of packing tape, a bowl) | Stand for the drum top upside down |
| Sealant (BP-20), threadlocker (BP-60), thermal paste (BP-61), aluminium foil tape (BP-31), polyimide tape (BP-26), isopropyl alcohol, lint-free wipes | - |
| Safety: lithium charging bag, metal tray, safety glasses (BP-27) | Every step with a pack; every run of the bare wheel |

### 6.2 Checks when parts arrive

| Part | Check | Pass |
|---|---|---|
| Motors (all five) | The sixteen measurements of R6 section 10, written into its table; photographs beside a ruler | Inside the "absorbs" column. **Gate G1: the hat, the hub cup and the boards are released from these numbers** |
| Battery packs | Meter on the plug or wires: which contact is plus; voltage; length, width, thickness; the data sheet's discharge current and temperature limits | Plus where E1-J1 pin 1 or E1-J2 pole 1 expects it (a wrong plug is re-pinned as R7 section 11 shows); 3.6 to 3.9 V as delivered; 10.0 (USE) or 10.5 (Jauch) thick or less. **Gate G2** |
| Thermostats (all nine) | On the hot plate beside the probe thermometer with the meter across the leads: note where each opens and where it closes again. Meter from the case to each lead | The one fitted opens between 125 and 135 C and closes again above 80 C. If the case is joined to a lead, it is fitted with polyimide tape under it |
| Cables | Beep every wire end to end; note whether pin 1 goes to pin 1 | **Gate G4: the boards' socket pin order is set from this** |
| Lower drum, drum top | Calipers: joint faces flat within 0.1; seam gap with the halves screwed together 4.29 ±0.3 measured vertically at four places; neck bore 52.0 ±0.3; skin flat within 0.3. Pull test: hang 45 N from the hooks through a spare ring or the hub; hang 45 N from the collar with the drum top held by its column heads | No crack, no white stress marks |
| Head shell | Pocket 63.0 × 41.5 (the pack or the dummy drops in); post tops 13.9 ±0.3 above the floor's underside (12.4 above its top face) | A part over its height tolerance is not used (3.1) |
| Hat | Flange Ø51.8; seat depth from the flange's underside (the value released at G1) ±0.05; a motor drops into its pocket; four M2 screws start by hand | - |
| Hub cup | Bore: the shaft stub enters without play; flange runs true by eye when spun on a motor | - |
| Wheels | Blades complete; hub ring flat; weigh each | Within 1 g of each other |
| Top ring, button cap | Ring flat; frosted on all faces; cap moves freely in the ring | - |
| Boards | JLC's assembly photos against the placement drawing; meter: no short between any supply net and ground at the test pads | - |

### 6.3 Electronics on the bench, before anything is assembled

| Step | Do | Tool | Check |
|---|---|---|---|
| E1 | Head board alone. Bench supply 3.8 V, limit 0.3 A, on E1-J2 (pole 1 plus) | Supply, meter | Draws under 0.1 A; +3V3 is 3.3 V; the light ring runs its start pattern |
| E2 | Plug in USB (supply off). Flash the firmware. `i2c scan` | Data cable | 0x58 and 0x19 answer; button and accelerometer read |
| E3 | Join the fan board with the head cable and the two supply wires; drum cable to a Hall board on the bench; an M-E04 on J6. Supply 3.8 V, limit 2.5 A, on E1-J2. `fan` supply on | Supply | 9.0 V ±0.2 at the test pad; 0x40, 0x48, 0x49 answer; with a jumper wire across J3's poles 1 and 3 (in place of the thermostat) 0x01 answers too; sensors read room temperature |
| E4 | Interlock: hold a magnet over the Hall chip, then take it away | Spare magnet | The log shows cartridge in and out; DRVOFF follows at its test pad |
| E5 | Thermostat in J3 instead of the jumper; warm it with the hot plate | Hot plate | VM drops to zero at its opening temperature; the log says "fire thermostat open" |
| E6 | A motor on its three leads in J1, lying free on the bench with no wheel. `mpet`, then `fan rpm 2000` up to `fan rpm 12000` | - | It starts every time, runs smoothly, reaches 12,000 rpm at 9.0 V; no-load power under 1.5 W. Seen from its base (the lead end) the bell must turn counter-clockwise, which is counter-clockwise seen from above in the lid; if not, set the driver's direction bit or swap two leads |

If E6 cannot be made to work after the register table has been tried as R6 and R3 give it, the fall-back controller goes on the pads (5.3).

### 6.4 Assembly

**A. Motor group**

| Step | Do | Tool | Check |
|---|---|---|---|
| A1 | Hub cup onto the motor's bell: stub into the bore, 2 × M2 × 3 with threadlocker | 1.3 mm key | Cup seats flat; spins true |
| A2 | Motor leads through the wheel's hub, then the wheel over the motor's base onto the cup's flange and its spigot; 3 × M2 × 4 | 1.3 mm key | Hub ring flat on the flange; zero tick at screw 1 |
| A3 | Thermal paste on the motor's base. Leads through the hat's slot. Motor into the hat: 4 × M2 of the length chosen at G1, with threadlocker | 1.3 mm key | Screws go in by hand to the last turn; the bell turns freely (a screw that is too long locks it: stop) |
| A4 | Thermostat into its seat on the hat's flange with thermal paste, held with a piece of foil tape pressed over it onto the flange; leads toward the 106 degree end. Sealant into the lead slot round the motor's leads | - | Tape flat; leads free |

**B. Drum top group**

| Step | Do | Tool | Check |
|---|---|---|---|
| B1 | Four M3 nuts into the column heads' slots; four into the collar's pockets | - | Snap in; flush |
| B2 | Four sponge pads (3 × 8, cut with the template M-X10) on the pilasters' tops with a dab of sealant | Scissors | - |
| B3 | Drum top upside down on the stand. Exhaust probe (an M-E04) into its rails under the skin, sensor end away from the service channel; plug its cable in; pass the cable's other plug out through the skin hole | Tweezers | Snaps; the probe's neck is clear of the skin |
| B4 | Lower the motor group into the skin's opening, notch on the key, until the flange lies on the four pilasters. Two strips of polyimide tape across flange and skin hold it | - | Flange flush with the skin's underside within 0.3; wheel turns freely |
| B5 | Turn the drum top over onto the guard ring M-X08. From inside the neck run a bead of sealant round the flange's rim. Thermal pad disc on the boss | - | Bead unbroken |
| B6 | Lay the exhaust cable in the groove and pass its plug through the cable hole into the neck. Pass one plug of the drum cable from inside the neck out through the cable hole; leave it lying on the skin | Tweezers | - |
| B7 | Hold the fan board over the neck. Motor leads up through its slot, cut to reach J1 with 25 mm to spare, stripped 8 mm, pushed into J1. Thermostat leads up through notch N1, cut and stripped, into J3 poles 1 and 3. Plug the exhaust cable into J6, the drum cable into J5, the head cable into J4 and the 300 mm probe cable into J7 (the sockets cannot be reached later) | Stripper, cutters | Each wire end pulled gently: it holds. No bare wire outside a terminal |
| B8 | Lower the board onto the posts, cables folded into the space round the boss, head cable and probe cable up through notch N2. 3 × M3 × 6 with washers | 2.0 mm key | Board flat on the posts and springy on the four pads; nothing trapped; the wheel still turns freely |
| B9 | Push the supply wires (110 mm, stripped 8 mm) into J2: red in pole 1, black in pole 3 | - | Pull test by hand |

**C. Head**

| Step | Do | Tool | Check |
|---|---|---|---|
| C1 | Bright foil tape on the underside of the head shell's floor, over the whole bore. Shell onto the collar, supply wires up through the back slot, head cable and probe cable up through the front slot. 4 × M3 × 8 with washers through the steel spacers | 2.5 mm key | Shell does not rock; 12 mm of finger room all round |
| C2 | Aerogel disc into the recess, silicone ring round it, spreader plate on top (tape side up). Close each slot round its wires with a plug of sponge | Scissors | Plate lies flat |
| C3 | Supply wires into E1-J3 (red pole 1); head cable into E1-J5. Pack: **meter first**, then the Jauch pack's wires into E1-J2 (red pole 1) with its foam spacers, or the dummy pack with the bench supply's wires in E1-J2 | Meter | Light ring runs its start pattern |
| C4 | Three pieces of thermal pad on the cell sensor. Board onto the posts, slack folded into the D-spaces. Button cap, top ring, 4 × M3 × 10 | 2.0 mm key | Button clicks; ring flush with the cap; USB plug seats through the notch |

**D. Lower drum group** (it stays off until the wheel is balanced, 6.5)

| Step | Do | Tool | Check |
|---|---|---|---|
| D1 | Lower drum upside down. Guard into the recess. Sealant on the deck land; inlet sleeve onto its three snap hooks. Sponge ring (cut with the template, r 35.6 to 37.2) bonded under the sleeve's foot with sealant | Knife, template M-X10 | Guard held without rattle; ring concentric |
| D2 | Turn it over. Hall board into its pocket, Hall chip toward the middle; sealant round its edge | - | Top face flush with the deck; nothing proud inboard of r 40 |
| D3 | Intake probe (an M-E04) into its rails under the deck, parts toward the deck; its 50 mm cable up through the plug hole into J2 of the Hall board; loop into the hook; sponge plug into the hole | Tweezers | Nothing hangs below the rails |
| D4 | After balancing: bring the halves together, pass the drum cable's plug down through the skin hole, plug it into J1 of the Hall board, lay it in the service channel behind its lips. Close the halves. 4 × M3 × 14 from below | 2.0 mm key | Seam gap even all round (4.3 ±0.3); the wheel turns freely; no cable in the chamber |
| D5 | Pull the cable's slack up through the skin hole and feed it through the cable hole into the neck. Foil tape over the groove and the skin hole | Tweezers | Tape sealed all round |
| D6 | Drum onto the lower lid: hooks down beside the lugs, press down 0.5 mm, turn 30 degrees clockwise. Cartridge in and locked | - | The drum springs up against the lugs; lifting by the head lifts the whole lid; the log shows "cartridge in" |

### 6.5 First power-on and balancing (lower drum off)

The drum top with the head stands upside down in the stand, wheel up, the guard ring M-X08 round the wheel. The Hall board lies on the bench on the drum cable with a spare magnet taped over its chip. Safety glasses. Jauch pack or the bench supply.

| Step | Do | Check |
|---|---|---|
| P1 | Start. `i2c scan`, `temps` | Six addresses; every sensor at room temperature; "cartridge in" |
| P2 | `mpet` with the wheel on, then `fan rpm 2000` | Starts cleanly, counter-clockwise seen from the lid's top (clockwise as you look at the upturned wheel) |
| P3 | `bal`: follow its four runs, sticking the trial weight (a piece of foil tape of about 30 mg, weighed) inside the balance rib at the ticks it names; then the correction it prints; then its check run | Under 0.2 g·mm (8 mg at the rib). Press every weight down hard; they stay on for good |
| P4 | Step up: `fan rpm 5000`, `7000`, `9000`, 30 s each | No rubbing, no growing shake; power close to the no-load figure plus the wheel's windage |
| P5 | Take the magnet off the Hall chip while it runs | The wheel stops within a second; the log says so |

Then steps D4 to D6, and on the counter with no pan: Low, Medium and High for a minute each. The log should show the speeds of 4.2 within the battery limit, the exhaust and intake at room temperature, the hat rising slowly. This first log gives the real fan curve point by point (`fan rpm N` in steps of 500), which replaces the start values in the firmware.

### 6.6 The heat test with the dummy pack, on induction

| Item | How |
|---|---|
| Dummy pack M-X09 | An M-E04 lies in its recess, sensor down in a spot of thermal paste; its 300 mm cable goes down the front slot to E2-J7. The block's top is flush |
| Power | The bench supply at 3.8 V, limit 2.5 A, on E1-J2 through two thin wires that leave by the USB-C notch. **Not through USB**: in bench mode the charger chip drops about 0.35 W more in the head and the pocket reads about 3 K high (57 against 54 C at Medium) |
| Test | A 12 in pan of water at a simmer on induction, the lid on, still air. 60 minutes at Medium; on another day 45 minutes started at Low |
| Read | The log: dummy pack, cell sensor, board, hat, exhaust, intake, deck |
| Compare | 5.9: about 53 C after 60 minutes at Medium (52 to 57 at the end); hat 83 to 88 C |
| Decide | Under 55 C at Medium after an hour: the Jauch pack may be used for cooking tests. Under 50 C: the USE pack too. Between: the USE pack only for cooks under 30 minutes, with `pack use` set |

### 6.7 Gas tests

| Rule | |
|---|---|
| No lithium cell | Dummy pack, power through USB-C from a supply on the counter (bench mode: `pack dummy`, `bench on`, the JP1 shunt fitted) [brief 10.7] |
| Flame | Low first, then medium. **Never a high flame** [brief 10.5] |
| First do the founder's own test | A plain glass lid on the same pan and burner, a probe thermometer 2 to 3 cm above the knob for five minutes [brief 10.5 item 11]. Over about 90 C: expect P1 to stop within minutes |
| What stops the test | The firmware's rules (5.11); the hat at 115 C; the thermostat at 130 C; you, at any smell of hot plastic |
| What to bring back | The log, with the minutes until each rule fired and every temperature at that moment; the spare probe taped in the air under the head's rim on a second run |
| Afterwards | Look at the drum's skin, the seam's lips and the hooks for any change of shape; pull-test the hooks again |

---
## 7. Gates, risks, cost and mass

### 7.1 The order plan and its gates

Nothing is paid for at JLC until the gate in front of it is passed.

| Step | What | Gate that must be passed first |
|---|---|---|
| **Now** | Buy: three Flash 2004 and two Flash 1804 motors; both battery packs; nine thermostats; the ready-made cables; wire, sheets, tapes, screws, the milligram scale. Send the dome enquiry [lid]. Ask the filter makers for samples [R5] | None |
| **G1** | Motors measured: the sixteen items of R6 section 10, all five motors | Sets the hat's seat, hole circle, slot and screw length, the cup's bore and holes |
| **G2** | Packs measured: polarity, voltage, size, data sheet (discharge temperature and current) | Sets the pack setting; confirms the pocket |
| **G3** | Dome quote and sample accepted [lid] | The lower lid's order |
| **G4** | Every board part in JLC's library and in stock on the day, the PicoBlade sockets through parts sourcing; the cables beeped and the socket pin order set | The board order |
| **G5** | Filter media measured [R5] | The cartridge's pack |
| **G6** | The board job's and the CAD job's own checks clean (8.1, 8.2) | Every JLC order |
| **Order A** (after G4, G6) | JLCPCB: M-E01 and M-E02 (five boards each, two assembled), M-E03 and M-E04 (five assembled each) | |
| **Order B** (after G1, G6) | JLCCNC: hat × 2, hub cup × 2, top ring × 2, dummy pack, guard × 2, spreader plate × 2. JLC3DP: lower drum × 2, drum top × 2, inlet sleeve × 2, wheel A × 2, wheel B × 1, head shell × 2, button cap × 2, guard ring, cutting template | |
| **Order C** (after G3, G5) | The lower lid [lid] | |
| **T1** | Boards on the bench (6.3) | Before any pack is connected |
| **T2** | Wheel balanced, first run, fan curve logged (6.5) | Before the drum is closed |
| **T3** | Dummy-pack heat test on induction (6.6) | Before a lithium pack cooks |
| **T4** | Cooking tests on induction with the Jauch pack | Before the USE pack is used |
| **T5** | Gas tests in bench mode (6.7) | No lithium pack over a flame until these are read |

Two of every printed and machined part are ordered because one may be used up in the pull tests or lost to a tolerance; the cost is small against a second order's delay.

### 7.2 Risks

Likelihood / impact: L low, M medium, H high.

| ID | Risk | L / I | What reduces it | Fall-back already in the order |
|---|---|---|---|---|
| R-1 | The printed wheel gives less pressure than the model | M / H | 30 % of speed in hand; the fan curve is measured first (6.5) | Wheel B; a second wheel A |
| R-2 | The MCF8316A cannot be set up for this motor | M / H | Every setting is written from the firmware; `mpet`; R3 and R6 give starting tables | Pads for a model-shop controller (needs six solder joints) |
| R-3 | The motors differ from the listings (height, holes, leads, magnet grade) | M / M | Gate G1 before any made part | The second source takes the same hat and cup |
| R-4 | The battery runs warmer than 54 C at Medium | M / H | Dummy-pack test before any cell cooks; the 60 C pack first; the step-up and stop rules | Both packs; the spare probe |
| R-5 | High is 5 to 20 % short of 6 L/s at 2.0 A | H / M | Stated; decision D-4 | Wheel B (3 % less speed for the same duty) |
| R-6 | Tone from the four column heads 7.6 mm from the wheel's tip | M / M | Unequal column angles; nothing else at that radius but the service channel and the exhaust probe | Wheel B has 13 blades; the heads can be filed slimmer |
| R-7 | The wheel cannot be balanced to 0.2 g·mm, or weights come off | M / M | Rib that the spin presses the weights against; the routine repeats; tape rated 150 C | Three wheels |
| R-8 | Printed parts out of tolerance: seam width, joint faces, head height | M / M | Checks on arrival (6.2); the seam is set by five machined-flat faces of each print | Two sets |
| R-9 | Nylon creeps at the hooks or the skin when hot | L / H | Factor 4.5 or more at 130 C; pull tests at 45 N on arrival and after gas runs; no high flame | The aluminium drum set stays in reserve [brief 10.6] |
| R-10 | PicoBlade sockets or cables cannot be had, or the cable's pin order is not what was assumed | M / M | Gate G4: cables in hand before the boards | JST SH with the lead's waiver |
| R-11 | The two-pole push-in terminal is out of stock (150 seen) | M / M | Check on the day | DORABO type with the lead's waiver |
| R-12 | The controller module's land pattern is wrong, or its antenna is detuned by the socket 2.8 mm away | M / M | Land pattern from Espressif's drawing or JLC's library entry; copper kept clear; Bluetooth is optional in P1 | Five bare boards |
| R-13 | The thermostat's metal case is live and shorts to the hat | L / M | Meter check on arrival; polyimide tape under it | Nine thermostats |
| R-14 | Exhaust leaks into the neck round the hat's flange or through the lead slot | M / M | Sealant bead; the head's floor is closed over the bore | - |
| R-15 | The sponge seal on the hub wears when the drum is turned on and off | M / L | 31 % squeeze; it is cut from sheet in minutes | A sheet |
| R-16 | JLC declines the thin frosted polycarbonate ring | L / L | - | The same model in white SLS nylon |
| R-17 | The intake or exhaust probe reads the board, not the air | M / M | Sensor on a 10 mm neck; compared with a thermocouple in the first runs | Spare probes |
| R-18 | The real gas kitchen is unlike the model (either way) | H / M | The founder's thermometer test first; bench mode; the rules stop the fan | Dummy pack; thermostats at 125 and 135 C |
| R-19 | The lid is 120 g over its mass target | H / L | The lid definition's savings; decision D-13 | - |
| R-20 | With a dome at the top of its tolerance the head top is at the 133.0 limit | L / M | Glass of 3.0 to 3.2 mm; a dome 2 mm too tall is kept as a spare | - |
| R-21 | The hat's sponge pads relax and the hat rattles | L / L | The sealant bead holds it too | - |
| R-22 | The drum moves 0.5 mm when the head is pressed hard | M / L | It rides on the seal's 9 N; a normal button press is 1.6 N | A thicker seal ring |
| R-23 | The outside of the head exchanges more heat than the model assumes (the gas study's finding) | M / M | Sensitivity in 5.9: under 1 K at Medium on induction; the dummy-pack test | - |

### 7.3 Cost of the upper lid (estimates, before shipping and duty)

| Item | Estimate |
|---|---|
| JLC3DP, MJF nylon: fifteen parts and two tools (Order B) | $90 to 220 |
| JLCCNC: hats, hub cups, top rings, dummy pack (machined); guards, spreader plates (sheet) | $200 to 480 |
| JLCPCB: four designs; two-sided Standard assembly of the head board and the fan board, two of each; parts sourcing for the sockets | $220 to 450 |
| Motors (5) | $100 to 115 |
| Battery packs (2) | about $45 |
| Thermostats, cables, wire, sheets (aerogel, silicone, sponge, thermal pad), tapes, screws, nuts, spacers, shims, threadlocker, paste, milligram scale | $180 to 290 |
| **Upper lid** | **about $840 to 1,600** |

The lower lid's cost is in its own definition. The meter, the bench supply, the charger and the safety kit are in the first bought-parts list (R2).

### 7.4 Mass

| Part | g |
|---|---|
| Lower drum M-FW01 | 27.3 |
| Inlet guard M-F01 | 7.7 |
| Inlet sleeve M-F02 with its sponge ring | 1.6 |
| Drum top with neck and collar M-T01 | 27.8 |
| Hat M-T02 | 11.1 |
| Motor with leads | 16.6 |
| Hub cup M-FW03 | 5.0 |
| Wheel M-FW02 | 9.6 |
| Fan board with parts, thermal pad, thermostat | 11.1 |
| Hall board, two probe boards, three cables, two supply wires | 6.6 |
| Head shell M-G01 | 15.2 |
| Top ring M-G02 | 5.2 |
| Button cap M-G03 | 3.0 |
| Spreader plate, aerogel disc, silicone ring | 7.6 |
| Head board with parts | 14.0 |
| Pack, USE-104060 (the Jauch pack: 35) | 55.0 |
| Screws, nuts, spacers, washers | 16.0 |
| Tapes, sealant | 2.0 |
| **Upper lid** | **242** (CAD V4's drum and head: 210) |
| Lower lid with 3.0 mm glass [lid] | 1,181 |
| **Whole lid, 3.0 mm glass** | **about 1,420** (target 1,300: 120 over) |
| Whole lid, 4.0 mm glass | about 1,595 |

The 1,300 g target is not met with any glass. The upper lid is 32 g over CAD V4's because of the aluminium hat and cup, the second board and the screws; the rest is the lower lid's glass, machined rim and aluminium cartridge [lid section 9 and its decision 1]. Each millimetre of glass is about 172 g.

### 7.5 Counts

| What | Number |
|---|---|
| Made part designs for the upper lid | 16 (15 fitted; wheel B is a spare design), and 3 tools |
| Made pieces fitted | 16 |
| M3 screws / captive M3 nuts | 15 / 12 |
| M2 screws | 9 |
| Plugs to push in | 9 (a test probe adds 2) |
| Wire ends into push-in terminals | 9 |
| Solder joints, crimps, heat-set inserts | 0 |
| Screw sizes | M3 × 6, × 8, × 10, × 14; M2 × 3, × 4 and the motor's length |

---
## 8. The work plan that follows

Four jobs. Each reads only this document, the brief, the research reports and the lower-lid definition; each writes under `proto/` and keeps a status file current (this machine restarts without warning). The CAD job and the board job run side by side and exchange outlines; the firmware job starts when the board job's net lists exist; the guide job starts when the CAD job has pictures.

### 8.1 Board job (`proto/pcb/`)

| | |
|---|---|
| **Inputs** | Section 5 (boards, positions, zones, parts, pin-outs, protections); 3.5 and 3.6 (the spaces); `fig/arch_boards.svg`; the tool chain `proto/pcb/TOOLING.md`; the earlier projects and design notes in `proto/pcb/` (head board, power board, Hall board); R3, R6, R7 and R8 for the parts |
| **Outputs** | Four KiCad projects: M-E01 (revised head board), M-E02 (new fan board; the power board's step-up, fuse chip, monitor and driver circuits carry over), M-E03 (revised Hall board), M-E04 (new probe board). For each: schematic, layout, ERC and DRC reports, Gerbers, drill files, BOM and placement files in JLCPCB's format, a STEP model with every part at its height, a one-page design note with its calculations |
| **Also** | A table of every net on every connector pin for the firmware job; the board outlines and the connector positions as DXF or STEP for the CAD job; the list of parts that need JLC's parts sourcing |

| Acceptance check | Pass |
|---|---|
| Outlines, holes, notches, slot and fixed positions | As 5.2, 5.3 and 5.4, within 0.05 |
| Heights | Head board: nothing over 1.5 on top (1.0 outside the switches and LEDs; 0.9 under the cap outside its pockets); nothing under the board within \|y\| 21.9 but RT2; D-zone parts 9 or less. Fan board: top 4.5, underside 3.5 and only outside r 15.5; every zone's own limit. Hall board: nothing over 0.5 inboard of x 9.5 |
| Zones and keep-outs | The job repeats the check script's layout tests (`sec_fan_board_zones`, `sec_head_board` in `P1_r2_checks.py`) with its real part positions, and they pass |
| Ratings | Fan board: every part 105 C or more, capacitors X7R or better. Head board: 105 C wherever the part exists in that grade, none under 85 C [brief 10.5] |
| Protections | Each row of 5.10 traced on the schematic and written into the design note with its part references |
| Interlock | DRVOFF follows the Hall switch with no programmable part between them |
| Bus | 100 kHz rise times calculated with the real capacitance; both isolators shown to release the bus with their side unpowered |
| Power | Step-up at 9.0 V ±2 % from 3.0 to 4.4 V in, at 0.7 A out; path resistance on the head board 34 mΩ or less; heat per board within 10 % of 5.7 or explained |
| Antenna | No copper on any layer from x -11 to -0.5 below y -21.9; the land pattern's source named |
| Library and stock | Every part has an LCSC number, basic or extended, with the stock seen on the day; the sockets confirmed through parts sourcing; second choices named |
| JLC's rules | Their design-rule file passes; the placement preview checked for rotation and polarity of every polarised part |
| Test pads | All of 5.2 and 5.3 present and labelled in the silkscreen |

### 8.2 CAD job (`proto/cad/`)

| | |
|---|---|
| **Inputs** | Sections 2 and 3; `fig/arch_*.svg`; `cad/panhalo_v4.py` and `cad/PARAMS_v4.md` (the drum's outside and air path are taken from them); the lower-lid definition (interface, its section 10); R1 section 6 (rules by process); the board job's outlines and STEP models; the motors' measurements (gate G1) |
| **Outputs** | A CadQuery source with a parameter table in the V4 style, every value of section 3 a named parameter; one STEP file per made part; the assembly with every bought part at its measured or data-sheet size and all four boards; PDF drawings for the machined parts (hat, hub cup, top ring, dummy pack) with their class C and L sizes, and for the sheet parts; DXF for the laser-cut parts and the cutting template; a check report; order sheets per JLC site; pictures for the guide (one per step of 6.4) |

| Acceptance check | Pass |
|---|---|
| Drum outside and air path | Every row of the first table of 3.2 within 0.05 of CAD V4; flow areas of 3.2 within 1 %; seam at 30 degrees, 3.715 wide, entry 13.0 cm² or more, nothing in it |
| Height | Head top 127.6 above the seat plane with the lid's nominal stack; each layer of 3.1 |
| Interference | No two parts share volume (0.02 mm³ or less), with the wheel swept through a turn, the drum swept through its 30 degree bayonet turn and its 0.5 mm press, and the button through its travel |
| Clearances | The table of 3.4 and the script's tables for the sensors and harness, reproduced from the model |
| Assembly | Every part moves in along its direction in the order of 6.4 without collision; every screw has a straight path for its key; every nut has its slot or pocket and can be put in |
| Cables | Every plug passes its hole or slot (5-circuit plug 8.75 × 3.6 through 9.6 × 4.3; 6-circuit through the kidney slot); every cable's path length within its bought length less 20 mm |
| Process rules | R1 section 6 per part: walls 1.0 or more in MJF, static gaps 0.3, moving gaps 0.6, holes, escape of powder (the service channel, the nut slots, the hat's pocket are open) |
| Fit classes | 2.2 applied and listed per mating pair |
| Strength | The hooks, the skin and the collar as 3.7; any change of section recomputed |
| Hat and hub cup | Released only with the G1 numbers filled in; the drawing carries the seat depth and the hole patterns as measured |
| Mass | Each made part within 15 % of 7.4, or explained |
| Lower lid | The hub top, lugs, well rim, chimney and magnets of the lid definition's section 10 present in the assembly; nothing of the drum touches the nut or the glass |

### 8.3 Firmware job (`proto/firmware/`)

| | |
|---|---|
| **Inputs** | 5.5, 5.6, 5.10, 5.11; the board job's net table; firmware 0.4 and its host harness; R6 sections 7 and 8 and `R6_motor_calc.py`; R3 for the driver's registers |
| **Outputs** | P1 firmware 1.0 for the ESP32-C3 (Arduino core); the register tables for both motors; the host harness with the new scenarios; a bench manual of the console commands; a flashing and recovery page for the guide |

| Acceptance check | Pass |
|---|---|
| Builds | Compiles for the ESP32-C3 with no warnings in its own files; the host harness passes |
| Rules | Each row of 5.10 and each rule of 5.11 has a harness scenario that fires it and checks the action and the log line |
| Battery limit | In the harness the battery current never exceeds the pack setting's limit by more than 5 % for more than 1 s at any cell voltage from 3.0 to 4.2 V |
| Pack settings | The three settings change the limits as 5.11 item 5; the setting survives a restart and is printed at start |
| Bench mode | The fan starts with USB present only in bench mode; the normal build refuses |
| Balancing | The routine reproduces `R6_motor_calc.py`'s self-test: 39.4 mg at 255 degrees |
| Log | Every field of 5.11 item 8 once a second; a stop writes all temperatures; the flash log survives a power cut |
| Start-up | The self-test of item 12 names a missing chip or an open probe in plain words |
| Safety | The fan cannot be commanded with the Hall level high, the thermostat open, a hat or exhaust probe open, or the cell over its stop temperature; a watchdog test restarts a hung loop with the fan off |

### 8.4 Guide job (`proto/docs/`)

| | |
|---|---|
| **Inputs** | Section 6; 2.4 and 2.5; the CAD job's pictures; the firmware job's bench manual; the lower-lid definition's assembly section |
| **Outputs** | The founder's illustrated guide for the whole lid: shopping list with links, checks on arrival with tables to fill in (R6 section 10 for the motors), bench steps, assembly steps, first power-on, balancing, heat test, gas test rules, fault finding |

| Acceptance check | Pass |
|---|---|
| Completeness | Every step of 6.2 to 6.7 present, each with its tool, a picture and its check; every screw of 2.5 used exactly once; every bought part of 2.4 used or named as a spare |
| Safety first | The first page says: no high gas flame; no lithium pack over a flame; the meter check before every first pack connection; safety glasses for every run of the bare wheel |
| Plain words | Written for a mechanical-engineering student; every electronic term explained where it first appears |
| No soldering | No step asks for a soldering iron or a crimp tool; the fall-back controller's page says clearly that it needs six solder joints and who can make them |
| Dry run | A second reader follows the guide against the CAD assembly and reports every step that cannot be done as written |

---
## 9. Decisions for the lead, and what is not confirmed

### 9.1 Decisions for the lead

Where a ruling of the brief could not be met, or this document chose between options the brief left open. Each has the numbers and a recommendation; the document is written as if the recommendation is accepted.

| No. | Matter | The ruling, or the default | What this document does, and why | Recommendation |
|---|---|---|---|---|
| D-1 | Neck diameter | 50, or 56 if the fan board needs it | **56.** A Ø44 board cannot take the three terminals (corner radius 24.3 against 21.5), the power stage (560 of 700 mm²) or the sockets; the wire slot beside the pack would be 1.25 wide | Accept |
| D-2 | Head height and floor | Target 18.0: floor 1.5, pad 0.5, pack 10.0, swell 1.5, board 1.0, parts 1.5, gap 0.5, cap 1.5 | **17.6:** the lid's tolerance is 4.1, so the cap rests on the switch (no gap layer), the cap is 1.2 and the swell room 1.4. The floor is recessed for a 1.0 aerogel disc over the neck, with a 0.5 silicone ring and a 0.5 aluminium plate. With the brief's single 0.5 pad the pocket would be 8 K warmer (62 C) | Accept |
| D-3 | Which pack cooks | USE pack "once the dummy-pack test shows the head under 50 C" | Expected: 54 C at Medium (52 to 57), 50 C passed after 23 to 32 minutes | First cooking tests on the Jauch pack only. The USE pack for cooks under 30 minutes with its own setting, until measurements allow more |
| D-4 | Head heat and the battery current limit | Head 0.3 W at Medium, 0.6 W at High; current 2.0 A | At 2.0 A the head makes 0.32 W at Medium and 0.89 W at High (the pack's resistance and leads). 0.6 W needs 1.58 A, which makes High 5.1 L/s instead of 5.6 | Keep 2.0 A; the firmware lowers the limit to 1.6 A while the cell is above 50 C. High is then used for minutes, as intended |
| D-5 | High | "May fall a few per cent on a low battery" | It falls 5 to 12 % with a clean filter and 13 to 20 % with a loaded one, at every cell voltage (4.3) | Accept for P1 and record it for the product: a pack with thicker leads and a 3 A plug removes most of it |
| D-6 | Signal cable | Four wires | **Six:** a speed signal and the speed feedback as well, so that the firmware can cross-check the speed without the bus and the model-shop controller remains possible | Accept |
| D-7 | Sensor wires across the seam | One widened service strut in the seam | **No strut in the seam:** one that passes a plug takes the entry area to 12.61 cm² (limit 13.0). The cable goes up a service channel inboard of the seam and across the drum's top in a taped groove | Accept; the groove is visible on the cook's side of a function prototype |
| D-8 | Intake sensor | A bead on the Hall board standing in the fresh air | **A probe board under the deck, plugged into the Hall board.** A bead that JLC can place stands too close to a board that the exhaust heats. The Hall board also gets a deck sensor | Accept |
| D-9 | Spare probe sockets | Two | **One** (E2-J7). The sectors under the fan board have no room for another socket; the head board's D-zones are full | Accept; a second spare would need the neck over 56 |
| D-10 | Hall switch position | As the earlier Hall board | r 32.75, element at z 11.7, as the lid definition asked (its decision 7) | Accept |
| D-11 | Exhaust sensor position | At the seam roof | Under the top skin 5 mm inboard of the seam's entry, in the air about to enter the seam, upstream of the service channel | Accept |
| D-12 | Motor seat | Ceiling underside at z 29.0, shims of 0 to 1.0 | **Seat machined to the measured motor height** (z 15.2 + H), so that the motor's base lies with its whole face on the hat: one thermal joint instead of two and no shim rings to make. Shim washers are bought for trimming only | Accept |
| D-13 | Mass | 1,300 g | 1,420 g with 3.0 mm glass, 1,595 g with 4.0 mm. The upper lid is 242 g | Re-base the target with the lid definition's decision 1 |
| D-14 | Wheel B | "One with more pressure" | 13 blades, exit angle 60 degrees, same envelope: about 5 to 8 % more pressure (est.) | Accept; the CAD job may adjust the blade count for printability |
| D-15 | Height margin | Limit 133.0 | Nominal 127.6. The worst case is **exactly 133.0**, reached only with a dome at +2.0 mm and 4.2 mm thick and every print at its limit. With 3.0 to 3.2 mm glass 132.4. The taller "gas head" of the brief's reserve (10.6) would pass the limit in the worst case | Order 3.0 or 3.2 mm glass; keep a dome that is over +1.5 mm as a spare; no taller head without a new height ruling |
| D-16 | How the hat is held | Not ruled | By four nylon pilasters, sponge pads under the fan board and a sealant bead; the fan board is screwed to the hat. No screw joins the hat to the head (27 mW/K avoided) | Accept |
| D-17 | Fresh-air seal and how the drum sits | CAD V4's moulded seal lip | A printed inlet sleeve with a ring of silicone sponge inside the same envelope; the drum rides on its 9 N against the hub's lugs and is pressed 0.5 mm to fit. The hook feet are 0.2 higher than CAD V4's for this | Accept |
| D-18 | Drum foot | The lid definition asks: z 0.14 or 0.30 | **0.30** (CAD V4's drum unchanged; the fresh-air gap is 3 % larger on a glass without the printed band) | Accept |
| D-19 | Columns near the wheel | CAD V4 kept 12 mm to its struts | 7.6 mm to the column heads, because the captive nuts need 7.8 mm of nylon and the seam's entry must stay clear | Accept the noise risk for P1; listen in the first run |
| D-20 | Top of the head | Nylon or machined, the architect chooses; light ring not acrylic | **One frosted polycarbonate ring** that is top ring and light ring; a nylon button cap; no metal (no thermal use now; hot to the touch on gas; shields the radio) | Accept |
| D-21 | Both-side assembly | Not ruled | The head board and the fan board need parts on both faces (JLC's Standard assembly; about $60 to $120 more than one-sided) | Accept |
| D-22 | The fall-back speed controller | Pads on the fan board | The pads are there. Using them needs six solder joints, which the founder does not make | Accept as a fall-back that someone with an iron carries out |
| D-23 | Heat test with the dummy pack | Bench mode through USB-C | Gas tests: as ruled. **Induction heat test: fed at the pack terminal from the bench supply**, because through USB the charger chip adds 0.35 W in the head and the pocket reads 3 K high | Accept |
| D-24 | Heat rules in the firmware | Brief 10.5 item 8 and 10.7 | As ruled, plus two pack settings and a log line for the deck. **The gas study of the parts** (`P1_gas_thermal.md`, a draft) proposes lower values (hat 105 C, exhaust 125 C at once, gas mode from an intake of 55 C, cell warnings at 45 and 50 C, head board 85 C, no automatic restart), a buzzer on the head board, paraffin and foil in the head, and names the USE pack induction-only | The lead rules on that study. The head board has a free driver port (P1_4) and room in a D-zone for a buzzer if it is wanted; nothing else here would change |

### 9.2 Not confirmed

Nothing in this document has been built or measured. Beyond that general statement, these specific facts are unchecked and each has an owner:

| No. | Fact | Who checks, and when |
|---|---|---|
| U-1 | The motors: every dimension of R6 section 10, the hole patterns, the lead exit, the magnet grade (N52SH is the maker's statement), resistance and no-load current | Founder, gate G1 |
| U-2 | The packs: plug polarity, thickness, discharge current and temperature limits from their data sheets, protection trip values | Founder, gate G2 |
| U-3 | MCF8316A: register set for a 7 pole-pair motor at up to 1,400 Hz, I2C address 0x01, the behaviour of SPEED/WAKE in I2C mode, DRVOFF polarity, FG pulses per turn, the size of its package | Board job (data sheet), then the bench (6.3) |
| U-4 | TPS61088 current-limit resistor; TPS259621 limit resistor, clamp and retry variant | Board job |
| U-5 | PicoBlade: header and plug sizes (8.75 × 3.6 × 7.6 for five circuits is an estimate from the pitch), 105 C rating, the cable assemblies' part numbers, lengths (50 mm) and wire rating, the pin order of a bought cable, availability through JLC | Board job; founder at gate G4 |
| U-6 | WAGO 2060: stock of the two-pole type, body sizes | Board job, on the day |
| U-7 | Every LCSC number and stock figure | Board job, gate G4 |
| U-8 | ESP32-C3-MINI-1-H4X land pattern; the antenna's range with a socket 2.8 mm from its end | Board job; first power-on |
| U-9 | TMAG5231: depth of its sensing element, release point | Board job |
| U-10 | A 150 C thermistor in 0402 in JLC's library | Board job |
| U-11 | KSD9700 at 130 C in a metal case 20 × 7.4 × 3.6 with 150 mm leads: size, reset temperature, whether the case is live | Founder, 6.2 |
| U-12 | JLC: MJF tolerances on these parts, a 1.2 mm bead-blasted polycarbonate ring, two-sided assembly on a 1.0 mm four-layer board, anodising of the hat and cup | CAD job and board job in their quotes |
| U-13 | Nylon's strength at 130 C (10 MPa taken) | Pull tests, 6.2 |
| U-14 | Silicone sponge forces (9 N at the seal, 3 N at the pads), aerogel sheet conductivity (0.021 W/mK taken) and dusting, thermal pad conductivity, foil tape's adhesive rating | Founder on arrival; the heat test |
| U-15 | Every pressure, speed, power and temperature of sections 4 and 5 | The first run (6.5), the heat test (6.6) |
| U-16 | The fan's direction and the blade geometry are CAD V4's; wheel B has never been modelled | CAD job; the first run |
| U-17 | Gas: the air round the head (130 C), the intake (131 C) and the exhaust (150 C) on a medium flame are models of still air [gas; `gas_interior.md`, which arrived as this was finished and was used only for those three numbers]; the gas study of the parts was a draft with its own open numbers | The lead; the gas test (6.7) |
| U-18 | The lower-lid definition was under an independent check when this was written. This document depends on its hub top (z 3.7), lugs, well rim (r 35.45 to 36.6), chimney (r 35.25), magnets (r 32.75, z 8.15), hub flange outboard of r 48 (taken as z 2.2 or lower), tolerance of 4.1 mm and masses | If any of these change, `P1_r2_checks.py` is re-run with the new values (they are in its table `P`) |
| U-19 | The paths of the cables (to 5 mm) and the slack they leave | CAD job |

### 9.3 Files

| File | What |
|---|---|
| `proto/docs/P1_architecture_r2.md` | This document |
| `proto/docs/P1_r2_checks.py` | Every computable number, asserted; prints the tables. `python3 proto/docs/P1_r2_checks.py` (add `--quiet` for the count only) |
| `proto/docs/P1_r2_figs.py` | Draws the sketches from the same table of dimensions |
| `proto/docs/fig/arch_stack.svg`, `arch_drum.svg`, `arch_neck.svg`, `arch_head_x.svg`, `arch_head_y.svg`, `arch_boards.svg`, `arch_harness.svg` | The sketches |
| `proto/docs/P1_r2_lid_group.md`, `P1_r2_lid_numbers.json` | The lower lid (not this document's) |
| `proto/docs/P1_airpath_check.py`, `proto/research/R3_motor_sizing.py`, `proto/research/R6_motor_calc.py`, `firmware/host_test/e1_rev3_calcs.py` | Models that the check script imports |
