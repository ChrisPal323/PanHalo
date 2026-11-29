# PanHalo prototype P1: architecture, revision 2 (the low head, the flat motor, gas)

Date: 28 November 2026. **Revision 2.1 (closed): corrected after the two independent checks** (`docs/review/P1_r2_check_fit.md`, `P1_r2_check_power.md`) and to the lead's rulings in `PROTO_BRIEF.md` 10.8 and 10.9. The revision record is section 10; the reply to the checkers, one row per finding, is `docs/review/P1_r2_reply.md`.

Status: complete design definition for everything **above the lower lid** (fan drum, motor and wheel, neck, grip head, the four circuit boards, firmware plan, assembly order, gates). It replaces `proto/docs/P1_architecture.md` for these parts. The lower lid (glass dome, rim, hub, cartridge, basket) is defined in `proto/docs/P1_r2_lid_group.md` (revision 3); the joint between the two follows brief 10.8 item 2 number for number (section 3.9). Nothing here has been built, bought or measured.

- **One source for every number:** `python3 proto/docs/P1_r2_checks.py` recomputes and asserts the numbers of this document (it ends with the count of checks; all pass) and prints its tables. If the script and the text differ, the script is right.
- **Sketches, to scale:** `python3 proto/docs/P1_r2_figs.py` writes `fig/arch_stack.svg` (the whole stack), `fig/arch_drum.svg` (drum, motor, hat, hub cup, wheel), `fig/arch_neck.svg` (the neck), `fig/arch_head_x.svg` and `fig/arch_head_y.svg` (the head in two sections at right angles), `fig/arch_boards.svg` (each board's faces and zones), `fig/arch_harness.svg` (the sensor boards and the cable route in the drum, seen from above).
- **Frame:** r from the lid's axis, z up, mm. **z = 0 is the dome's top surface at the hole edge (r 46).** The pans sit on the seat plane, z -73.0. Angles are counter-clockwise from +x seen from above; **+y is the back of the lid (USB-C), -y faces the cook.**
- **Rulings followed:** `proto/PROTO_BRIEF.md` section 10; inside it 10.8 and 10.9 win over 10.2 to 10.7. Decisions D-1 to D-24 (section 9.1) are accepted by the lead (brief 10.8 item 1) with the additions written into them.

**How facts are tagged**

| Tag | Meaning |
|---|---|
| [brief] | `proto/PROTO_BRIEF.md` |
| [V4] | CAD V4 as built (`cad/PARAMS_v4.md`, `cad/out_v4/checks.txt`, `cad/panhalo_v4.py`) |
| [lid] | `proto/docs/P1_r2_lid_group.md` (revision 3) and its numbers file `P1_r2_lid_numbers.json` |
| [R1] to [R10] | the research reports in `proto/research/`; their own source tags apply. R10 is the motor-driver report (`R10_mcf8316a_open_designs.md`) |
| [E-B6], [E-B7] | `docs/electronics.md` sections B6 and B7 and their script `firmware/host_test/e1_rev3_calcs.py` |
| [gas] | `analysis/cfd/gas/gas_exterior.md`, `gas_interior.md` and the heat study `proto/docs/P1_gas_thermal.md` (models of still air; not measured) |
| [FIT-nn], [PWR-nn] | a finding of the fit check or of the power check (section 10) |
| (est.) | an estimate or a calculation made here (the script shows the method) |
| UNCONFIRMED | a fact nobody has checked: it is on the list in section 9.2 |

Every pressure, flow, speed, temperature, power, mass and price below is an estimate.

---

## In plain words

1. **P1 is lower than the review design.** The top of the grip head (the light ring) is **127.6 mm** above the pan rim (review page 133.0; target 128; limit 133.0). With the tallest and thickest glass dome the lid ruling allows and every part at its worst it reaches **132.98 mm**; the button cap stays at 132.88 mm, provided its centre pad is checked on arrival (6.2). With the 3.0 or 3.2 mm glass that is planned: 132.25 mm at worst.
2. **The fan is the review design's wheel on a small drone motor.** The motor (FlyFishRC Flash 2004) hangs upside down from a machined aluminium "hat" in the middle of the drum's top and sits wholly inside the wheel's hub. The drum's outside and its air path are those of the review design: 123 mm across, 27 mm tall, the same fresh-air gap, the seam aimed 30 degrees up (made 5 % wider inside the review design's opening, so that a slightly small print still passes the 13.0 cm2 rule).
3. **There are two main boards and two kinds of small sensor board.** The head board (battery, charging, controller, lights, buzzer, button) is in the grip head. The fan board (the 9.0 V supply and the motor driver) sits on the motor's hat inside the neck, so its heat goes down into the fan's air and not up into the battery. Everything plugs or pushes in. You solder nothing.
4. **The neck is 56 mm across, not 50** (decision D-1, accepted). The finger room under the head is 5 mm deep at full height (r 35 to 40) and runs in to the neck under the collar.
5. **The head is 80 mm across and 17.6 mm tall.** From the bottom: nylon floor with bright foil under it, a 1 mm aerogel disc over the neck, a thin aluminium plate, the flat battery pack, the board, and on top a 1.5 mm frosted light ring with the button cap set 0.2 mm into it.
6. **The battery runs warm, as before.** With the newer outside heat-transfer values of the gas study (brief 10.8), the pack settles at about **53 C at Medium** in a long cook in still air on induction (52 to 55 C), 56 C at Low before the firmware steps Low up to Medium.
   - The 60 C pack (Jauch) keeps 5 to 7 K in hand. It is the pack for the first tests, if its measured thickness is 10.34 mm or less (gate G2).
   - The 55 C pack (the 3,000 mAh one) is for induction only and for short cooks until the dummy-pack test says otherwise.
7. **High is held back by the battery plug.** The plug is rated 2 A. At 2 A the fan gives about 5.6 L/s at High instead of 6.0 (5.3 on a low battery, about 5.0 with a loaded filter). Low and Medium are met in full.
8. **On a gas flame P1 protects itself within minutes.** In the gas study's worst case the air the lid breathes is 130 C at a medium flame. The hat rule stops the fan after a few minutes; a dummy pack in the head would reach 60 C after about **4.5 minutes** with the fan running and about 8 minutes with it stopped. Gas tests are run with a dummy pack and the bench supply on the pack terminal, never with a lithium cell; when the ring turns red, the cook lifts the lid off.
9. **The lid is over its mass target, as accepted (D-13).** Drum, neck and head weigh about 245 g. With the lower lid's 1,202 g (3.0 mm glass) the lid is about **1,450 g**; about 1,620 g with 4.0 mm glass.
10. **Three things are not proven, and each has a fall-back already in the order:** the printed wheel has never run (two wheel designs and a spare; 30 % speed in hand); the motor driver's set-up (pads for a bought hobby speed controller); the gas case is a model (the gas tests measure it).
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
| Top of the head above the pan rim | **127.6 mm**; worst case **132.98** (limit 133.0); 132.25 at worst with 3.0 to 3.2 mm glass | 3.1 |
| Drum | Ø123, z 0.3 to 27.0; outside and air path as CAD V4 (seam 3.92 wide, 13.77 cm2); two printed parts joined by 4 screw columns with steel sleeves | 3.2 |
| Neck | Ø56 × 10, wall 2.0, one part with the drum top | 3.5 |
| Head | Ø80 × 17.6 | 3.6 |
| Motor | FlyFishRC Flash 2004 1800KV inside the wheel's hub cup; second source Flash 1804 2450KV | 3.4 |
| Wheel | CAD V4 blades: Ø80, 11 blades, exit width 8.5; a second design with 13 blades in the same order | 3.4 |
| Fan speed, clean filter, induction | Low 4,295, Medium 5,116, High 6,756 rpm for 3, 4 and 6 L/s of room air | 4.2 |
| Fan supply | 9.0 V from a step-up converter on the fan board; MCF8316A driver, speed by a pulse signal; battery current held at 2.0 A | 4.3, 5.3 |
| High with the 2.0 A limit | 5.6 L/s at 3.7 V (5.7 full, 5.3 nearly empty); 5.0 with a loaded filter | 4.3 |
| Heat released in the head | 0.17 W at Low, 0.32 W at Medium, 0.89 W at High | 5.7 |
| Fan board and hat on induction | 89 to 93 C (pessimistic 94 to 97 C); fan stops at 105 C (D-24) | 5.8 |
| Battery pocket, long cook on induction, still air | Low 56 C (then the firmware steps up), Medium 53 C (52 to 55), High 53 C | 5.9 |
| Gas, 130 C intake, dummy pack | 60 C after about 4.5 min with the fan running, about 8 min with it stopped | 5.9 |
| Mass of drum, neck and head | 245 g; whole lid about 1,450 g with 3.0 mm glass (D-13: about 1.42 kg accepted) | 7.4 |
| Screws, plugs, wire ends | 11 M3, 13 M2; 9 plugs; 9 wire ends; no solder joints | 2.5 |

**What is in the upper lid** (section 2 has every part):

| Group | Made by JLC | Bought |
|---|---|---|
| Drum | Lower drum and drum top with the neck (printed nylon, MJF PA12), inlet sleeve (printed), inlet guard (laser-cut stainless) | 4 screws with nuts and steel sleeves, silicone sponge sheets |
| Fan | Hat, hub cup and wheel clamp ring (machined aluminium), wheel (printed nylon; two designs) | Motor, fire thermostat, thermal pad |
| Head | Shell and button cap (printed nylon), top ring that is also the light ring (machined frosted polycarbonate), spreader plate (laser-cut aluminium) | Battery pack, aerogel sheet, silicone sheet, foil tape |
| Electronics | Head board M-E01, fan board M-E02, Hall board M-E03, probe board M-E04 (JLCPCB, assembled) | Three ready-made cables (a fourth for tests), two wires |

**What you do with your hands:** push three motor wires, two thermostat wires and four supply-wire ends into terminals; push in nine plugs; drive 11 M3 screws and 13 M2 screws; stick foil tape; pick the sponge sheet and the shims for two joints after measuring them; balance the wheel with small pieces of foil tape while the firmware tells you where. No soldering, no crimping.

**What P1 does not try to show:** the production silicone rim, dishwasher life, food safety (food cooked under P1 is not eaten), a whole cook on gas (P1 works on induction and electric hobs and survives and measures on gas; it is never used on a high flame [brief 10.8 item 3]).

**The gates before you pay JLC** (section 7.1): G1 motors measured; G2 battery packs measured; G3 dome section confirmed in writing by the factory [brief 10.9]; G4 board parts in stock on the day, cables beeped; G5 filter media measured [R5]; G6 the board job's and CAD job's own checks clean, including the pad-by-pad footprint table [brief 10.8 item 4].

---

## 2. The part list (upper lid)

### 2.1 Names and numbers

Made parts `M-<group><nn>`, bought parts `BP-nn`, files `P1_<number>_<short-name>_r<rev>`, board designators with the board number (`E2-U1` is U1 on the fan board). Groups used here: **F** fan parts (FW: the wheel module), **T** top assembly, **G** grip head, **E** boards, **X** tools. Numbers that exist in earlier files and are not used again: M-FB01 to M-FB03, M-T03 to M-T05, M-FW04, M-G04, BP-01 to BP-03, BP-15, BP-35 to BP-38. The lower lid owns M-D, M-H, M-C, M-K, M-X03, M-X06, M-X07 and BP-43 to BP-49 [lid]. New bought parts here start at BP-50; **the lower lid also lists a "BP-50" (its dog-point set screw) and "BP-51" (its grease)**: in this document BP-50 and BP-51 are the motors, and the purchase list must renumber one of the two sets (9.2 U-20).

### 2.2 Fit classes

| Class | Meaning | Value |
|---|---|---|
| **S** | Static fit between printed parts, or printed to bought | 0.3 mm per side |
| **M** | Moving fit in printed nylon (bayonet, button cap) | 0.6 mm per side |
| **L** | Located fit between two machined parts | 0.1 to 0.2 mm per side, toleranced on the drawing |
| **R** | Machined part in a printed hole: 0.3 mm per side and **three crush ribs** that centre it (ribs 0.4 proud, 1.0 wide) | [FIT-16] |
| **C** | Critical machined dimension | ±0.05 mm on the PDF drawing |
| **K** | Clearance round a bought part whose size is not confirmed | 0.5 mm or more, taken up by foam |
| **N** | Captive hex nut pocket in nylon: across flats + 0.3, depth nut + 0.3, a 0.3 snap bump | M3: 5.8 AF; M2: 4.3 AF |
| **X** | Clearance hole: M3 in nylon Ø3.5, in sheet metal and boards Ø3.2 to 3.4; M2 Ø2.4 | [R1 6.1, 6.4] |

**Rules on every machined drawing [brief 10.8 item 4]:** no PEEK and no PTFE at JLCCNC; "Type II anodise, 8 to 15 µm"; "NO bead blasting" on thin-walled or finely threaded parts (the hat, the hub cup, the clamp ring); **every thread stated in 2D, tapped holes modelled at tap-drill size, threads and the Ø1.50 bore masked before anodising** [FIT-04]; untoleranced sizes ISO 2768-m; no countersink on laser-cut sheet is relied on. M2 tapped holes are below the M2.5 to M6 range that R1 6.3 recalls for JLCCNC: they are asked for in the quote, and the fall-back is the same part with Ø2.4 through holes and M2 nuts (9.2 U-12).

### 2.3 Made parts

Masses are estimates from the sizes in section 3 (MJF PA12 1.01 g/cm³, 6061 and 5052 2.70, PC 1.20, FR-4 1.85).

| No. | Part | Process, material, finish | Mass (g) | Mates with | Fastened by | Fits and critical sizes |
|---|---|---|---|---|---|---|
| **M-FW01** | Lower drum: skirt with the fresh-air chamfer, deck, bellmouth, drum wall, seam floor with the sharp lower lip, three bayonet hooks with centring teeth, three seat ribs, the recess for the guard with six pips, three snap hooks for the inlet sleeve, four column stubs Ø8 with Ø5.3 holes for the steel sleeves, the lower half of the service channel with a funnel mouth, a pocket with one window for M-E03, two rails and a plug hole for the intake probe | JLC3DP MJF PA12, black (PA12S-HP, or PA12-HP dyed), matte as printed | 27 | Hub lugs and hub top [lid]; drum top (column faces, sleeves); guard; inlet sleeve; M-E03; the intake probe | Bayonet on the hub (turn 30 degrees clockwise seen from above to lock); 4 × M3 × 12 into the drum top | Outside exactly [V4] (3.2). Hooks class M to the lugs; teeth 0.3 outside the lugs. Column faces flat within 0.2 (the seam is gauged with pins, 6.2). Guard recess r 37.0 (class S to the guard) |
| **M-F01** | Inlet guard: plain disc **Ø73.3**: holes **Ø2.4 on a 3.0 hexagonal pitch over r 29 to 35** [brief 10.8], Ø4 on 4.8 elsewhere [V4] | JLCCNC laser cut, 304, 0.5 mm, deburred | 8 | Recess under the bellmouth (z 9.5 to 10.0) | Trapped between six pips of the recess and the flange of the inlet sleeve, on a ring of 0.5 silicone sheet [FIT-34] | 0.35 per side in the recess [FIT-03] |
| **M-F02** | Inlet sleeve: flange r 35.8 to 38.5 × 1.0, tube r 35.8 to 37.0 below it to its foot at z 5.9. It holds the guard up and carries the fresh-air seal: a ring of silicone sponge **r 35.5 to 37.0** under its foot that presses on the rim of the hub's well [brief 10.8] | JLC3DP MJF PA12, black | 1.5 | Deck land of M-FW01; guard; hub well rim [lid] | Three snap hooks of the lower drum and a bead of sealant, which also makes the joint airtight | Class S in the snap hooks. Foot height to the hook tops measured at assembly (6.4 D1) |
| **M-T01** | Drum top with the neck: top skin 1.5 with the R4 edge and 0.5 crown [V4], **R5 fillet at the neck's foot**, cap band, seam roof, four column heads 8.4 radial with nut slots, neck Ø56 × 10 with the collar and four nut pockets, **four pilasters in the bore at 34, 163, 209.4 and 348.5 degrees**, the upper half of the service channel, a skin hole 11 × 5, a cable groove on the skin, a cable hole 11 × 5 in the neck foot, two rails for the exhaust probe | JLC3DP MJF PA12, black, matte | 28 | Lower drum; hat; fan board (its rim on the pilasters' sponge pads); head shell (collar); the exhaust probe | 4 × M3 × 12 from below (columns); head shell by 4 × M3 × 8 | Opening **Ø52.4 with three crush ribs** for the hat flange (class R). Key 3.0 wide in a **3.8** notch. Neck bore Ø52.0 |
| **M-T02** | Hat: flange Ø51.8 × 1.5, boss Ø30 with the motor pocket Ø27.6, seat cut to the measured motor (**five files: nominal and -0.4, -0.2, +0.2, +0.4** [brief 10.8]), three posts Ø6.5 tapped M3 × 4.5 blind, lead slot, centre relief Ø7, thermostat seat 21 × 8 × 0.6 deep centred r 19.5, key notch 3.8 wide | JLCCNC machining, 6061-T6, Type II black anodise, NO bead blasting; motor seat, post tops and all threads masked | 11 | Motor base; drum top (flange top against the four pilasters; key); fan board (posts, thermal pad); thermostat | Pushed up against the pilasters by the sponge pads under the fan board, which is screwed to its posts (3 × M3 × 5); a sealant bead round the flange. Motor by 4 × M2 countersunk | **Released after the motors are measured** (3.4). Boss top 0.10 to 0.20 above (post tops - 0.5) so that the 0.5 pad is squeezed [FIT-07]. Seat to flange underside: class C |
| **M-FW02** | Fan wheel A: the V2 wheel [V4], 11 blades; hub ring 1.0 thick with three Ø3.0 holes for the clamp ring's bosses | JLC3DP MJF PA12, black; two pieces | 10 | Hub cup flange and spigot; clamp ring | Clamped by M-FW05 | Hub ring bore **Ø30.6 with three crush ribs** on the cup's spigot Ø30.0 (class R); balanced in place |
| **M-FW02b** | Fan wheel B: 13 blades, exit angle 60 degrees, same envelope (3.4) | as M-FW02; one piece | 10 | as M-FW02 | as M-FW02 | as M-FW02 |
| **M-FW03** | Hub cup: floor 1.2 with the Ø1.50 H7 bore, wall Ø28 inside / Ø30 outside, top flange with 3 × M2 tapped | JLCCNC machining, 6061-T6, Type II clear anodise, NO bead blasting; **bore and threads masked** [FIT-04]; two pieces | 5 | Motor shaft stub and bell face; wheel; clamp ring | 2 × M2 countersunk into the bell face (length set at G1) | **Released after the motors are measured.** Bore Ø1.50 H7 after anodising; flange face square to the bore within 0.02; countersinks Ø3.6 |
| **M-FW05** (new) | Wheel clamp ring: r 15.3 to 19.3 × 1.0 with three bosses Ø2.8 × 0.95 below it that pass the hub ring and bear on the cup flange; three countersinks for M2 | JLCCNC machining, 6061-T6, Type II clear anodise, NO bead blasting; two pieces | 1.3 | Hub ring of the wheel; cup flange | 3 × M2 × 4 countersunk, threadlocker | Metal to metal clamp: the nylon hub ring is squeezed 0.05 and cannot creep loose [FIT-26] |
| **M-G01** | Head shell: floor 1.5 with a Ø54 × 0.5 recess over the neck (its depth a checked size), two kidney slots, pocket ribs, wall to z 52.8, four post pilasters Ø7.6 at (±24.7, ±24.7) with M2 nut slots, USB-C notch 13.7 wide from z 45.2 | JLC3DP MJF PA12, black, matte | 15 | Collar of M-T01; pack; head board; top ring (shadow gap 0.3) | 4 × M3 × 8 with washers, silicone washers and 2.5 mm spacers plus shims into the collar's nuts | Pocket 63.0 × 41.5 (class K to the pack). Floor underside to post tops 13.9 (checked on arrival) |
| **M-G02** | Top ring, which is also the light ring: flat ring Ø48.6 to Ø80, **1.5 thick**, 0.8 chamfer on the outer top edge, four bosses Ø7 × 1.2 down to the board, each with a 90 degree countersink for an M2 head | JLCCNC machining, clear polycarbonate, bead-blasted on all faces (frosted). Second choice if JLC declines: SLS white nylon 3201PA-F, same model | 5.9 | Board top (through its bosses); button cap (its tabs); the 18 LEDs glow through it | 4 × M2 × 8 countersunk through its bosses and the board into M2 nuts in the four posts | 0.3 shadow gap over the shell wall; 0.6 per side round the button cap. **Not acrylic** [brief 10.7]. No alcohol on it (PC crazes under stress) |
| **M-G03** | Button cap Ø47.4 × 1.0 with a flat centre pad and **three tabs** (at 90, 210 and 330 degrees) that reach under the ring's inner edge and into three slots of the head board | JLC3DP MJF PA12, black, matte | 2.5 | Switch E1-SW1; top ring; board slots | Captive under the top ring: 0.5 free (0.05 to 0.95 over the tolerances) | 0.6 all round to the ring (class M). Centre pad 1.0 +0.05: checked and filed on arrival (3.1) |
| **M-G05** | Spreader plate Ø75 with two windows over the kidney slots and the screw bosses, six slots **2.2** wide for the pocket's ribs and four post notches (3.6) | JLCCNC laser cut, 5052, 0.5 mm, deburred, edges broken, bright | 6 | Floor (on the silicone ring and the aerogel disc); pack | Lies loose under the pack; polyimide tape on its top face | Flat within 0.3 |
| **M-E01** | Head board (5.2) | JLCPCB, 4 layers, 1.0 mm FR-4 TG155, ENIG, black mask; **Standard assembly, both sides** | 14 | Posts; pack; cables; button cap; top ring | The four M2 × 8 that also hold the top ring | Outline Ø74.6 with three slots for the cap tabs |
| **M-E02** | Fan board (5.3) | JLCPCB, 4 layers, 1.0 mm FR-4 TG170, ENIG; **Standard assembly, both sides** | 9 | Hat posts and thermal pad; pilasters of M-T01 (sponge pads); cables; wires | 3 × M3 × 5 with washers into the hat posts | Outline Ø50.0 with one slot and one edge notch |
| **M-E03** | Hall board (5.4): Hall switch, deck sensor, sockets for the drum cable and the intake probe | JLCPCB, 2 layers, 0.8 mm FR-4 TG155; Economic assembly, one side; **all vias tented or plugged** | 1 | Deck pocket of M-FW01 | Two crush ribs and two snap tabs; a bead of sealant round its edge | 26 × 12; parts on the top face; pocket 26.8 × 12.8 |
| **M-E04** | Probe board (5.4): a socket, and a sensor at the end of a narrow neck; five assembled, two fitted | JLCPCB, 2 layers, 0.8 mm; Economic assembly, one side | 0.5 each | Rails under the skin of M-T01 (exhaust air); rails under the deck of M-FW01 (intake air); the dummy pack; taped anywhere (test probe) | Slides into its rails behind a snap bump; polyimide tape elsewhere | 22 × 8, neck 2 × 10 |
| **M-X08** | Balance guard: a ring Ø100 inside, 30 high, with four feet that fit the drum top's four column heads; the stand while the fan board is fitted and the guard round the wheel while it is balanced | JLC3DP MJF PA12 | - | Drum top | Stands by itself | - |
| **M-X10** | Cutting template for the upper lid's sheet parts: seal rings r 35.5 / 37.0 (one per sheet thickness), pilaster pads, kidney plugs, plug for the deck hole, aerogel disc Ø53, guard ring, silicone washers, spacers for the smaller packs | JLC3DP MJF PA12, one flat plate 2 thick | - | Sheets BP-42, BP-56, BP-57 | - | - |
| **M-X09** | Dummy pack 62 × 40.5 × 8.0 with a recess in its top face for an M-E04 lying sensor-down (6.6) | JLCCNC machining, 6061, as machined | 54 | Pocket of the head | - | Its heat capacity (about 48 J/K) is close to the pack's |

**Seventeen made designs for the upper lid** (sixteen fitted: wheel B is a spare design), 17 made pieces fitted (two probe boards), and three tools.

### 2.4 Bought parts (upper lid)

Links, prices and second sources for BP-04 to BP-27 are in `proto/research/bought_parts.csv`; for the motors in R6 section 4; for the packs in R7 sections 3 and 8.3; for board-level parts and cables in R8 and `R8_parts.csv`. Rows marked **new** are added by this document; **changed** rows were corrected at revision 2.1. Every listing is UNCONFIRMED until the founder opens it (9.2).

| No. | Part | Use | Qty | Note |
|---|---|---|---|---|
| **BP-50** (new) | FlyFishRC Flash 2004 1800KV motor (26.0 × 16.5 mm, 4 × M2 base, 22 AWG leads 150 mm, N52SH stated) | Fan motor, first choice | 3 | [R6 4.1]. WREKD (US) showed stock at $20.49. **Buy first** (gate G1) |
| **BP-51** (new) | FlyFishRC Flash 1804 2450KV motor (23.8 × 16.5 mm) | Second source, same hat and hub cup | 2 | [R6 4.2]. Amazon.com B0DR8PRZ44 (single-motor option) |
| **BP-52** (changed) | Jauch LP103450JH+PCM+PTC+2 WIRES 70MM, 1,920 mAh, discharge to 60 C | Pack for the first heat tests and every test near the pack limit | 1 | [R7 8.3]. DigiKey. Used only if it measures 10.34 mm thick or less (G2). Its wires into E1-J2 if they are 24 to 18 AWG; if they are 26 or 28 AWG, through the lever splice BP-63 onto two 22 AWG tails [FIT-27] |
| **BP-53** (new) | US Electronics USE-104060-3K-PCBJST, 3,000 mAh, discharge to 55 C, JST PH plug | Runtime pack, induction only, after the dummy-pack test | 1 | [R7 3]. **Zoro**, not DigiKey (the $350 shipping fee) |
| BP-12 (changed) | KSD9700 fire thermostat, **130 C**, normally closed, automatic reset, **metal can 20 × 7.4 × 3.6** (only a listing that states this size), leads 24 to 18 AWG | On the hat, in series with the motor driver's supply | 5 at 130 C, 2 at 125 C, 2 at 135 C | [brief 10.7, R8 3.11]. A body over 20.5 × 7.6 × 3.8 does not fit the seat: return it [FIT-19]. Each one is tested on a hot plate (6.2) |
| **BP-54** (changed) | Molex PicoBlade ready-made cables, both ends plugged, 28 AWG (15134 series): 6-circuit 100 mm; 5-circuit 100 mm; 2-circuit 100 mm; 2-circuit 50 mm; 2-circuit 300 mm | Head board to fan board; M-E03 to fan board; exhaust probe; intake probe; test probe | 2; 2; 3; 2; 2 | DigiKey or Mouser. Part numbers and the wire's temperature rating UNCONFIRMED: if the insulation is under 105 C, the slack is kept out of the hat's ring space (G4) [PWR-23]. If PicoBlade cannot be had: JST SH with the lead's waiver [brief 10.7] |
| **BP-55** (changed) | Silicone-insulated stranded wire, 22 AWG, red and black | Two supply wires, **140 mm** each; two 60 mm tails for the splice | 1 m each | Stripped 8 mm at both ends by you |
| BP-30 | Thermal gap pad, electrically insulating, 0.5 mm (and 0.6 mm), 3 W/mK class, rated 150 C or more | Fan board on the hat boss (disc Ø30 with holes); one 6 × 6 piece on each of RT2 and TH1 | 1 sheet each | - |
| **BP-56** (new) | Aerogel insulation sheet 1.0 mm (about 0.02 W/mK, rated 200 C or more) | Disc Ø53 in the head floor's recess | 1 sheet 100 × 100 or larger | Second choice: closed-cell silicone foam 1.0 mm (the pack then runs about 0.5 K warmer, est.) |
| **BP-57** (new) | Solid silicone rubber sheet 0.5 mm, 60A | Ring on the outer head floor; ring under the guard's rim; washers under the floor screws (two layers) | 1 sheet 150 × 150 | Cut with the template M-X10 |
| BP-42 (changed) | Closed-cell silicone sponge sheet **2.4, 3.2 and 4.0 mm** | Seal ring under the inlet sleeve (one thickness chosen at assembly); four pads on the neck's pilasters (3.2); plugs for the kidney slots and the deck hole; spacers for the smaller packs | 1 sheet each | [FIT-12] |
| BP-31 (changed) | Aluminium foil tape 50 mm, adhesive rated 150 C or more | **The whole underside of the head floor** [PWR-4]; cover of the cable groove; holding the thermostat; **balance weights** | 1 roll | Check the adhesive's rating [R6 8] |
| BP-26 | Polyimide (Kapton) tape | On the spreader plate; holding probes | 1 roll | As R2 |
| **BP-58** (changed) | Round spacers for M3, unthreaded, stainless: **Ø5 × 2.5** (head floor) and **Ø5 × 9.0** (column sleeves); M3 stainless shim washers 0.1, 0.2 and 0.3 mm (DIN 988) | Head floor (4, with shims chosen to the measured bosses); drum columns (4) | 8 and 8; one shim set | [FIT-17, FIT-18] |
| **BP-59** (changed) | M2 A2 screws: countersunk hex socket M2 × 3, × 4, × 5 (motor base and bell face: lengths chosen at gate G1 from these standard lengths), **M2 × 4** (wheel clamp ring), **M2 × 8** (top ring); M2 hex nuts ISO 4032 (4); M2 shim washers 0.1, 0.2 and 0.3 mm | Motor, hub cup, clamp ring, top ring | 20 of each length; 10 nuts; one shim set | M2 countersunk hex-socket screws are sold to "DIN 7991" though the standard starts at M3: the listing's head size (Ø3.8 to 4.0, 1.2 high) is checked [FIT-35] |
| BP-16 to BP-19 (changed) | M3 A2 screws and nuts: button head ISO 7380 **M3 × 5** and **M3 × 12**; socket cap ISO 4762 M3 × 8; hex nuts ISO 4032; washers ISO 7089 | Everything else (2.5) | 2 × the count | As R2 |
| **BP-60** (new) | Medium threadlocker rated 150 C or more (Loctite 243 class) | Bell-face, motor-base, clamp-ring and hat-post screws | 1 small bottle | - |
| **BP-61** (new) | Silicone thermal paste rated 200 C | Motor base to hat; thermostat to its seat | 1 small tube | - |
| BP-20 | DOWSIL 748 neutral-cure silicone sealant [R5] | Hat flange rim; inlet sleeve to the deck; edge of M-E03; the motor-lead slot; the sponge ring to the sleeve; **the skin hole and the neck's cable hole round their cables** [FIT-21] | (shared with the cartridge) | - |
| **BP-62** (new) | Milligram scale (0.001 g) | Weighing the balance weights | 1 | About $20 (est.) |
| **BP-63** (new) | Lever splice for 0.14 mm² wire and up (WAGO 221-412 class; the 0.14 mm² rating is UNCONFIRMED) | Fall-back for thin pack leads | 2 | [FIT-27] |
| **BP-64** (new) | Feeler gauge set 0.05 to 1.0 mm; two drill bits as pin gauges, 4.3 and 4.7 mm; small flat screwdriver 2 mm (WAGO push buttons); JST pin tool; 3.3 Ω 5 W resistor | Checks and assembly (6.1) | 1 each | [FIT-30] |
| BP-22 (changed) | Tools: hex keys **1.3**, 2.0 and 2.5 mm (ball end); wire stripper; flush cutters | 6.1 | 1 set | [FIT-30] |
| BP-24, BP-25, BP-39 | Multimeter; USB-C charger 5 V 3 A and data cable 2 m; bench power supply with current limit | Section 6 | 1 each | The bench supply also feeds the gas tests (6.7) |

### 2.5 Screws, nuts, plugs: the count

| Joint | Screw | Count | Thread in | Tool |
|---|---|---|---|---|
| Lower drum to drum top (four columns) | M3 × 12 button head, from below, through a steel sleeve Ø5 × 9 | 4 | Captive nut in each column head (class N) | 2.0 mm key |
| Fan board and hat to the drum top | M3 × 5 button head with washer, from above | 3 | Hat posts (aluminium, tapped M3 4.5 deep, blind) | 2.0 mm key |
| Head shell to the neck collar | M3 × 8 socket cap with washer, silicone washer, spacer Ø5 × 2.5 and shims, from inside the head | 4 | Captive nut in the collar (class N) | 2.5 mm key |
| **M3 total** | | **11** (8 nuts) | | |
| Top ring and head board to the four posts | M2 × 8 countersunk | 4 | Captive M2 nut in each post (class N) | 1.3 mm key |
| Motor to hat | M2 countersunk, length from gate G1 | 4 | Motor base | 1.3 mm key |
| Hub cup to the bell face | M2 countersunk, length from gate G1 | 2 | Bell face | 1.3 mm key |
| Clamp ring and wheel to the hub cup | M2 × 4 countersunk | 3 | Cup flange (aluminium) | 1.3 mm key |
| **M2 total** | | **13** (4 nuts) | | |

Plugs to push in: 9 (battery 1; head cable 2; drum cable 2; exhaust probe 2; intake probe 2); the 300 mm test-probe cable adds 2 when a test needs it [FIT-29]. Wire ends into push-in terminals: 9 (motor 3, thermostat 2, supply wires 4); a Jauch pack adds 2 (or 2 into the splice and 2 tails). **Solder joints: 0. Crimps: 0. Heat-set inserts: 0.** Two screw families (M3 and M2, A2 stainless).

---

## 3. The stack, and every size

Sketches: `fig/arch_stack.svg`, `fig/arch_drum.svg`, `fig/arch_neck.svg`, `fig/arch_head_x.svg`, `fig/arch_head_y.svg`, `fig/arch_harness.svg`. All sizes in mm, nominal, in the frame of the first page. Fit classes as 2.2. The CAD job models these numbers; where the sketches and this text differ, the text and the check script are right.

### 3.1 Height, layer by layer

| Layer | Thickness | z from | z to | Above the pan rim (top of layer) |
|---|---|---|---|---|
| Pan-rim seat plane to the dome's top at the hole edge [lid] | 73.0 | -73.0 | 0.0 | 73.0 |
| Drum (foot at z 0.3; it rides up on the hub's lugs, hook tops at z 3.0) | 27.0 | 0.0 | 27.0 | 100.0 |
| Neck | 10.0 | 27.0 | 37.0 | 110.0 |
| Head floor, nylon (1.0 thick over the neck's bore, where a Ø54 recess takes the aerogel disc); foil tape 0.1 under it | 1.5 | 37.0 | 38.5 | 111.5 |
| Silicone sheet on the outer floor; the 1.0 aerogel disc fills the recess and this layer over the bore | 0.5 | 38.5 | 39.0 | 112.0 |
| Aluminium spreader plate (polyimide tape 0.06 on it) | 0.5 | 39.0 | 39.5 | 112.5 |
| Battery pack (first choice 10.0 at most) | 10.0 | 39.5 | 49.5 | 122.5 |
| Room for the pack to swell (1.34 over the tape) | 1.4 | 49.5 | 50.9 | 123.9 |
| Head board | 1.0 | 50.9 | 51.9 | 124.9 |
| Top ring (the light ring) on its four bosses: bosses 1.2 above the board, ring 1.5 | 2.7 | 51.9 | 54.6 | **127.6** |
| Beside it: button switch 1.5 on the board, button cap 1.0 on the switch | 2.5 | 51.9 | 54.4 | 127.4 (0.2 under the ring) |

**Worst case.** Only the tolerances that make the lid taller count against the limit. The lower lid's share is taken from its numbers file: the tallest, thickest and widest glass the ruling allows with its own sheets adds **4.226** above its nominal; the lid leaves **1.174** for the upper lid (`P1_r2_lid_numbers.json`, `height.margin_left`).

| Tolerance, each at its worst | Top ring | Button cap |
|---|---|---|
| Lower lid: glass 4.2 thick, +2.0 tall, +1 wide, and its sheets [lid] | +4.226 | +4.226 |
| Hub: lug underside to the hub top, machined | +0.10 | +0.10 |
| Lower drum, printed: hook-foot top (riding on the lugs) to the column face | +0.30 | +0.30 |
| Drum top with neck, printed: column face to collar top | +0.30 | +0.30 |
| Head shell, printed: floor underside to the post tops | +0.30 | +0.30 |
| Head board 1.0 | +0.10 | +0.10 |
| Top ring with its bosses, machined | +0.05 | - |
| Switch (est.) / button cap at its centre pad, **checked and filed to +0.05 on arrival** | - | +0.10 / +0.05 |
| **Worst case above the seat plane** | **132.98** | **132.88** |
| The same with the design glass (3.0 to 3.2 mm: lower lid +3.5) | 132.25 | 132.15 |

- **Nominal 127.6 mm, at the target (128) and as brief 10.9 keeps it. Worst case 132.98 mm, under the 133.0 limit by 0.02** with the most unfavourable glass the ruling allows; the upper lid uses 1.15 of the 1.174 the lid leaves it. Likely spread (root sum of squares) ±2.3.
- The head is the ring's top. The button cap is a printed part (±0.3): **without its arrival check it could reach 133.13**, so 6.2 checks its centre pad (1.00 to 1.05 thick; file the pad if thicker). With the 3.0 or 3.2 mm glass ordered first (brief 10.9) the margin is 0.75.
- The head stays 17.6 tall (D-2 accepted): the pack keeps 1.4 to swell (1.34 over the tape). **Nothing may be added to this stack.**

### 3.2 The drum

**Outside and air path: CAD V4, unchanged except the seam's width.** The CAD job takes these from `cad/panhalo_v4.py` (`deck_profile`, the shell profile and the seam) and checks them against this table.

| Feature | Size |
|---|---|
| Drum outside | Ø123.0 (r 61.5), foot z 0.3, top z 27.0 at the neck, crowned 0.5 (z 26.5 at r 57.5), top edge radius 4.0 |
| Skirt | Inner r 60.0; inner chamfer from (r 60.0, z 2.3) to (r 61.0, z 0.3) |
| Deck underside | z 10.2 from r 38.6 to r 60.0; z 9.5 from r 37.0 to r 38.6 (the land the inlet sleeve seats on; V4 to r 38.5); z 11.0 from r 31.0 to r 37.0 (the recess over the guard). Under the Hall board's pocket the deck is thickened to z 9.0 (12.8 wide, r 38.6 to 56.9: 0.15 cm2 of the channel) |
| Bellmouth | Throat r 26.0, top z 16.0; underside lip radius 5.0 about (r 31.0, z 16.0); wall 1.0 |
| Deck top | z 12.0 from r 31 to r 38; z 11.5 from r 38 to r 60 |
| Inlet guard M-F01 | **Ø73.3** × 0.5 at z 9.5 to 10.0 in the recess (r 37.0, 0.35 per side): held 1.0 below the recess's ceiling by six printed pips (Ø2 at r 35.5), and up by the inlet sleeve on a ring of 0.5 silicone. **Holes Ø2.4 on a 3.0 pitch over r 29 to 35** (a magnet is Ø3.18: it cannot pass), Ø4 on 4.8 elsewhere; the guard's open area is 2 % smaller (est. +0.5 Pa at Medium) |
| Inlet sleeve M-F02 | Flange r 35.8 to 38.5, z 8.5 to 9.5; tube r 35.8 to 37.0 from z 8.5 down to its foot at z 5.9. Entry to the hub's annulus beside it 12.41 cm2 (V4 11.47) |
| Fresh-air seal [brief 10.8] | A ring of silicone sponge **r 35.5 to 37.0**, bonded under the sleeve's foot (rigid foot r 35.8 to 37.0, so 0.8 mm of the sponge is backed on the rim r 35.45 to 36.6), on the rim of the hub's well at z 3.7. Free gap foot to rim 2.2 (1.5 to 2.9 over the print tolerances): the founder measures it (6.4 D1) and cuts the ring from the 2.4, 3.2 or 4.0 mm sheet so that it is squeezed **20 to 40 %** (3.2 mm at nominal: 31 %, about 9 N, est.). The rigid foot is 0.55 from the cartridge's chimney (r 35.25); the soft sponge 0.25. A smoke check for a leak there is part of the first run (6.5) |
| Seam, lower wall | From (r 61.5, z 18.45) down at 30 degrees to (r 55.87, z 15.20); wall 1.5 thick; sharp lower lip as printed |
| Seam, upper wall | From (r 61.5, z 22.98) to (r 55.87, z 19.73); roof 1.5 thick |
| Seam passage | **3.92** wide square to the flow (V4 3.715; inside V4's opening 18.45 to 23.0 on the drum face), 6.5 long, open all round, **no struts in it**. Entry 13.77 cm2: a print 0.2 small still gives 13.07 [FIT-14]. Arrival gauge: a 4.3 mm pin enters vertically everywhere (13.0 cm2 needs 4.28), a 4.7 mm pin nowhere (14.0 needs 4.61) |
| Top skin | 1.5 thick, following the crown: underside z 25.40 at r 26, 25.26 at r 40, 25.0 at r 59; cap band r 59.0 to 61.5; R5 fillet at the neck's foot |
| Bayonet hooks | 3, at 90, 205 and 330 degrees, 24 degrees long: foot r 52.0 to 57.5, **z 2.0 to 3.0** (1.0 thick), leg r 56.0 to 57.5. **A centring tooth on each leg, inner face r 55.8, over z 3.0 to 4.2**, stands 0.3 outside the lug's outer end when locked: the three lugs centre the drum to about ±0.6 [FIT-12]. They pass under the hub's lugs (underside z 3.0) and lock by a turn of **30 degrees clockwise seen from above** [brief 10.8]. An arrow and the word LOCK are printed on the drum top, raised 0.3 (text 3 mm high) |
| Seat ribs | 3, at 0, 120 and 240 degrees: radial ribs 1.5 thick from r 42.5 to 46.5, hanging from the deck to z 4.2, which is 0.5 above the hub top |
| How the drum sits | The sponge ring pushes the drum up until the hook tops meet the lugs; that is its working height. To fit or remove it you press it down 0.5 mm onto the seat ribs (then 0.5 free under the lugs, 0.2 at the print limits) and turn. The bayonet turns with about 0.34 N m (sponge and hooks, est.; brief 10.8: 0.5 or less). Pressed down, the hook feet are at z 1.5 to 2.5, 0.6 above the hub flange at r 52 [FIT-42] |

**Construction: two printed parts (MJF PA12) that meet at five faces, located by two steel sleeves.**

| Feature | Lower drum M-FW01 | Drum top M-T01 |
|---|---|---|
| What it carries | Skirt, deck, bellmouth, seat ribs, seam floor, hooks; the inlet guard and the inlet sleeve are fitted to it | Top skin, cap band, seam roof, neck, collar |
| Four screw columns at **r 51.2**, at 40, 125, 225 and 310 degrees | Stubs **Ø8.0** from the deck top (z 11.5) to the joint face z 17.0, hole Ø5.3 from the deck's underside | From the skin down to z 17.0. The lowest 5.7 mm (z 17.0 to 22.7) is a head **8.4** radial × 8.65 along the rim with a slot for the nut (5.8 across, 2.7 high, at z 19.2 to 21.9, open on one side along the rim, with a 0.3 snap bump; walls 1.3); hole Ø5.3 from z 17.0 to the nut, Ø3.5 above it to z 24.5 |
| Screws and sleeves | **A stainless sleeve Ø5 × 9.0** in each column from the deck's underside (z 10.2; it stands 0.1 proud there, so the screw head bears on steel) to the nut's face (z 19.2), across the joint: the clamp runs metal to metal, and the sleeves are the spigot that locates the two halves (0.15 per side) [FIT-13, FIT-17]. **M3 × 12** button head from below: it ends at z 22.2, through the nut, 2.3 short of the blind end | Captive M3 nut in each column head |
| Service channel (for the drum cable) | U-section 10.0 along the rim × 6.0 radial, walls 1.0, centred r 52.5 at 285.8 degrees, open toward 270 degrees, **its inner wall cut back into a funnel over the last 4 mm** so that the plugs of M-E03 J1 and of the exhaust probe turn into it [FIT-23]; from the deck top to z 17.0 | The same section from z 17.0 to the skin; two 0.5 lips at its open side hold the cable in; at its top a hole **11 × 5** through the skin [FIT-22] |
| What sets the seam's width | The joint faces at z 17.0 (flat within 0.2; the pin gauge is the check) | The same |

- The columns' heads end 0.47 inboard of the seam entry (r 55.87) and **7.0** from the wheel's tip (the Ø8 stubs: 7.2). CAD V4 kept 12 mm between the wheel and its struts; this is closer and is a noise risk (R-6). The four angles are unequal on purpose (spans 85, 100, 85, 90 degrees) and keep every screw head 8 degrees or more from a hook foot, so the key reaches it.
- Why no struts in the seam (D-7, accepted): a strut that lets a cable plug through is 11.6 wide and 6.4 deep, and at V4's width it takes the entry to 12.61 cm2. At the widened 3.92 it would leave 13.32, which is less than one print tolerance above the rule; the cable goes up the service channel inboard of the seam and crosses the drum's top in a groove (3.3).

**Flow areas (cm²)**

| Section | P1 | CAD V4 | Note |
|---|---|---|---|
| Fresh air: shadow gap at the drum foot | 19.51 | 18.93 | The P1 glass has no printed band under the drum [lid] |
| Fresh air: path under the skirt | 17.90 | 17.90 | |
| Fresh air: under-deck channel at r 42 | 17.15 | 17.15 | Further out, of about 29 at r 52: four screw heads take 0.38, the intake probe with its rails about 0.7, M-E03's pocket floor 0.15. The three seat ribs take 0.27 just outside r 42 |
| Fresh air: entry to the hub's annulus beside the inlet sleeve | 12.41 | 11.47 | Annulus itself 13.01, nozzle 9.13 [lid] |
| Wheel eye, net of the hub cup | 14.17 | 13.19 | Cup r 15.0 (V4 16.0) |
| Seam entry (r 55.87) | 13.77 | 13.04 | The smallest clean-air section; ruling: 13.0 or more; inside the 13.0 to 14.0 band of CAD V4's checks |
| Seam at r 58.5 | 14.42 | 13.43 | V4 net of its four struts |
| Seam exit on the drum face | 15.16 | 14.36 | The jet leaves about 5 % slower than in V4 (est.) |
| Columns and service channel in the fan chamber | 15 % of the rim at the column heads, 13 % at the stubs | - | Chamber section there about 44 cm2, three times the seam |

### 3.3 Sensor boards and the cable route in the drum

Sketch: `fig/arch_harness.svg`. Everything sits near 270 degrees (the cook's side), over one of the cartridge's three magnets. Positions along the rim are given as **t**, in mm from the 270 degree line at r 52.5, positive in the direction the wheel turns (counter-clockwise seen from above).

| Item | Where | Sizes |
|---|---|---|
| **M-E03 Hall board**, 26 × 12 × 0.8, parts on its top face | Radial, on the 270 degree line, from r 30.5 to r 56.5, in a pocket of the deck: **top face at z 10.8** (0.7 under the outer deck top) | Pocket **26.8 × 12.8 with two crush ribs** [FIT-33], floor 1.0 thick at z 9.0 to 10.0 (the deck is thickened downward under it). Inboard of r 38 the pocket is a window through the deck and the board bridges it; the board's vias are tented or plugged and its edge is sealed, so no outlet air leaks back into the inlet. Two snap tabs |
| Hall switch on M-E03 | **r 32.1** (chip centre 1.6 from the board's inner end), on the magnets' radius; sensing element at **z 11.0** (0.2 above the board, UNCONFIRMED) [brief 10.8: r 32.1, z 11.5 or lower] | 3.55 above the magnet's face (z 7.45) with 3.0 mm glass. Chip 0.4 and capacitor 0.5 tall: nothing stands above z 11.3 |
| Deck sensor on M-E03 | r 40, top face | 0402 thermistor: the temperature of the drum's floor |
| J1 on M-E03, 5 circuits | r 43.0 to 54.4, t +1.8 to +6.0, mouth at t +6.0, into the channel's funnel | Side-entry socket 3.4 tall (top z 14.2, mated plug to z 14.7): outside the wheel's tip by 3.0 and below the blade exit (z 14.6 to 23.1) |
| J2 on M-E03, 2 circuits (the intake probe) | r 43.0 to 50.65, t -6.0 to -1.8, mouth at t -6.0 | As J1 |
| Plug hole in the deck | r 44.0 to 49.6, t -11.7 to -7.5 | 5.6 radial × 4.2 along the rim: the intake probe's plug comes up through it; then closed with a plug of silicone sponge |
| **Intake probe**, an M-E04 under the deck [brief 10.8] | In two printed rails, along the rim at r 48 to 56, t -36 to -14 (231 to 255 degrees); socket end at t -14, sensor at t -35 | Parts face up; board underside z 5.3, sensor at z 6.1 to 6.6 in the middle of the fresh-air channel. The hub falls from z 3.7 at r 47 (R3 step) to 1.23 at r 51 and 0.27 at r 54 [lid section 10]: the rails (to z 4.5, with a snap bump) stay 1.4 above it at r 48 and 0.9 with the drum pressed down; the sensor stands 5 above it; one cable hook beside the plug hole |
| **Exhaust probe**, an M-E04 under the skin | In two printed rails 1.5 below the skin, along the rim at r 47 to 55, body t -3 to +9, sensor at t -12 (257 degrees) | Parts face down; socket mouth at t +9 toward the channel's funnel; 7.0 from the wheel's tip, 0.5 inboard of the seam entry. The sensor is upstream of the service channel, in the air that is about to enter the seam |
| Service channel and skin hole | r 52.5, 285.8 degrees (t +14.5) | 3.2 |
| Cable groove on top of the skin | From the skin hole to the neck's foot, radial at 285.8 degrees, r 28 to r 50 | 7.0 wide, 1.0 deep: floor 1.0 thick, two ridges 1.0 wide standing 0.5 above the skin. The floor rises to z 27.0 over its last 3 mm. **The skin hole is sealed round the two cables with DOWSIL 748 after step D5** [FIT-21], then the groove is covered with foil tape 12 × 30 |
| Cable hole in the neck's foot | 285.8 degrees, 273.7 to 297.9 degrees | **11 × 5** (z 27.0 to 32.0): the 5-circuit plug passes flat beside the 2-wire cable with 0.75 to spare at print tolerance [FIT-22]; sealed round the cables after wiring |

**Why the parts are where they are**
- Nothing may hang under the deck where a hub lug passes when the drum is turned to lock. The drum goes on turned 30 degrees and is turned back clockwise (brief 10.8: "the drum locks clockwise seen from above"), so the lugs (20 degrees wide at 90, 205, 330 [lid]) sweep 50 to 100, 165 to 215 and 290 to 340 degrees of the drum. The intake probe, its rails, the plug hole and the cable loop lie between 228 and 276 degrees.
- The intake sensor must stand in the fresh air on a long thin neck. A sensor on the Hall board itself would read the board, which the exhaust heats from above. The probe board's neck is 10 mm of bare laminate with two 0.1 mm tracks; the reading is within about 10 % of the difference between the board's body and the air (est.).
- The exhaust probe's body hangs in the discharge near the columns' radius, 7 mm from the wheel. It blocks 2 % of the chamber's section.

**Cables in the drum** (ready-made, plug at both ends; BP-54)

| Cable | From | Route | To | Path | Bought length | Slack |
|---|---|---|---|---|---|---|
| Drum cable, 5 wires | J1 of M-E03 | Into the service channel's funnel, up to the skin hole, along the groove, through the cable hole | J5 on the fan board's underside | 64 | 100 | 36 |
| Exhaust cable, 2 wires | Exhaust probe under the skin | Skin hole, groove, cable hole | J6 on the fan board | 64 | 100 | 36 |
| Intake cable, 2 wires | Intake probe under the deck | Up through the plug hole | J2 of M-E03 | 20 | 50 | 30 (one loop under the deck, in the hook) |

The slack of the two long cables lies in the neck, in the ring-shaped space round the hat's boss. The plugs and the bend of their 28 AWG wires (radius about 2 mm) are modelled by the CAD job (8.2).

### 3.4 Motor, hat, hub cup and wheel

Sketch: `fig/arch_drum.svg`. The stack is R6's (its section 6), with the wheel of CAD V4, **set 0.4 lower than revision 2 drew it** so that the wheel's back plate clears the crowned skin [FIT-05]. **The hat and the hub cup are released only after gate G1** (the motors measured, R6 section 10).

| Level | z | Rule |
|---|---|---|
| Fan board underside = top of the hat's three posts | 30.6 | 0.4 lower than revision 2: the terminals keep 0.8 under the head floor [FIT-06] |
| Hat boss top (thermal pad 0.5 between it and the board, squeezed to 0.35) | 30.25 | 16 to 44 % squeeze over the machining and pad tolerances [FIT-07] |
| Motor seat in the hat (the ceiling's underside) | **14.8 + H** = 28.3 for H 13.5 | G1. H is the motor's height from its base face to its bell face. Ceiling 1.95 for H 13.5; it must not be under 1.5 (H up to 13.95). **Five hat files** at the nominal seat and -0.4, -0.2, +0.2, +0.4: the founder measures the motor and picks a file; nobody edits CAD to order a part [brief 10.8] |
| Hat flange (in the drum's top skin) | 25.5 to 27.0 | Its underside is 1.4 above the wheel's back plate |
| Clamp ring M-FW05 (aluminium) on the wheel's hub ring | 23.3 to 24.3 | 1.2 under the hat flange |
| Wheel back plate | 23.1 to 24.1 | [V4] 1.0 thick; 1.16 under the skin at the wheel's rim (r 40) |
| Wheel hub ring | 22.3 to 23.3 | 1.0 thick, on the cup's flange |
| Hub cup flange | 20.8 to 22.3 | |
| Motor bell face = hub cup floor, inside | 14.8 | R6 |
| Hub cup floor, outside (the "nose") | 13.6 | R6: 13.5 or higher |
| Shaft tip | 11.8 (stub 3.0) | R6: 11.0 or higher. Guard top at 10.0 (R6's longest stub, 4.2: 10.6) |

| Motor (R6 figures; UNCONFIRMED until measured) | Ø | H | Stub | Seat for this motor | Gap bell to cup wall | Gap bell to hat pocket |
|---|---|---|---|---|---|---|
| FlyFishRC Flash 2004 1800KV, first choice | 26.0 | 13.5 | 3.0 | z 28.3 | 1.0 | 0.8 |
| FlyFishRC Flash 1804 2450KV, second source | 23.8 | 13.5 | 3.0 | z 28.3 | 2.1 | 1.9 |
| T-Motor F2004 1700KV (induction only) | 24.3 (est.) | 13.8 | 3.5 | z 28.6: the +0.2 or +0.4 file | 1.85 | 1.65 |

The seat is machined to the measured height, so that the motor's base lies with its whole face on the hat, with thermal paste (D-12, accepted). M2 shim washers (0.1, 0.2, 0.3) are bought only to trim a motor that differs from the batch that was measured, and as the field fix for a back plate that rubs (6.4 A5): shims under the motor lower the wheel.

**Hat M-T02** (6061-T6, turned and milled; Type II black anodise, NO bead blasting; motor seat, post tops and every thread masked)

| Feature | Size |
|---|---|
| Flange | Ø51.8, z 25.5 to 27.0, in the skin's opening **Ø52.4 with three crush ribs** (class R); a notch **3.8** wide × 1.2 deep in its rim at 180 degrees takes a key of the skin (3.0 wide) and fixes its angle |
| Boss | Ø30.0, from z 27.0 to 30.25 |
| Motor pocket | Ø27.6, from the flange's underside up to the seat |
| Motor screws | 4 × M2 countersunk from above (holes Ø2.2, countersink Ø3.6), on the motor's hole circle (Ø12, G1), heads flush in the boss top. The pattern is turned about the axis so that the motor's leads leave at 0 degrees (G1, item 13 of R6's list) |
| Screw length | From the standard lengths M2 × 3, × 4, × 5: overall length = ceiling + thread reach, with the reach 0.3 short of the usable thread in the motor's base (G1). If no standard length fits, the seat file is chosen 0.2 deeper or shallower so that one does (brief 10.8's five files) [FIT-35]. A screw that is too long touches the winding (R6) |
| Centre relief | Ø7 through the ceiling (shaft end and clip, R6); the thermal pad above closes it |
| Lead slot | 4.6 wide, at 0 degrees, through the boss wall and the ceiling from r 8.0 to r 15.0, full height of the boss. Closed with sealant after the motor's leads are through |
| Posts | 3 × Ø6.5 on r 21.0 at 15, 135 and 255 degrees, from the flange top to z 30.6, **tapped M3 4.5 deep, blind** (they do not break through the flange [FIT-36]) |
| Thermostat seat | Pocket 21 × 8 × **0.6** deep in the flange top, **centred r 19.5** at 75 degrees, long side along the rim: inner edge 0.5 from the boss, outer corners inside the flange [FIT-36]. It takes only the 20 × 7.4 × 3.6 can (BP-12) [FIT-19] |
| How it is held | From below into the skin's opening until the flange top meets the four pilasters of the neck (3.5). The fan board is screwed to the posts; four pads of 3.2 mm silicone sponge between the board's rim and the pilasters' tops (z 28.6), squeezed to 2.0 (28 to 47 %), push the hat up against the pilasters with about 1.1 N (est.; hat, motor and wheel weigh 0.45 N). A bead of sealant round the flange's rim, laid from inside the neck, makes the joint airtight and holds it for good once cured |

**Hub cup M-FW03** (6061-T6, turned; Type II clear anodise, NO bead blasting; the Ø1.50 bore and the threads masked [FIT-04])

| Feature | Size |
|---|---|
| Floor | 1.2 thick, z 13.6 to 14.8, Ø30.0 outside; bore Ø1.50 H7 for the shaft stub (G1); 2 × M2 countersunk from below on the bell face's holes (5.0 apart, G1), countersinks Ø3.6 so that they do not cut into the bore [FIT-35]; a recess Ø9 × 0.3 in its top face if the bell face has a raised centre (G1); six Ø3 holes on a Ø18 circle let air through the motor |
| Wall | Ø28.0 inside, Ø30.0 outside, from the floor to z 23.3 |
| Flange | r 15.0 to 19.0, z 20.8 to 22.3; 3 × M2 tapped through on a Ø34 circle; top face square to the bore within 0.02 |
| Spigot | The top 1.0 of the wall, above the flange, enters the wheel's hub ring and the clamp ring |

**Wheel A, M-FW02** (MJF PA12, printed standing on its back plate)

| Feature | Size |
|---|---|
| Blades [V4] | 11, backward-curved, leading edge r 27.0, tip r 40.0, 25 degrees at the inlet and 40 degrees at the exit from the tangent, 1.2 thick, exit width 8.5 (z 14.6 to 23.1 at the tip). The wheel turns counter-clockwise seen from above |
| Back plate | z 23.1 to 24.1 (1.0), r 19.5 to 40.0 |
| Hub ring | r 15.3 to 19.5, z 22.3 to 23.3 (1.0), bore **Ø30.6 with three crush ribs** on the cup's spigot [FIT-16]; three Ø3.0 holes for the clamp ring's bosses |
| Clamp ring M-FW05 | Aluminium, r 15.3 to 19.3, z 23.3 to 24.3; three bosses Ø2.8 × 0.95 pass the hub ring's holes and bear on the cup flange, so the 3 × M2 × 4 countersunk screws clamp metal to metal and the nylon is squeezed only 0.05 [FIT-26]; threadlocker; the balance is re-checked after the first heat run |
| Shroud [V4] | 1.0 thick; lip r 29.6 to 30.6 at z 13.4 to 14.4; z 13.6 to 14.6 at the tip. The lip is 0.5 further out than V4's (r 29.1), a change of the V4 wheel: its inlet leakage gap grows by about a third (est.) |
| Balance rib | r 24.0 to 25.0, 1.5 high, on the underside of the back plate (z 21.6 to 23.1), with a tick every 15 degrees and a double tick at zero. Weights of foil tape are stuck to the back plate against its inner face, where the spin presses them on |
| Mass | 9.6 g (est.) |

**Wheel B, M-FW02b:** the same envelope, hub ring, shroud and balance rib; **13 blades with 60 degrees at the exit** (25 at the inlet, 1.2 thick). About 5 to 8 % more pressure (est.), about 3 % less speed for the same duty. It is the spare design in case wheel A needs more speed than the supply gives (4.5).

**Clearances.** Worst = every tolerance at its bad limit at once; likely = root sum of squares. The rule: no contact at the worst, 0.5 or more on the likely spread [FIT-05, FIT-13].

| Pair | Nominal | Stack: worst / likely | Left: worst / likely | Revision 2 |
|---|---|---|---|---|
| Shroud lip to the bellmouth (true least distance) | 1.05 | 1.00 / 0.52 | 0.05 / 0.53 | "1.94" was the horizontal distance; true 1.39 |
| Back plate to the hat flange | 1.40 | 0.80 / 0.41 | 0.60 / 0.99 | 1.00 |
| Back plate to the skin at the wheel's rim (crown) | 1.16 | 1.10 / 0.51 | 0.06 / 0.65 | 0.76 (not given) |
| Clamp ring to the hat flange (aluminium on aluminium) | 1.20 | 0.30 / 0.14 | 0.90 / 1.06 | - |
| Shroud underside to the deck top | 2.10 | 0.50 | 1.60 | 2.50 |
| Cup floor to the guard | 3.60 | 0.50 | 3.10 | 4.00 |
| Wheel tip to the column heads | 7.00 | 0.60 | 6.40 | 7.60 |
| Motor bell to the cup wall / to the hat pocket (first choice) | 1.0 / 0.8 | 0.2 | 0.8 / 0.6 | same |

The stacks: lip: halves on their sleeves 0.45, hat in its crush ribs 0.1, bellmouth and lip 0.15 each, wheel on its crush ribs 0.1, run-out 0.05. Back plate: seat 0.05, motor height 0.1, bearing play 0.05, cup 0.05, printed wheel 0.3, run-out of an 80 mm printed disc 0.25 (est.), and the printed skin 0.3. **A 0.5 mm feeler must pass between the back plate and the skin all round at r 40 at assembly (6.4 B4); if it does not, shim washers under the motor (or the -0.2 hat file) lower the wheel.**

**Balancing** (R6 section 8; routine in 5.11, steps in 6.5): the wheel is balanced in place, on its own motor, with the lower drum off and the drum top standing upside down in the guard ring M-X08. 1 g·mm of unbalance at 9,000 rpm is 0.89 N of shaking force. Target 0.2 g·mm or less, which is 8.3 mg at r 24.

### 3.5 The neck

Sketch: `fig/arch_neck.svg`. The neck is one printed part with the drum top (M-T01). It is nylon over its whole height: **no screw runs from the hat to the head**, because four M3 stainless screws 12 mm long would carry 27 mW/K, about twice the whole air gap in the neck (5.9).

| Feature | Size |
|---|---|
| Neck | Ø56.0 outside, bore Ø52.0, wall 2.0, z 27.0 to 37.0; **fillet R5 at its foot on the skin** (r 28 to 33: it carries the skin's load, 3.7) |
| Why 56 and not 50 | With a Ø50 neck (bore Ø46, board Ø44): the row of three terminals needs a corner radius of 24.3 against 21.5 allowed; the board's top has 560 mm² for the power stage against 700 needed; the sectors under the board are too short for the sockets; and the slot for the wires beside the pack inside the bore would be 1.25 wide, less than one supply wire (1.7) |
| Finger room | Under the head, round the neck: 10 high from r 35 to 40 (5 deep), 4 to 8 high under the collar; the four nut bosses, at the front and the back, hang to z 32.5 |
| Collar | At the neck's top: r 28.0 to 35.0, top at z 37.0; its underside is a shallow cone from z 33.0 at the neck to z 35.0 at its edge. Four bosses under it at (±16.0, ±26.5) (r 30.96), Ø9.0, merged into the neck's wall and trimmed flush with the collar's edge, down to z 32.5, each with a hexagonal pocket from below for a captive M3 nut (5.8 across flats, 2.9 deep, roof 1.6 thick to the collar's top; a 0.2 snap rim keeps the nut in) and a Ø3.5 hole |
| Pilasters in the bore [FIT-01] | 4, at **34, 163, 209.4 and 348.5 degrees**, each 16 degrees long: **r 24.2 to 26.0, z 27.0 to 28.6**. Their undersides stop the hat's flange (z 27.0); a pad of 3.2 mm silicone sponge on each top carries the fan board's rim. Two of them stand over the middle of a socket (J7, J4) and one over J6: the straight socket bodies stay 1.07 away in plan (0.57 after print and board float) |
| Key for the hat | 3.0 wide, 1.0 proud, on the skin's opening at 180 degrees, z 25.5 to 27.0 |
| Cable hole | 11 × 5 through the wall at the foot (z 27.0 to 32.0), centred 285.8 degrees; sealed round its cables after wiring |
| Fan board in the bore | Ø50.0 at **z 30.6 to 31.6**; 1.0 clear of the wall all round. Tallest parts on top 4.5 (to z 36.1): **0.8 under the foil on the head's floor** (0.25 at the worst, 0.46 likely) |
| Under the board's rim | 3.6 free (z 27.0 to 30.6) round the boss (Ø30): the four sockets (3.4), the thermostat (3.6 to 3.8 in its 0.6 seat, 0.4 to the board, held down by thermal paste and a piece of foil tape) and the slack of the cables |
| Heat shield | Bright aluminium foil tape on the **whole underside of the head's floor** (r 0 to 40; cut open over the kidney slots) [PWR-4, FIT-43]; the 1.0 aerogel disc above the floor; the two kidney slots closed with plugs of silicone sponge after wiring (3.6) |

### 3.6 The head

Sketches: `fig/arch_head_x.svg` (along the pack), `fig/arch_head_y.svg` (through the USB-C socket), `fig/arch_boards.svg`.

**Shell M-G01** (MJF PA12)

| Feature | Size |
|---|---|
| Outside | Ø80.0; bottom edge chamfer 1.0 × 45 degrees; z 37.0 to **52.8** (0.3 shadow gap under the ring) |
| Floor | 1.5 thick (z 37.0 to 38.5). A recess Ø54 × 0.5 deep in its top face over the neck leaves 1.0 over the bore (the recess depth is checked on arrival: 0.5 to 0.6; if shallower the aerogel disc is trimmed). Four bosses Ø8 at (±16.0, ±26.5), 3.0 tall from the floor's underside (to z 40.0), with Ø5.2 holes for the steel spacers |
| Fixing to the neck [FIT-18] | 4 × M3 × 8 socket cap screws from inside the head, each through a steel washer, a silicone washer (two layers of the 0.5 sheet, Ø8) and a spacer **Ø5 × 2.5 with shims** stacked to 0.05 under the measured boss, into the collar's nuts. The spacers stop the crush; the silicone keeps the floor clamped as the nylon warms. Reached with a 2.5 mm key through the two spaces beside the pack |
| Kidney slots | Two, in the floor inside the neck's bore, beside the pack: inner edge at **y ±21.25 over \|x\| < 6** and ±21.75 beyond, out to the bore's wall (**4.75 wide at the middle**), cut off at x ±14.0. A 6-circuit plug (10.0 × 3.6) passes flat: 4.26 at its ends, 3.96 printed 0.3 small [FIT-22]. **Back slot (+y): the two supply wires. Front slot (-y): the head cable** (and the test-probe cable when a test needs it). The larger plug goes through first |
| Wall | r 38.5 to 40.0, from the floor to z 52.8 |
| Pocket for the pack | 63.0 × 41.5, long side along x. Four rib pieces 1.0 thick and 10 long at y ±20.75 to ±21.75, x ±15 to ±25, and two end stops at x ±31.5 over **y ±10 to ±18** only (the pack's lead end, x +31 to +36 and y ±8, stays free [R7 5]), all from the floor to z 44.5 |
| Posts | Four pilasters on the wall at **(±24.7, ±24.7)** (r 34.93), **Ø7.6**, top at z 50.9; hole Ø2.4 × 9 deep; a slot for an **M2 nut** (4.3 across, 1.9 high) at z 47.0 to 48.9, open toward the middle of the D-space, with a 0.3 snap bump. Walls beside the nut 1.3 [FIT-25]. The posts stay 0.15 outside the pocket's edge |
| USB-C notch | In the wall at +y: **13.7** wide, from **z 45.2** to the wall's top; the top ring closes it. The socket's mouth is 0.5 inside the wall's inner face; a plug with an overmould up to 12.5 × 6.5 seats fully, 0.8 above the notch's bottom [FIT-40] |

**Layers on the floor** (not fixed; they lie under the pack)

| Part | Size |
|---|---|
| Foil tape (BP-31), on the floor's underside | Whole underside, r 0 to 40, cut open over the two kidney slots |
| Aerogel disc (BP-56) | Ø53 × 1.0, in the recess; cut with scissors |
| Silicone ring (BP-57) | 0.5 thick, r 27 to 37.5, with cut-outs for the slots, ribs, posts and screw bosses; cut with the spreader plate as the template |
| Spreader plate M-G05 | 5052, 0.5 thick, Ø75, with two windows (each is a kidney cut-out run together with the two Ø9 holes for the screw bosses beside it), four slots **2.2 × 11** for the rib pieces [FIT-41], two for the end stops, four notches for the posts. About 1,650 mm² of it lies on the outer floor. Polyimide tape (0.06) on its top face. It carries the pack's heat sideways to the outer floor and the wall |

**Packs in the pocket** (11.4 from the plate to the board's underside; 11.34 over the tape)

| Pack | L × W × T | Corner to the wall | Room to swell | Spacers (silicone sponge) |
|---|---|---|---|---|
| US Electronics USE-104060-3K (runtime, induction only) | 62.0 × 40.5 × 10.0 | 1.47 | 1.34 (13 %) | none |
| Jauch LP103450JH+PCM+PTC (first tests) | 54.0 × 34.5 × 10.5 (listed) | 6.46 | 0.84 (8 %) at the listed 10.5 | end block 8 mm, side strips 3 mm |
| YDL 804060 (alternate, R7) | 62.0 × 40.0 × 8.0 | 1.61 | 1.34 (17 %) | 2.0 mm sheet under it |
| 104050 (alternate, R7) | 54.0 × 40.5 × 10.2 | 4.75 | 1.14 (11 %) | end block 8 mm |

**Gate G2 for the packs [FIT-10]:** a pack is used only if it measures **10.34 mm or less** thick, so that it has 1.0 mm to swell [brief 10.3]. The Jauch pack's listed 10.5 would leave 0.84; if the delivered pack is over 10.34, the YDL 804060 (8.0 mm) is the heat-test pack. The two D-shaped spaces beside the pocket (16.75 deep, 63.5 long) hold everything that hangs under the board (5.2) and the slack of the cables.

**Top: board, top ring, button cap**

| Feature | Size |
|---|---|
| Head board M-E01 | Ø74.6 × 1.0, z 50.9 to 51.9, on the four posts; 1.2 clear of the wall. Three slots 3.4 wide, r 23.1 to 26.5, at 90, 210 and 330 degrees take the button cap's tabs (0.6 per side) |
| Top ring M-G02 (frosted polycarbonate; it is the light ring) [FIT-24] | r 24.3 to 40.0, **1.5 thick, z 53.1 to 54.6**; chamfer 0.8 on its outer top edge. It sits **only on its four bosses** (Ø7 × 1.2, down to the board's top at the posts), with a 0.3 shadow gap over the shell's wall top: one load path, no bending. Each boss has a 90 degree countersink for an M2 head; 1.5 of polycarbonate stays under the head |
| Screws | 4 × **M2 × 8 countersunk** through the ring's bosses and the board into the posts' M2 nuts. They clamp ring and board together onto the posts |
| LEDs | 18 on the board's top at r 36.1, **0.8 mm tall parts** (0.3 clear under the ring), in three groups of six at 12 degree pitch: left (150 to 210 degrees), front (240 to 300), right (330 to 30). Every LED is 15 degrees or more from a post. They shine up through the ring; the ring's edge glows too |
| Button cap M-G03 [FIT-08] | **Ø47.4 × 1.0** (z 53.4 to 54.4, 0.2 under the ring's top), 0.6 clear of the ring all round. It **rests on the switch**; **three tabs** (2.2 wide, at 90, 210 and 330 degrees) reach under the ring's inner edge to r 25.9, with **0.5 free** under the ring (0.05 to 0.95 at the tolerances: the ring never holds the switch down; the cap may rattle up to 0.95 only when the lid is upside down). The tabs hang into the board's three slots (tab bottom z 51.6; fully pressed at the worst 50.85, 0.05 below the board's underside and still 1.3 above a new pack). No feet, no pockets |
| Button | Switch TS-1187A class (1.5 tall, 1.57 N; travel 0.15 to 0.25, UNCONFIRMED) at the board's centre. A press anywhere on the cap reaches it: an off-centre press tilts the cap about the opposite tab, which pushes the switch harder. A 10 N press goes through the switch into the board and bends it 0.23 to 0.39 mm (est.), which leaves 0.95 over a new USE pack and 0.45 over a 10.5 mm Jauch pack. The switch's static load rating is UNCONFIRMED (9.2 U-11) |
| Parts on the board's top | 1.1 at most under the ring (0.1 clear), 1.1 at most under the cap when pressed; taller parts (SOT-23 at 1.45, 1206 capacitors) go underneath [FIT-31] |
| BOOT and RESET | Not switches any more: two pad pairs on the underside in the back D-zone (BOOT: GPIO9 to ground; RESET: EN to ground), shorted with tweezers for recovery with the board lifted on its cables. Normal flashing over USB needs neither [R8 3.5] |
| Opening the head | Four screws: ring off; the cap lifts out. Lift the board on its cables (62 and 74 mm of slack). Unplug and lift the pack. The plate, the silicone ring and the disc lie loose. Four more screws: the shell comes off the neck, the plugs pass the slots |

**Materials of the top.** The ring is polycarbonate because it is the light ring, must not be acrylic [brief 10.7] and stays stiff to 125 C or more. The cap is nylon. No metal in the top: on gas a metal cap would be the hottest thing the cook touches, and the module's antenna is under the ring at the -y edge.

### 3.7 The load path when the lid is lifted by its head

**One load case [brief 10.8 item 2]:** the lower lid (up to 1.40 kg with 4.0 mm glass) hanging from the drum when the lid is lifted by the head, with a shock factor of 3 and nylon at 130 C: **45 N on the hooks**; the elements above them also carry the drum, hat, motor, wheel and fan board (0.15 kg at the same factor): 49 N. Nylon at 130 C is taken at a yield stress of 10 MPa (est.; MJF PA12 has 48 MPa at 23 C [R1]). Required: a factor of 1.5 on that yield, which is 4.5 on the static weight.

| Element | Stress (MPa) | Factor |
|---|---|---|
| Collar: bearing under each captive nut | 0.72 | 13.9 |
| Collar: shear of the 1.6 roof round each nut | 0.41 | 24.7 |
| Neck wall in tension | 0.15 | 68.7 |
| Neck wall in bending, lid carried on edge (49 N at 90 mm) | 1.01 | 9.9 |
| Head floor 1.5 between the wall and each floor screw (est.) | 6.18 | **1.6** |
| Top skin 1.5 as a ring plate between the neck (**R5** fillet) and the cap band | 6.43 | **1.55** |
| Cap band as a ring on four columns, longest span 100 degrees | 5.32 | 1.9 |
| Column head: bearing under each captive nut | 0.66 | 15.2 |
| Bayonet hook foot 1.0 × 22.6, three hooks, load 1.6 from the leg | 6.37 | **1.6** |
| Bayonet hook leg 1.5 × 5.9 in tension | 1.69 | 5.9 |

Every element passes; the skin, the head floor and the hook feet are the weak links. Each printed drum is pull-tested at 45 N on arrival (6.2). The hooks are nylon on the lid's anodised aluminium lugs [lid]; **their wear is checked** after every 20 fittings and after each gas run: a white mark or a step over 0.2 mm on a hook foot means reprint [brief 10.8].

### 3.8 Wires and cables between the head and the neck

| Link | From | Route | To | Path | Length | Slack |
|---|---|---|---|---|---|---|
| Supply, 2 × 22 AWG silicone wire, red and black, stripped 8 mm at each end | E1-J3 (two-pole push-in terminal under the head board, back D-space; its wire entries face the middle, x 0) | Down the back kidney slot | E2-J2 (middle push-in terminal on the fan board), along the corridor on the board's top | 66 (96 with the board held beside the head) | **140**, cut by you | 44 [FIT-29] |
| Head cable, 6 wires (5.5) | E1-J5 (socket under the head board, front D-space) | Down the front kidney slot, past the board's edge in notch N2 | E2-J4 under the fan board | 38 | 100 | 62 |
| Test-probe cable, 2 wires (tests only) | An M-E04 in the dummy pack, or taped anywhere | Front kidney slot, notch N2; or out through the cable hole in the neck's foot | E2-J7 under the fan board | - | 300 | coiled in the back D-space with a tape tab; **not fitted in a normal build** [FIT-29] |
| Pack | Pack's plug (USE) or two bare wires (Jauch) | In the head; the USE pack's 153 mm leads fold in the front D-space (about 118 mm of slack) | E1-J1 (JST PH socket) or E1-J2 (two-pole push-in terminal) | - | as bought | - |

The slack of the head cable and the supply wires folds into the front and back D-spaces. After wiring, each kidney slot is closed round its wires with a plug cut from silicone sponge, so that the neck's hot air does not rise into the head.

### 3.9 The joint to the lower lid (brief 10.8 item 2, number for number)

These numbers are binding for both definitions and for the CAD job. The lower lid's side is `P1_r2_lid_group.md` section 10 (revision 3) and its numbers file; the script reads the lid's tolerance and masses from that file.

| Item | Brief 10.8 item 2 | Upper lid (this document) | Lower lid, section 10 (rev. 3) |
|---|---|---|---|
| Hub top | z 3.7 | Seat ribs to z 4.2 (0.5 above) | z 3.7, flat, r 35.45 to 47.0 |
| Drum lugs | z 3.0 to 4.2, r 47.5 to 55.5, at 90, 205, 330 | Hook feet r 52.0 to 57.5, z 2.0 to 3.0 (on the lugs' undersides); teeth r 55.8 | same; hub flange z 0.27 at r 54, 1.23 at r 51 |
| Chimney top, outer r | z 8.25, r 35.25 | Guard underside z 9.5: 1.25 above (0.55 with 2.8 mm glass while turning) | same |
| Well rim | r 35.45 to 36.6 | Seal on it (below) | same |
| Inlet guard | z 9.5 to 10.0, never lower | z 9.5 to 10.0 | same |
| Drum foot | z 0.30 | 0.30 (D-18) | same; shadow gap 19.5 cm2 |
| Magnets | r 32.1, top face z 7.45 (3.0 mm glass), at 270, 30, 150; pockets from below, closed roof | Hall board over the 270 degree magnet | 3 × N42SH Ø3.18 × 1.59, roof 0.8 |
| **Hall element** | r 32.1, z 11.5 or lower; field 1.4 × the highest operate point with 4.2 mm glass, hot | **r 32.1, z 11.0**. Field with 4.2 mm glass at 125 C, every tolerance of both lids at its worst (5.90 mm, 2.1 off axis): **5.9 mT = 1.47 × the 4.0 mT highest operate point** (likely: 7.5 mT, 1.9 ×). Lower lid alone: 8.9 mT. Cold, nominal, 3.0 mm glass: 27.8 mT | 7.2 mT (1.8 ×) for its own tolerances at z 11.5 |
| Fresh-air seal | Sleeve foot and sponge ring cover r 35.5 to 37.0; squeeze stated; smoke check | Sponge r 35.5 to 37.0 (rigid foot r 35.8 to 37.0); 20 to 40 % with the sheet chosen at assembly; smoke check in 6.5 | "squeeze stated by the upper lid" |
| Guard holes | 2.5 or smaller over r 29 to 35 | Ø2.4 on 3.0 over r 29 to 35 | same |
| Turn directions | Drum clockwise from above to lock (30 degrees); cartridge clockwise as the cook looks into the upturned lid (20 degrees); arrow and LOCK on the drum top and the cartridge | As drawn: clockwise, 30 degrees; arrow and LOCK raised on the drum top beside the hook at 90 degrees | Cartridge marks on the lower lid; nut locked by a dog-point screw |
| Drum bayonet | Turns free with 0.5 N m or less | About 0.34 N m (est.); guide: "if the drum does not turn, hold the basket" | Hub held by its tube ring, 1 to 3 N m |
| Hooks' load case | 1.40 kg, shock 3, nylon at 130 C, 45 N; nylon on anodised aluminium | 45 N, factors 1.55 to 1.6 on 10 MPa (3.7); wear check | same |
| Light ring | Blinks once when the cartridge sensor closes | Firmware 5.11 item 15 | same |
| Intake probe | Probe board M-E04 under the deck | M-E04 in rails under the deck (3.3) | nothing for it in the lower lid |
| Carbon top | - | Guard to carbon 3.75 | z 5.75 |
| Head top used by the lower lid | (brief 10.9: 127.6) | 127.6 | 54.6 in its numbers file |

**What still disagrees.** Nothing in the joint. Two items outside the joint are recorded for the lead and the purchase list: (1) both definitions use the numbers BP-50 and BP-51 for different parts (2.1); (2) the lower lid's own record (its 14.3) says its full-ring nozzle spring could not meet the 40 N push and uses six pads; that does not touch the upper lid.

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

The drum and the wheel add nothing: they are CAD V4's (3.2). The hub cup is 1 mm slimmer than V4's, so the wheel's eye is 7 % larger. The seam is 5 % wider than V4's and the guard's open area 2 % smaller; together they change the system pressure by well under 1 Pa at Medium (est.), which is left out.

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
| Voltage that needs: first choice | 7.9 V on realistic assumptions, 8.3 V with 5 % in hand, **9.02 V on the cautious ones** | 9.0 V gives 29.9 % instead of 30 % in that one corner; 27 % if the converter's reference is 2 % low (accepted) |
| Voltage that needs: second source | 6.2 V realistic, 7.0 V cautious | |
| Battery current limit | **2.0 A**, held by the firmware through the driver's speed command (the pack plug's rating [brief 10.7]); the estimate is calibrated on the bench and held at 1.85 A (5.11 item 4) | Hardware behind it: the step-up's switch-current limit at about 3 A peak and the electronic fuse at about 0.92 A on the 9 V side (about 3.1 A at the battery at 3.7 V) |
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

**Low and Medium are met in full at every cell voltage. High is 5 to 12 % short of 6.0 L/s with a clean filter and 13 to 20 % short with a loaded one.** The brief expected "a few per cent" [10.7]; the difference is the pack's own resistance and its thin leads. The limit also sets the heat in the head (5.7). Decision D-4 (accepted): 2.0 A, and 1.6 A while the cell is above 50 C.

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
| The MCF8316A's set-up for a 7 pole-pair motor at 500 to 1,400 Hz is known from open designs and TI's documents only [R10] | All its settings are written from the firmware at every power-up, at standstill, and read back (R10's register set); they can be changed on the bench; start-up has a retry | **Pads on the fan board for a bought model-shop speed controller** (three motor pads, supply, speed signal; 5.3): it drives the same motor from the same 9 V if the chip cannot be made to work |
| Noise: the columns are 7.0 mm from the wheel's tip, CAD V4 kept 12 | Unequal column angles; nothing else in the blade's exit band but the service channel and the exhaust probe at the same radius | Wheel B (13 blades) as a second tone; the column heads can be filed slimmer |
| Balance of a printed wheel on a 1.5 mm shaft stub | Balanced in place with the head's accelerometer (5.11, 6.5); a guard ring for the bench | Foil tape, a milligram scale, M-X08 |

---

## 5. Electronics

Four board designs, all made and assembled by JLCPCB. The board job starts from the earlier schematics in `proto/pcb/` (head board, power board, Hall board: each has a design note with its calculations) and changes what this section lists. Every LCSC number is UNCONFIRMED until it is opened on jlcpcb.com/parts on the day of the order (gate G4). Sketch of all faces: `fig/arch_boards.svg`.

**Rules for every board [brief 10.8 item 4]:** every symbol and footprint that is not from the installed KiCad library is checked against two independent sources, pad by pad, and the check is a table in the board's review file; the placement preview at the order is checked for the pin-1 mark of every chip. **The motor driver's first-revision footprint (`pwr.pretty/PWR_TI_RGF0040_...`) is mis-numbered and must not be reused** [R10 2.3]. The ESP32-C3-MINI-1 symbol and footprint come from Espressif's own KiCad library.

### 5.1 Block diagram

```
                       GRIP HEAD                                  NECK (on the motor's hat)                 DRUM
 USB-C --- charger with power path ---+--- VSYS (charger TS on its own thermistor TH1 at the pack)
 (5 V)     BQ24075                    |
                                      +--- 3.3 V converter --- controller ESP32-C3-MINI-1 --- light ring and buzzer (LED driver)
 pack --- fuse in each pack branch ---+    reverse-polarity    |        |                    button, accelerometer
 (PH plug or 2 wires)                 |    transistor          |        |
                                      +--- fan supply switch --|--------|--- 2 supply wires --- step-up to 9.0 V
                                           (three vetoes)      |        |                          |
                                                               |        |                       fuse chip (EN held off by the Hall), current monitor
                               3.3 V switched, I2C (isolated), |        |                          |
                               speed PWM, FG + nFAULT        --+--------+--- 6-wire cable        fire thermostat on the hat (130 C)
                                                                             |                     |
                                                                             |                  motor driver MCF8316A --- 3 leads --- motor
                                                                             |                     ^ DRVOFF held high unless the cartridge is in
                                                              two converters for the sensors       |
                                                              (fan board, exhaust, intake, deck, <-- 5-wire cable --- Hall board M-E03 (Hall switch,
                                                               test probe, supply checks)    <-- 2-wire cable        deck sensor) <-- intake probe M-E04
                                                                                                 --- exhaust probe M-E04
```

### 5.2 Head board M-E01

| Item | Value |
|---|---|
| Outline | Round, Ø74.6; four holes Ø2.4 at (±24.7, ±24.7) for the M2 screws that also hold the top ring; three slots 3.4 wide, r 23.1 to 26.5, at 90, 210 and 330 degrees for the button cap's tabs |
| Build | 4 layers, 1.0 mm, FR-4 TG155, 1 oz outer copper, ENIG, black mask; JLCPCB Standard assembly on both sides |
| Position | z 50.9 to 51.9, on four posts; top face under the top ring and the button cap, underside over the pack |
| Top face | Parts 1.5 at most at the switch, **1.1 at most elsewhere** (0.8 LEDs; under the ring 0.1 clear; under the cap 0.15 clear when pressed); a keep-out ring r 23.1 to 26.5 at the three tab slots. Parts over 1.1 (SOT-23 at 1.45, 1206 capacitors) go underneath in a D-zone [FIT-31] |
| Underside, over the pack (\|y\| under 21.9) | No parts except the cell sensor RT2 and the charger's thermistor TH1 at (18, ±2) |
| Underside, the two D-zones | Parts up to 9; everything tall |
| No through-hole part whose pins stand more than 2.0 above the top face [brief 10.7] | The USB-C socket's pegs are the only through-hole part; they end flush with the top face [R8 3.4]. (The bench-mode header JP1 is deleted [PWR-1].) |

**Fixed positions** (x, y in mm from the board's centre; +y is the back)

| Ref | Part | Face | Position | LCSC |
|---|---|---|---|---|
| U1 | ESP32-C3-MINI-1-H4X (105 C, 4 MB), 13.2 × 16.6 × 2.4; **symbol and footprint from Espressif's KiCad library** | under | x -6.0 to 10.6, y -35.1 to -21.9; **antenna at its -x end**. No copper on any layer and no parts in the module maker's antenna keep-out | C41349510 (equal: -H4, C2934569) |
| J1 | JST S2B-PH-SM4-TB, pack plug (USE pack) | under | x 11.1 to 19.0, y -29.8 to -22.2; plug enters from -y (5.7 to the wall on the socket's centre line) | C295747 |
| J2 | WAGO 2060-452/998-404, two poles: the pack's two bare wires (Jauch) | under | x -18.6 to -5.5, y 22.2 to 30.1; wire entries at x -5.5, facing the middle | C2765055 |
| J3 | WAGO 2060-452/998-404, two poles: supply to the fan board | under | x 5.5 to 18.6, y 22.2 to 30.1; wire entries at x 5.5, facing the middle | C2765055 |
| J4 | GCT USB4105-GF-A, USB-C, 16 pins | under | x ±4.5, y 30.2 to 38.0: the mouth overhangs the board's edge and stops 0.5 inside the shell's wall | C3020560 |
| J5 | Molex PicoBlade 53261-0671, 6 circuits, side entry: head cable | under | **provisional:** x -13.0 to -8.8, y -34.4 to -21.9, plug enters from -x. It lies 2.2 mm inside the antenna keep-out of revision 2 [FIT-32]: the board job places it against Espressif's keep-out drawing before the order (8.1); the check script reports this as open | JLC parts sourcing |
| BZ1 | SMD buzzer, 5 × 5 × 2 class, rated 85 C or more (part chosen at G4, UNCONFIRMED) [brief 10.8] | under | x 5.0 to 10.0, y 30.4 to 35.4; driven by a small N-MOSFET from LED-driver port P1_4; it sounds through the USB-C notch | G4 |
| SW1 | TS-1187A-B-A-B, user button | top | (0, 0) | C318884 |
| TP_BOOT, TP_EN | Pad pairs 1.5 × 1.5 (GPIO9 / EN to ground), for recovery with tweezers | under | back D-zone, beside JP1's former place | - |
| D1 to D18 | 0603 LEDs **0.8 mm tall** at r 36.1: three groups centred at 180 (left), 270 (front) and 0 degrees (right); in each group, from its clockwise end: white -30, amber -18, white -6, white +6, red +18, white +30 degrees | top | 12 white, 3 amber, 3 red | C2290, C72038, C2286 (heights UNCONFIRMED [R8 3.6]) |
| RT1 | Board sensor (10 kΩ NTC, 0402) | top | beside the charger | below |
| RT2 | Cell sensor (10 kΩ NTC, 0402) | under | (18, -2); one 6 × 6 piece of the 0.5 thermal pad on it, **not touching the pack** (0.55 free over a new USE pack, 0.05 over a 10.5 mm Jauch pack): it reads the air over the pack [FIT-11, R7 5] | below |
| TH1 (new) | Charger temperature sensor (10 kΩ NTC, B 3950, 0402), wired to the charger's TS pin only [PWR-2] | under | (18, +2), with its own 6 × 6 pad, as RT2 | below |
| U6 | LIS2DH12TR accelerometer | top | within r 15 to 30, x axis along the board's x | C110926 |

The pack's wires and the supply wires all come up through the 11 mm gap between J2 and J3 and turn into the entries. Collar screws are below the board at (±16, ±26.5); they are driven before the board goes in.

**Circuit blocks.** Kept from the earlier head-board design note unless a change is listed.

| Block | Parts | Change for revision 2.1 |
|---|---|---|
| Controller | U1 | MINI-1-H4X from Espressif's library (brief 10.8). Pin map 5.6 |
| USB-C, protection, charger | J4, USBLC6-2SC6 (C7519), BQ24075RGTR (C15464) | **Charger TS on its own thermistor TH1** at the pack, not shared with RT1: a shared 10 kΩ pull-up would move its window to about 23 to 95 C [PWR-2]. Charge current 0.89 A on a wall charger, about 0.41 A on the USB 500 mA limit (the head-board design's ISET) [PWR-24]; input 0.5 A until no data host is seen, then 1.29 A |
| Pack input | J1 and J2, **each with its own 5 A fuse** (1206, C57525) before they join; reverse-polarity N-MOSFET in the common negative lead (CSD17581Q3A, C2866708) | Two packs plugged at once (one reversed) blow the fuses instead of shorting each other [PWR-26]. Silkscreen "ONE PACK ONLY" |
| 3.3 V | TPS63001DRCR (C28060) with a 2.2 µH inductor 3 mm tall, on the underside in a D-zone | None |
| Fan supply switch | P-MOSFET CSD25402Q3A (C111356) from the battery rail to J3, soft start 0.8 ms; driven by FAN_EN | Output goes to J3 (two wires), not to a cable |
| FAN_EN vetoes (hardware) | USB present (VBUS turns a transistor on); switched 3.3 V off; controller not running (pull-downs) | The USB veto is now permanent: **the fan never runs on USB power** (JP1 deleted). Bench work and gas tests feed the pack terminal E1-J2 from the bench supply [PWR-1] |
| Switched 3.3 V and bus isolator | AO3401A switch driven by the LED driver's port P1_3; two 2N7002 between the controller's bus and the cable's bus, gates on the switched rail; 4.7 kΩ pull-ups on both sides | None: this keeps an unpowered fan board from holding the head's bus [brief 10.7] |
| Light ring and buzzer | AW9523BTQR (C148077, address 0x58), nine LED ports: white, amber and red for each of the three groups; P1_4 drives the buzzer | Buzzer added [brief 10.8] |
| Accelerometer | U6 on the controller's side of the bus, address 0x19 (SA0 high), INT1 to GPIO20 | New |
| Sensors | RT1 (board) and RT2 (cell), each with 10 kΩ 0.1 % to 3.3 V and 100 nF, to GPIO0 and GPIO1; TH1 to the charger's TS only | TH1 added |
| Test pads, top face, Ø1.5, under the top ring between r 27 and r 33 | VBUS, VSYS, VBAT, GND (two), +3V3, +3V3_SW, VBAT_SW, FAN_EN, SDA, SCL, SPEED, FG, EN, GPIO9 | Reachable with the top ring off |

### 5.3 Fan board M-E02 (new design)

| Item | Value |
|---|---|
| Outline | Round, Ø50.0; one slot **9.0 × 5.2** (revision 2: 7.5) for the motor's leads and the thermostat's leads (x 8.0 to 17.0, y -2.4 to 2.8); one edge notch N2 7.0 × 1.5 at 235 degrees (head cable; the test-probe cable when fitted); three holes Ø3.4 at r 21.0, at 15, 135 and 255 degrees, plated and tied to ground. **Notch N1 is deleted** [FIT-20] |
| Build | 4 layers, 1.0 mm, FR-4 TG170, 1 oz outer copper, ENIG; JLCPCB Standard assembly on both sides. Capacitors X7R or better; every part rated 105 C or more, the connectors included |
| Position | **z 30.6 to 31.6** in the neck. Underside on the hat: a ground copper area from r 4 to r 14.5 without solder mask lies on the 0.5 thermal pad on the boss (squeezed to 0.35); thermal vias under the driver, the converter and the inductor |
| Top face | Parts 4.5 at most (the terminals); 0.8 remains to the foil on the head's floor |
| Underside | Parts only on the ring from r 15.5 to r 24.3, 3.4 at most (the sockets) |

**Top face: fixed features and zones** (mm from the board's centre; the board job places the parts inside the zones)

| Feature | x | y | Tallest part |
|---|---|---|---|
| J3 thermostat (WAGO 2060-453/998-404, C2765056; poles 1 and 3 used) | -17.85 to -5.95 | -16.5 to -3.4 | 4.5 |
| J2 supply from the head (same part; pole 1 +, pole 3 -) | -5.95 to 5.95 | -16.5 to -3.4 | 4.5 |
| J1 motor U, V, W (same part) | 5.95 to 17.85 | -16.5 to -3.4 | 4.5 |
| Wiring lane: the wire entries of all three terminals face it; the thermostat leads run along it from the slot to J3 | -24 to 24 | -3.4 to 3.6 | 1.0 |
| Slot for the motor and thermostat leads | 8.0 to 17.0 | -2.4 to 2.8 | - |
| Corridor for the two supply wires (they come down the back kidney slot) | -2.5 to 2.5 | 3.6 to 22.0 | 1.2 |
| Z1 motor driver with its capacitors (1206 parts 1.8) | -11.5 to -3.0 | 4.6 to 12.0 | 2.0 |
| Z2 step-up: inductor (7.0 × 6.6 × 3.0) | 3.0 to 10.0 | 4.6 to 11.6 | 4.0 |
| Z2 step-up: converter chip, feedback, capacitors | 3.0 to 13.0 | 12.6 to 17.0 | 2.0 |
| Z3 fuse chip, current monitor and shunt, the two converters for the sensors, bus isolator, Hall inverter | -10.5 to -3.0 | 13.0 to 19.5 | 2.0 |
| Z4 pads for a model-shop speed controller; test pads | 13.5 to 18.5 | 9.5 to 15.0 | 0.1 |
| Three screw heads with washers Ø7 | at r 21.0, 15 / 135 / 255 degrees | | 2.2 |
| Fan-board sensor RT1 (10 kΩ NTC, 0402) | in the corridor at (0, 8), on a copper island stitched by vias to the underside's pad area | | 0.5 |

**Underside ring** (degrees counter-clockwise from +x, seen from above; the sockets are side-entry, straight bodies 4.2 deep, centred on r 20.8, their mouths facing along the rim)

| Feature | From | To | Sector |
|---|---|---|---|
| Thermostat on the hat's flange (not on the board): can 20 × 7.4 centred r 19.5; its leads leave the 44 degree end, pass between the boss and the 15 degree post (2.75 wide), rise through the lead slot's outer end (r 15.5 to 17.0) and run along the wiring lane to J3 | 44 | 106 | A (27 to 123) |
| J7 test probe, PicoBlade 53261-0271; plug enters from the 190 degree side | 152.5 | 173.6 | B (147 to 243) |
| J4 head cable, 53261-0671; plug enters from the 243 degree side, under notch N2 | 192.0 | 226.8 | B |
| J5 drum cable, 53261-0571; plug enters from the 270 degree side, beside the cable hole in the neck's foot | 286.6 | 318.0 | C (267 to 363) |
| J6 exhaust probe, 53261-0271; plug enters from the 321 degree side | 337.9 | 359.0 | C |

Each socket has 6.0 mm free in front of its mouth for the plug and the bend of its wires. The neck's four pilasters (34, 163, 209.4, 348.5 degrees, r 24.2 to 26.0) stay 1.07 mm in plan from the sockets' straight outer faces [FIT-01].

**The motor driver U1 (MCF8316A1VRGFR exactly) [brief 10.8 item 4, R10 sections 2 and 3]**

| Item | What the board job builds |
|---|---|
| Footprint | New, in TI's orientation (5 mm across x, 7 mm along y), **pin 1 at the start of a 12-pad long side: pins 1 to 12 on one long side, 13 to 20 on a short side, 21 to 32 on the other long side, 33 to 40 on the other short side**. Lands 0.6 × 0.25 at 0.5 pitch, land-centre rows 4.8 apart across the 5 mm width and 6.8 apart along the 7 mm length; thermal land 5.7 × 3.7 with **16 vias of 0.2 mm, plugged or tented**; **12 paste windows** 1.05 × 1.15 on a 1.25 × 1.35 grid (0.125 mm stencil); mask 0.07 larger than each land [R10 2.3]. The pad-by-pad table against two sources (TI's land drawing RGF0040E and one library footprint) goes in the board's review file |
| Left long side, pins 1 to 12 | 1 DVDD: 1 µF X7R to pin 2. 3 FB_BK: buck output, 22 µF 10 V X7R to pin 4. **5 SW_BK: 22 Ω 1 %, size 1206, to pin 3** (TI's evaluation-board fitting; factory buck setting 5.0 V, 0.6 A, left as delivered; about 0.11 W, est.), with an unfitted 47 µH footprint in parallel. 6-7 CPL-CPH: 47 nF X7R 50 V. 8 CP: 1 µF X7R 25 V to VM. 9-11 VM: 100 nF 50 V at the pins + 3 × 10 µF 25 V X7R 1206. 12 PGND |
| Short side, pins 13 to 20 | 13-14 OUTA (motor U), 15 PGND, 16-17 OUTB (V), 18 PGND, 19-20 OUTC (W): wide copper to J1 |
| Right long side, pins 21 to 32 | 21 DRVOFF: 10 kΩ to AVDD, pulled low through 1 kΩ by the Hall output (below). **22 to 25: open.** 26 AGND. 27 AVDD: 1 µF X7R 10 V; feeds only the pull-ups and the isolator gates. 28 SPEED/WAKE: from cable pin 5 through 10 kΩ, 100 kΩ to ground on the board (no cable, no wake). 29 FG: open drain, **10 kΩ to +3V3_SW** (a real pull-up), to cable pin 6. 30 SDA, 31 SCL: through the isolator, 4.7 kΩ to AVDD on the chip side. 32 EXT_WD: ground |
| Short side, pins 33 to 40 | 33 EXT_CLK: ground. **34 DIR: 10 kΩ to AVDD.** **35 BRAKE: 10 kΩ to ground.** **36, 37, 39: open, never grounded.** 38 SOX: test pad. **40 nFAULT: open drain, joined to FG**, with no pull-up of its own (both open drain on one wire, one 10 kΩ pull-up to +3V3_SW: a driver fault holds the line low, a stall leaves it high [R10 4.7]; with the driver unpowered the line may read low, and the firmware reads it only with the driver powered); test pad |
| Pad 41 | Ground, soldered, the 16 vias |
| Grounds | One ground net; pad and pins 2, 4, 26 tied at the chip; pins 12, 15, 18 with their own vias; the VM capacitors returned next to pin 12 [R10 3.4] |

**Other parts**

| Ref | Part | LCSC | Use and setting |
|---|---|---|---|
| U2 | TI **TPS61088QRHLRQ1** step-up converter (automotive, junction 150 C) [PWR-8]; second choice the commercial TPS61088RHLR (C87357) | C1850341 | 3.0 to 4.4 V in, **9.0 V out**: feedback 200 kΩ / 30.9 kΩ (8.997 V; 8.82 V if the reference is 2 % low, which leaves 27 % of the 30 % headroom in the cautious corner [PWR-19]); **switch-current limit set to about 3 A peak** (resistor from the data sheet's formula, UNCONFIRMED) so that a firmware fault cannot draw 4 to 5 A through the 2 A plug [PWR-5] |
| L1 | Sunlord MWSA0603S-3R3MT, 3.3 µH, 7.0 × 6.6 × 3.0 | C408446 | Step-up inductor |
| U3 | TI TPS259621DDAR electronic fuse | C2155774 | In the 9 V line: limit about 0.92 A, over-voltage clamp, retry. **Its EN pin is pulled low by an N-MOSFET (2N7002) whose gate is the Hall output**, so a missing cartridge also removes the 9 V from the fall-back pads [PWR-9] |
| U4, R1 | TI INA219AIDCNR + shunt 20 mΩ 1 % 1206 | C87469 | Volts, amps and watts of the 9 V line after the fuse chip. Address 0x40 |
| U5 | TI ADS1115IDGSR, address 0x48 | C37593 | Inputs: exhaust (J6), intake (J5 pin 4), deck (J5 pin 5), test probe (J7). Each sensor has 3.3 kΩ 0.1 % to +3V3_SW and 100 nF |
| U6 | TI ADS1115IDGSR, address 0x49 | C37593 | Inputs: fan-board sensor RT1; the Hall switch's level; VM through 100 kΩ / 33 kΩ (shows an open thermostat); +3V3_SW through 10 kΩ / 10 kΩ (the reference) |
| Q1, Q2 | 2N7002 pair | C8545 | Bus isolator for U1 alone: gates on U1's AVDD, 4.7 kΩ pull-ups on U1's side to AVDD. U1 has no supply when the thermostat is open or the fan is off; the other chips stay on the bus |
| RT1 and all sensors on M-E03 and M-E04 | NTC 10 kΩ, B about 3380, 0402, **rated 150 C** (Murata NCU15XH103 class) | UNCONFIRMED; second choice the 125 C NCP15XH103F03RC | |
| J1 to J3 | WAGO 2060-453/998-404, 105 C, 24 to 18 AWG, 9 A | C2765056 | Second source DORABO DB2062-4.0-3P (C7435486) only with the lead's waiver. Stranded wire: the push button is pressed with a 2 mm screwdriver while the wire goes in [R8 3.1] |
| J4 to J7 | Molex PicoBlade 53261 side-entry headers, 105 C | JLC parts sourcing | If they cannot be had: JST SH with the lead's waiver and other cables [brief 10.7] |
| Pads P1 to P6, 2 × 3 mm | - | - | Motor U, V, W; 9 V after the fuse chip and the thermostat; ground; the speed signal. For a bought model-shop speed controller if U1 cannot be made to drive the motor. **Six solder joints: the fall-back, not part of the normal build** (D-22). The 9 V on these pads is cut by the Hall veto through U3 |
| Test pads Ø1.5 | - | - | VBAT_SW, +9V, 9V after the fuse chip, VM, GND (two), +3V3_SW, AVDD, SDA, SCL, FG, SPEED, DRVOFF, nFAULT, SOX, U3 EN |

**The hardware interlock, two paths.** The Hall switch's output (push-pull, low when a cartridge magnet is under it) goes (1) through 1 kΩ straight to the driver's DRVOFF pin, with 10 kΩ from DRVOFF up to the driver's own 3.3 V, and (2) to the gate of the N-MOSFET that pulls the fuse chip's EN low, with 10 kΩ from that gate up to +3V3_SW. Cartridge in: DRVOFF low and EN released, the driver may run. Cartridge out or turned 20 degrees, the Hall board unplugged, or its cable broken: DRVOFF high and the 9 V off, whatever the firmware says. No programmable part is in either path. If the switched 3.3 V is off, the Hall switch is unpowered; the head board's veto "switched 3.3 V off" then keeps the fan supply off.

**The supply path on the fan board:** J2 (from the head) to the step-up converter, 9.0 V, fuse chip U3, shunt R1, J3 pole 1, out to the thermostat on the hat, back on J3 pole 3, bulk capacitors, VM of the driver. An open thermostat takes the driver's supply away; the measuring chips stay alive and report it.

### 5.4 The small boards

| Board | Outline | Build | Parts (all on one face) | Connector |
|---|---|---|---|---|
| **M-E03 Hall board** | 26.0 × 12.0, corners R1; frame: x from its inner end (r 30.5), y across (+y with the swirl) | 2 layers, 0.8 mm, TG155, ENIG; Economic assembly; **all vias tented or plugged** | U1 TMAG5231C1DQDMRR Hall switch (C5220594) at **x 1.6** (r 32.1), y 0; C1 100 nF beside it; RT1 deck sensor at x 9.5, y 0; nothing over 0.5 tall inboard of x 9.5 | J1 PicoBlade 53261-0571 at x 12.5 to 23.9, y 1.8 to 6.0, mouth at the +y edge. J2 53261-0271 at x 12.5 to 20.15, y -6.0 to -1.8, mouth at the -y edge |
| **M-E04 probe board** | Body 12.0 × 8.0 with a neck 2.0 wide × 10.0 long from the middle of one short side (22.0 long in all) | 2 layers, 0.8 mm, TG155, ENIG; Economic assembly | RT1 sensor at the neck's tip. On the neck: no copper but two tracks 0.10 to 0.13 wide, one on each face | J1 PicoBlade 53261-0271 across the body's free end, mouth at the edge |

The Hall board's design note (`proto/pcb/hall_board/DESIGN.md`) stays valid for the switch, with the new outline and connectors. **Field margin (brief 10.8):** with the element at z 11.0 and the lid's field model, 27.8 mT cold on the axis with 3.0 mm glass; **5.9 mT = 1.47 × the 4.0 mT highest operate point with 4.2 mm glass at 125 C and every tolerance of both lids at its worst** (required 1.4 ×); 7.5 mT (1.9 ×) on the likely spread (3.9). With the cartridge unlocked (magnet 11.1 away along the rim) the field is under about 1 mT (est.) against a release point of about 1.0 mT (UNCONFIRMED, U-9).

Five M-E04 are assembled: exhaust, intake, the dummy pack, two spares. Five M-E03 are assembled (JLC's minimum); one is fitted, one is the bench board of 6.5.

### 5.5 Connectors, cables and pin-outs

| Link | On the head board | On the fan board | Cable or wire | Pins |
|---|---|---|---|---|
| Supply | E1-J3, two-pole push-in terminal | E2-J2, three-pole push-in terminal | Two 22 AWG silicone wires, **140 mm**, red and black | Red: pole 1 (+) at both ends. Black: pole 2 on E1-J3, pole 3 on E2-J2 |
| **Head cable** | E1-J5, 6 circuits | E2-J4, 6 circuits | PicoBlade 6-wire, 100 mm | **1 +3V3_SW** (switched 3.3 V for the fan board's measuring chips and the Hall board). **2 GND** (signal ground; the power return is the black supply wire). **3 SDA**, **4 SCL** (I2C, 100 kHz, isolated at both ends; the driver is addressed only while the motor stands still). **5 SPEED**: the speed command, a pulse-width signal at about 5 kHz on the driver's SPEED/WAKE pin (or the servo pulse for the fall-back controller). **6 FG/nFAULT**: the driver's speed pulses, one per electrical cycle, wired-AND with its fault output (low steady = fault) |
| Drum cable | - | E2-J5, 5 circuits (to E3-J1) | PicoBlade 5-wire, 100 mm | 1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK |
| Exhaust probe | - | E2-J6, 2 circuits | PicoBlade 2-wire, 100 mm | 1 sensor, 2 GND |
| Intake probe | - | E3-J2 on the Hall board | PicoBlade 2-wire, 50 mm | 1 sensor, 2 GND |
| Test probe (tests only) | - | E2-J7, 2 circuits | PicoBlade 2-wire, 300 mm | 1 sensor, 2 GND |
| Motor | - | E2-J1, three-pole push-in terminal | The motor's own three 22 AWG leads, cut to length and stripped 8 mm | Any order; swapping two leads reverses the wheel |
| Thermostat | - | E2-J3, poles 1 and 3 | The thermostat's own two leads (path about 40 mm), cut to reach J3 with 25 mm to spare and stripped 8 mm; a listing with 150 mm leads is preferred | Either way round |
| Pack | E1-J1 (PH plug: pin 1 +) or E1-J2 (pole 1 +, pole 2 -), never both | - | As bought | **Checked with a meter before every first connection** (6.2): plug polarity has no standard [R7] |
| USB-C | E1-J4 | - | Any charger; a data cable for flashing and logs | - |

- **The six wires carry what the driver rules need** [brief 10.8 item 4]: the bus for configuration at standstill (3, 4), the speed command as a pulse signal (5), the speed read-back and the fault flag (6), and the measuring chips' supply and ground (1, 2). No wire is spare. Decision D-6 (six wires, accepted) stands.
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
| 7 | FG_IN | Speed pulses and fault flag from the motor driver (cable pin 6); counted by a GPIO interrupt or the RMT receiver (the C3 has no pulse counter) |
| 8 | SDA | I2C data, 4.7 kΩ to 3.3 V (strapping pin, high) |
| 9 | BOOT | Pad pair TP_BOOT (strapping pin) |
| 10 | FAN_EN | Fan supply switch, through 1 kΩ; three hardware vetoes pull it low |
| 18, 19 | USB D-, D+ | Built-in USB: flashing, logs, console |
| 20 | ACC_INT | Accelerometer interrupt |
| 21 | SPEED_PWM | Speed signal to cable pin 5 (LEDC at about 5 kHz) |

| Chip | Address | Where | Powered from |
|---|---|---|---|
| AW9523B LED driver and port expander (buzzer on P1_4) | 0x58 | Head, controller's side of the isolator | 3.3 V |
| LIS2DH12 accelerometer | 0x19 | Head, controller's side | 3.3 V |
| INA219 fan supply monitor | 0x40 | Fan board | +3V3_SW |
| ADS1115 no. 1 (exhaust, intake, deck, test probe) | 0x48 | Fan board | +3V3_SW |
| ADS1115 no. 2 (fan board, Hall level, VM, reference) | 0x49 | Fan board | +3V3_SW |
| MCF8316A motor driver | 0x01 (in the reserved block: scanned explicitly) | Fan board, behind its own isolator | Its own 3.3 V, from the 9 V after the thermostat |

- **Bus rules for the driver [brief 10.8 item 4, R10 4.3]:** the driver is talked to **only while the motor stands still**: after every power-up the firmware writes its settings registers (from `research/R10_mcf8316a_regs.h`) and reads them back (bit 31 masked), by a bit-banged routine at about 50 kHz with 100 µs after every byte, CRC on, up to 5 retries; it never burns the chip's memory and never sets its self-test bit. Speed is commanded on SPEED and read on FG; faults are read over the bus only after a stop. The other chips are read by the hardware I2C, never at the same moment as a driver transfer. Whether bus traffic to the other chips while the motor turns disturbs the driver is UNCONFIRMED: bench step E6 checks it.
- **Speed 100 kHz.** The cable side has about 115 pF with 4.7 kΩ: rise time about 460 ns (standard mode allows 1,000 ns).
- **An unpowered fan board cannot hold the head's bus:** with +3V3_SW off the head's isolator is open. **An unpowered driver cannot hold the fan board's bus:** its own isolator is open until its 3.3 V is up. If a chip holds the bus low anyway, the firmware clocks nine pulses on SCL, then switches +3V3_SW off and on.
- The accelerometer is on the controller's side so that it works with the fan board off. During balancing it is read at 400 samples a second, which takes 22 % of the bus.
- Cable length on the bus: 100 mm plus about 60 mm of tracks.

### 5.7 Power tree and the heat on each board

First-choice motor, clean filter, battery current held at 2.0 A. All in W (est.). The fan board now also carries the driver's 22 Ω buck resistor (0.11 W, est. [R10 3.3]).

| Speed | Cell voltage (open) | Battery A | W at 9 V | Motor loss | Driver | Step-up | Fuse chip, thermostat, shunt | **Fan board** (with the buck 0.11) | **Head** | of which in the cell |
|---|---|---|---|---|---|---|---|---|---|---|
| Low | 3.7 | 0.67 | 2.10 | 0.72 | 0.26 | 0.21 | 0.01 | **0.60** | **0.17** | 0.03 |
| Low, filter due | 3.7 | 0.94 | 2.90 | 0.93 | 0.31 | 0.30 | 0.02 | 0.75 | 0.25 | 0.05 |
| Medium | 3.9 | 1.01 | 3.32 | 0.99 | 0.35 | 0.29 | 0.02 | 0.78 | 0.30 | 0.06 |
| Medium | 3.7 | 1.08 | 3.32 | 0.99 | 0.35 | 0.31 | 0.02 | **0.80** | **0.32** | 0.07 |
| Medium | 3.3 | 1.25 | 3.32 | 0.99 | 0.35 | 0.37 | 0.02 | 0.86 | 0.40 | 0.09 |
| Medium, filter due | 3.7 | 1.50 | 4.53 | 1.27 | 0.43 | 0.43 | 0.04 | 1.04 | 0.53 | 0.14 |
| High (at the limit) | 3.7 | 2.00 | 5.82 | 1.48 | 0.54 | 0.58 | 0.07 | **1.34** | **0.89** | 0.24 |

- **Head:** controller, 3.3 V converter and light ring 0.08 to 0.12 W; the rest is current squared times the 192 mΩ between the cell's chemistry and the supply wires (cell 60, protection board 27, leads 41, plug 20, fuse, switches and copper 34, half the wires 10).
- **The ruling's limits for the head are 0.3 W at Medium and 0.6 W at High** [brief 10.7]. Medium is 0.30 to 0.40 W. High at 2.0 A is 0.89 W; to hold 0.6 W the battery current would have to be held at 1.58 A (5.1 L/s at High). Decision D-4 (accepted): keep 2.0 A, and 1.6 A while the cell is above 50 C.
- **Fan board:** all of it goes down into the hat through the thermal pad (0.26 K/W, est.), together with about half of the motor's loss through its base. The buck resistor's 0.11 W is drawn from the 9 V rail; its share of the battery current (about 0.03 A, est.) is inside the 2.0 A estimate's spread.

### 5.8 How hot the fan board runs, and how big the hat must be

The hat is cooled by the fan's own air: by the wheel's back plate spinning 1.4 mm under its flange, and through the motor. On induction that air is the exhaust, at 80 C (Low), 72 C (Medium) and 62 C (High). The gap's coefficient of [E-B7] (41 W/m²K for 1.1 to 1.2 mm) is scaled to the 1.4 mm gap and taken **in series with the 1.0 mm nylon back plate and the film under it** [PWR-13]: about 23 W/m²K central (est.). Central estimate, with the pessimistic one in brackets; no heat is counted as lost upward (cautious).

| Hat flange | Area facing the wheel (mm²) | Low | Medium | High at the 2.0 A limit |
|---|---|---|---|---|
| Ø40 (CAD V4's plate) | 658 | 97 (101) | 96 (101) | 101 (109) |
| Ø46.8 (the most a Ø50 neck allows) | 1,122 | 94 (98) | 92 (97) | 94 (102) |
| **Ø51.8 (P1)** | 1,509 | **93 (96)** | **89 (94)** | **90 (97)** |

- P1's Ø51.8 flange keeps the central estimate at 95 C or under and the pessimistic one under 100 C, 5 K or more under the firmware's 105 C stop (D-24). With heat taken upward through the head (the real case) the hat is a few K cooler.
- Hottest parts at High with the hat at its pessimistic 97 C: driver junction about 111 C, step-up junction about 112 C, inductor about 109 C, against ratings of 150, 150 (TPS61088Q1) and 125 C. The terminals and sockets are 105 C parts at about 90 to 97 C.
- The firmware stops the fan at **105 C on the fan-board sensor** (D-24); the thermostat on the hat opens at 130 C [brief 10.7]. The fan-board sensor sits between the driver and the inductor and reads 2 to 6 K above the hat (est.) [PWR-16]: on the safe side; T2 and T3 compare it with a thermocouple on the flange.
- On gas the exhaust is hotter than the hat can shed: on a medium flame in still air (150 C at the fan) the hat would settle at about 159 C if the fan ran on. The firmware stops it at 105 C; **after a stop on gas the fan board soaks above every rating on it until the lid is lifted off the flame** [PWR-8]. That is why the ring turns red and the guide says: lift the lid off.

### 5.9 The battery pocket: heat balance

This is `docs/electronics.md` section B7 redone for the new head, with **the outside heat-transfer values of the gas study's head simulations** [brief 10.8 item 1; `P1_gas_thermal.md` 3.1, table G6]: on induction at Medium 24.7 W/m²K on the top with the air at 47 C, 10.6 on the side at 54 C, 9.6 under it at 63 C (about three times the convection the earlier model had, in air near the head's own temperature); at Low and High the same coefficients with the air temperatures scaled with the exhaust (est.). Radiation as before, with **bright foil on the whole underside of the head** (now in step C1 [PWR-4]). Model: the pack with the board as one mass, the shell as a second, the hat as a third; induction, still air, fixed speed, start at 25 C. The wires are counted at their real lengths (140 and 100 mm) [PWR-14]. Model estimates, not measured; the brackets are the optimistic and pessimistic sets.

**How heat reaches the pocket from below.** The fan board is at 89 to 93 C, 5.4 mm under the head's floor, and its tallest parts stand 0.8 under it.

| Path through the neck's bore | Baseline floor (mW/K) | The brief's stack: 0.5 mm pad under the whole pack, no plate |
|---|---|---|
| Over the three terminals (gap 0.8) | 5.7 | 7.8 |
| Over the inductor | 0.3 | 0.4 |
| Over the other parts | 1.6 | 1.8 |
| Over the bare board (gap 5.4) | 5.5 | 6.1 |
| Radiation (bright foil facing the board) | 0.7 | 0.7 |
| **Sum** | **13.9** | **16.9** |
| The wires and the cable | 3.7 | 3.7 |
| Pack to shell (how well the pack can lose heat sideways) | 340 | 70 |

**Pocket temperature, C**

| Floor | Speed | Heat in the head (W) | Heat from the neck (W) | After 20 min | After 60 min | Settles at | Minutes to 50 C | Minutes to 55 C |
|---|---|---|---|---|---|---|---|---|
| **Baseline** | Low | 0.17 | 0.52 | 52 | 56 | **56** (55 to 58) | 16 | 33 |
| **Baseline** | Medium | 0.32 | 0.51 | 50 | 53 | **53** (52 to 55) | 21 | never |
| **Baseline** | High at 2.0 A | 0.89 | 0.54 | 49 | 53 | **53** (51 to 56); the cell itself 53.8 | 22 | never |
| The brief's stack | Medium | 0.32 | 0.44 | 50 | 61 | 62 (59 to 68) | 20 | 29 |
| Baseline with the fan board a further 0.6 lower | Medium | 0.32 | 0.47 | 49 | 53 | 53 (52 to 55) | 22 | never |
| "Gas head": 3.0 mm of aerogel, head 2.0 taller [brief 10.6] | Medium | 0.32 | 0.39 | 49 | 52 | 52 (51 to 54) | 24 | never |

Low is the warmest speed because its exhaust is the hottest (80 C). The firmware's step-up rule deals with it:

| Pack and rule | Case | Started at Low: steps up to Medium after | Peak | After 90 min | Stops? |
|---|---|---|---|---|---|
| 60 C pack (Jauch): step up at 55, stop at 58 (D-24) | central | 33 min | 55.1 | 53.1 | no |
| 60 C pack (Jauch) | pessimistic | 26 min | 55.5 | 55.2 | no |
| 55 C pack (USE): step up at 50, stop at 53 (D-24) | central | 16 min | 53.1 | 53.1 | **yes, at about 42 min** |
| 55 C pack (USE) | pessimistic | 15 min | 55.2 | 55.2 | **yes, at about 22 min** |

**What follows**
- The 60 C pack keeps 2.5 to 5 K below its 58 C stop at Medium (5 to 7 K below its rating). It is the pack for the first tests [brief 10.7].
- The 55 C pack reaches its 53 C stop after about 40 minutes on the central estimate and 22 on the pessimistic one. It is for induction only [brief 10.8] and for cooks under 20 minutes until the dummy-pack test (6.6) says otherwise. Decision D-3 (accepted).
- On the earlier basis (6 and 3 W/m²K, electronics.md B7) the same model gives 57.9 / 54.3 / 55.1 C at Low / Medium / High; the gas study's coefficients take 1 to 2.5 K off on induction, because the air round the head there is near the shell's temperature.

**Gas tests** (dummy pack, the bench supply on the pack terminal E1-J2: about 0.15 W in the head, no charger loss [PWR-1]); the gas study's coefficients with the fan running: 31.3 / 13.2 / 13.8 W/m²K at 127 / 146 / 153 C for 130.6 C of intake, scaled with the intake; with the fan stopped, its plain-lid values (7.1 / 16.0 / 1.1) [PWR-7]. Minutes from 25 C; in brackets the fast set.

| Intake air | Exhaust (est.) | Pocket at 55 C after (fan running) | at 60 C after (fan running) | Fan stopped from the start: 55 / 60 C after | Pocket would settle at | Hat would settle at (fan running) |
|---|---|---|---|---|---|---|
| 80 C | 90 C | 7.7 min (7.3) | 9.6 min (9.3) | 15 / 20 min | 78 C | 102 C |
| 100 C | 114 C | 5.4 min (5.1) | 6.4 min (6.1) | 9.5 / 12 min | 97 C | 125 C |
| 130 C (the studies' medium flame in still air [gas]) | 150 C | **3.9 min (3.6)** | **4.5 min (4.2)** | 6.5 / 7.7 min | 125 C | 159 C |

The truth lies between the two columns: the fan runs until the hat rule (105 C) stops it, after about 2.5 to 5 minutes on a medium flame [gas, G7], and the head then warms about half as fast. These are about half the minutes revision 2 gave (it used the earlier coefficients). **No design of this head runs for long over a gas flame in still air**; the gas test (6.7) measures how far the real kitchen is from the model, and the test is stopped by the clock as well as by the rules: the lid comes off within 4 minutes of red.

The induction heat test is fed at the pack terminal from the bench supply too: through USB the charger chip would add about 0.35 W in the head and the pocket would read 2.2 K high (55.3 against 53.1 C at Medium) (D-23).

### 5.10 Protections

| Event | What stops it in hardware | What the firmware does |
|---|---|---|
| **Cartridge out, or turned to unlock** | The Hall switch's output rises: DRVOFF switches the driver's power stage off within about 50 ms, **and** the fuse chip's EN is pulled low, which removes the 9 V from the driver and from the fall-back pads [PWR-9] | Reads the Hall level (ADS1115 no. 2); drops the speed command and FAN_EN; one amber segment; log |
| **Cartridge locked** | - | **The light ring blinks once** when the Hall level changes to "in" [brief 10.8] |
| **Wheel stalled or rubbing** | The driver's lock detection and its current limit; the fuse chip at 0.92 A | FG under half the command for 2 s (FG stays high in a lock): stop, three tries 5 s apart, then a latched fault (red) |
| **Driver fault** (over-current, over-temperature, supply) | The driver switches its bridge off and pulls nFAULT low | FG/nFAULT line low for more than 50 ms with the motor commanded: stop; with the motor stopped, read both fault registers over the bus; latched fault; log |
| **Motor lead shorted** (to another lead or to the hat) | The driver's over-current protection switches the bridge off; behind it the fuse chip; behind that the head board's 5 A fuses and the pack's own protection | As a driver fault |
| **Pack connected the wrong way round** | The reverse-polarity transistor in the negative lead stays off: nothing on the board is powered | - (and the guide has the meter check before every first connection) |
| **Two packs connected at once** | The 5 A fuse in each branch | - (silkscreen "ONE PACK ONLY"; the guide's meter step checks that the other connector is empty) [PWR-26] |
| **Pack flat** | The pack's protection board at about 2.5 to 2.8 V; the 3.3 V converter works down to 1.8 V | Speeds stop at 3.10 V; the run-on stops at 3.00 V with the `jauch` setting and **3.15 V with `use`** (its protection trips at 3.0 V at the cell) [PWR-22]; two red blinks; sleeps |
| **USB plugged in while the head is hot** | The charger's own temperature window on TH1 at the pack (0 to about 50 C); the fan supply is vetoed while USB is in | Cell over 43 C or intake over 40 C: charger enable off, "waiting to charge"; charging starts by itself when both are back |
| **USB plugged in while the fan runs** | The USB veto pulls FAN_EN low within microseconds: the fan supply is off. There is no bench-mode override any more | Shows charging |
| **Thermostat open** (hat at 130 C) | The 9 V to the driver is cut; it closes again by itself when the hat has cooled by about 30 to 45 K (UNCONFIRMED, measured in 6.2) | VM reads zero while the fuse chip's output is live: "fire thermostat open", fan command off, red, latched until the button is pressed with the exhaust under 60 C |
| **Head cable unplugged** | The driver's SPEED/WAKE input is pulled low on the fan board: it does not start | No answer on the bus: FAN_EN off within 1 s; fault "fan board not found" |
| **Drum cable unplugged** | DRVOFF and the fuse chip's EN are pulled to "off" | "No cartridge" |
| **A supply wire out of its terminal** | No supply, no fan | INA219 reads no voltage with FAN_EN on: fault |
| **A probe unplugged or broken** | - | Reading above the range: "probe open". Exhaust or fan-board sensor open: the fan is not started |
| **Fan board too hot** | Thermostat at 130 C | The rules of 5.11 item 6: High at 100 C, stop at 105 C for 30 s or 110 C at once; no automatic restart |
| **Head board too hot** | - | 80 C on RT1: red; 85 C: fan off, slow red blink [brief 10.8, PWR-12] |
| **Battery current over 2.0 A** | Step-up switch-current limit about 3 A peak (about 2.6 A average at 3.3 V; UNCONFIRMED); the fuse chip at 0.92 A on the 9 V side (about **3.1 A** at the battery at 3.7 V); the 5 A fuses | Holds the battery current at the pack setting's limit by lowering the speed command; logs "limited" (5.11 item 4) |
| **Wheel badly out of balance** | - | Accelerometer above 1.5 g at the rotation frequency for 2 s: stop, fault "balance" (the limit is set after the first runs) |
| **Controller erased, in reset or hung** | FAN_EN pulled low by its resistors; the charger works under its own hardware limits; the driver's speed input is pulled low | A watchdog restarts it with the fan off |

### 5.11 What the firmware must do (P1 firmware 1.0)

It keeps the state machine, the user interface, the thresholds and the logs of firmware 0.4 (`firmware/panhalo_proto/panhalo_proto.ino`, written for another controller and never compiled for a board). Everything that differs is in this table.

| No. | Item | What to do |
|---|---|---|
| 1 | Pins and bus | 5.6. Hardware I2C at 100 kHz for the head's chips, the INA219 and both ADS1115. At start, nine clock pulses on SCL before anything else (GPIO8 is a strapping pin [PWR-25]); never drive SDA or SCL low at start |
| 2 | Motor driver (MCF8316A) [brief 10.8 item 4, R10] | **Talked to only while the motor stands still**, by a bit-banged routine on the same two pins at about 50 kHz, 100 µs after every byte, CRC on, up to 5 retries, address 0x01 probed explicitly. After every power-up of the fan supply: write the whole settings register set from `research/R10_mcf8316a_regs.h` and read it back (bit 31 masked); **never burn the chip's memory, never set its self-test bit**. Settings: speed input = PWM on SPEED/WAKE (325 Hz to 95 kHz range), maximum speed 8,404 (1,400 Hz = 12,000 rpm), FG one pulse per electrical cycle (seven per turn), PWM 60 kHz, phase current limit 3 A, **closed-loop acceleration so that 0 to High takes 5 s or more** [PWR-17], **deceleration slower than the wheel's coast-down, anti-voltage-surge on, coast as the stop mode** [PWR-18], direction from the register (DIR pin pulled up). Motor resistance, inductance and back-EMF from the driver's own measurement (`mpet`, once per motor, stored as constants). All values UNCONFIRMED until the bench (6.3). A second table for the second source |
| 3 | Speed | **Commanded by the PWM duty on SPEED/WAKE at about 5 kHz** (duty = rpm / 12,000), **read back on FG** (GPIO interrupt or RMT; up to 1,400 Hz). Start values, clean filter, induction: Low 4,295, Medium 5,116, High 6,756 rpm; replaced by the measured fan curve (6.5). The loop holds the flow as the filter loads by the rule of firmware 0.4, up to the battery limit |
| 4 | Battery current limit [PWR-5] | Battery current = (W at 9 V from the INA219) / (efficiency from a table against input voltage and power, measured at T1) / (BATSENSE voltage less I × 0.054 Ω) + 0.03 A; calibrated once against the bench supply's ammeter (6.3 E3). The estimate is held at 1.85 A for a 2.0 A setting. While the cell is above 50 C the limit is 1.6 A. The rule also holds during speed changes. The log shows "limited" |
| 5 | Pack setting, command `pack` | `jauch`: **1.5 A until G2 has read its data sheet's continuous discharge and PTC hold current** [PWR-6], then up to 2.0 A; `use`: 1.5 A until its data sheet has been read, then 2.0 A; induction only. `dummy`: for the heat and gas tests. Stored; shown at start |
| 6 | **Heat rules: one table of firmware constants** [brief 10.8 item 1, D-24; values of `P1_gas_thermal.md` section 4] | See the table below. Every stop is written to the log with all temperatures; the log says which rule fired |
| 7 | Gas mode | Entered when the intake reads 55 C or more for 20 s: fan to High, ring amber. On gas the fan-board rule acts first (the fan runs about 2.5 to 5 minutes on a medium flame [gas]) |
| 8 | Log, once a second | Time, state, speed asked (duty), rpm from FG, V and A and W at 9 V, cell voltage, battery current (estimated), exhaust, intake, deck, fan board, cell, head board, test probe, Hall level, VM, the FG/nFAULT state, fault registers after a stop, shaking at the rotation frequency, "limited", "gas". To the flash ring file while cooking; over USB when plugged in |
| 9 | Console commands over USB | `fan rpm N`, `fan off`, `speed low/med/high`, `mpet`, `reg r A`, `reg w A V` (only with the motor stopped), `bal`, `temps`, `i2c scan`, `pack ...`, `led test`, `buzz`, `log dump`, `log erase`, `fault clear`, `esc on/off` (a servo pulse on the SPEED wire for the fall-back controller) |
| 10 | Bench supply | All bench work, the heat test and the gas tests are fed at the pack terminal E1-J2 from the bench supply (3.8 V, limit 2.5 A). The fan never runs with USB present [PWR-1] |
| 11 | Balancing, command `bal` (R6 section 8) | Four runs at **4,500 rpm** (75 turns a second): with 400 samples a second no order from 2 to 11 folds within 15 % of the once-per-turn frequency (at 4,800 rpm the blade tone folds exactly onto it) [PWR-10]. The routine computes the folding for the speed it uses and refuses an unsafe pair. In each run: 4 s of samples; the size of the shaking at the rotation frequency (from FG); runs 1 to 3 with a trial weight of about 30 mg at the ticks 0, 120 and 240 degrees. It prints the correction, then asks for a check run. Done when the remaining unbalance is under 0.2 g·mm (8 mg at the rib) |
| 12 | Start-up self-test | All six bus addresses answer (the driver once the fan supply is on, probed at 0x01); every sensor in range (the intake probe may be reported "not fitted yet" before step D3); Hall level; thermostat closed; pack voltage and pack setting printed |
| 13 | Host harness | `firmware/host_test` gets stand-ins for the ESP32's timers, flash storage and the bus chips. New scenarios: every row of the heat table, battery limit, both pack settings, thermostat open, drum cable out, driver fault on FG, no driver transfer while running, flash log full, balancing arithmetic (the four-run self-test of `R6_motor_calc.py`: 39.4 mg at 255 degrees), the folding check. It passes before the first flash |
| 14 | Target | ESP32-C3, Arduino core 3.x with "USB CDC On Boot" on. Timers through LEDC; the filter counter, the fire latch, the pack setting and the motor data in flash storage (NVS) |
| 15 | Light ring and buzzer | The AW9523B over I2C: three groups (left, front, right) × three colours, brightness trim per port stored in flash. One, two or three white groups show Low, Medium, High. **One blink when the cartridge sensor closes** [brief 10.8]. The buzzer sounds with amber flashing and red on gas |
| 16 | Charging | The charger's own hardware does the charging. The firmware sets the input limit (0.5 A at start; 1.29 A only when no USB data host has appeared within 2 s), holds charging off outside 5 to 43 C on the cell or with the intake over 40 C ("waiting to charge") [brief 10.8: no charging while hot], stops at 4.10 V, and keeps an 8 h backstop |
| 17 | Flashing and recovery | Over the USB-C socket (built-in USB serial). If a bad program stops the port answering: top ring off, lift the board on its cables, short TP_BOOT with tweezers while shorting TP_EN briefly; if download mode does not start, unplug the pack and try again (a bus chip may hold GPIO8 low) |
| 18 | Log storage | The fan never runs with USB in, so cooking logs go to a ring file in flash (about 3 MB, several hours) and are dumped over USB afterwards |
| 19 | Sleep | Light sleep with an 8 s timer to sample the fan board and the cell (a hot lid is noticed), wake on the button and on USB; the switched 3.3 V off while asleep. With the cartridge out the firmware also drops FAN_EN, so the converter and the driver do not idle at 0.2 to 0.4 W [PWR-25] |

**The heat rules (firmware constants, one table)** [brief 10.8 item 1; `P1_gas_thermal.md` section 4; first values, the bench and gas tests adjust them]

| Constant | Trigger | Action |
|---|---|---|
| `GAS_INTAKE_C` | intake 55 C or more for 20 s | gas mode: fan to High, ring amber |
| `EXH_STEP_C` | exhaust 100 C or more | High, amber |
| `EXH_STOP_C`, `EXH_STOP_S`, `EXH_TRIP_C` | exhaust 110 C for 60 s, or 125 C at once | fan off, red, buzzer, "lift the lid off the flame"; latched |
| `HAT_STEP_C` | fan-board sensor 100 C or more | High, amber |
| `HAT_STOP_C`, `HAT_STOP_S`, `HAT_TRIP_C` | fan-board sensor 105 C for 30 s, or 110 C at once | fan off, red, buzzer; latched |
| `INTAKE_STOP_C` | intake 120 C or more | fan off, red; latched (a backup; it also blocks a restart) |
| `CELL_WARN1_C`, `CELL_WARN2_C` | cell 45 / 50 C (60 C pack); 40 / 45 C (55 C pack) | amber flashing and the buzzer / red flashing |
| `CELL_STEPUP_C` | cell 55 C (60 C pack), 50 C (55 C pack), on induction | Low becomes Medium |
| `CELL_STOP_C` | cell **58 C** (60 C pack), **53 C** (55 C pack) | fan off, red steady (the cell keeps warming after a stop on gas) |
| `BOARD_WARN_C`, `BOARD_STOP_C` | head board 80 C / 85 C | red / fan off, slow red blink |
| `CHG_MAX_C`, `CHG_INTAKE_C` | cell over 43 C (or under 5 C), or intake over 40 C | no charging ("waiting to charge") |
| `RESTART` | after any heat stop | **no automatic restart**: only after a press, with the intake under 50 C and the cell under 45 C |
| `DECK_LOG_C` | deck sensor 110 C or more | a line in the log (the nylon's continuous limit) |

---

## 6. Assembly order, tools and first power-on

This is the plan the guide job turns into the illustrated guide. Every step names its tool and its check. Order matters: the wheel is balanced before the drum is closed, and no lithium pack is connected before the boards have passed on a bench supply.

### 6.1 Tools and consumables

| Tool | For |
|---|---|
| Hex keys 1.3, 2.0 and 2.5 mm, ball end (BP-22) | M2; M3 button head; M3 socket cap |
| Calipers 0.01 mm with depth rod; steel rule; **feeler gauges 0.05 to 1.0; drill bits 4.3 and 4.7 as pin gauges** (BP-64) | Gate G1, checks on arrival, the seam, the back-plate gap, the seal's free gap |
| Multimeter with continuity beeper (BP-24) | Cables, pack polarity, first power-on |
| Bench power supply with current limit (BP-39) | Boards before any pack; the heat test; **the gas tests** |
| USB-C charger 5 V 3 A and a data cable (BP-25) | Flashing, logs, charging |
| Wire stripper 24 to 18 AWG, flush cutters (BP-22); **small flat screwdriver 2 mm** for the push buttons of the WAGO terminals (stranded wire) | Motor leads, thermostat leads, supply wires |
| JST pin tool; 3.3 Ω 5 W resistor (BP-64) | Re-pinning a PH plug (R7 11); the pack load test (R7) |
| Tweezers, scissors, craft knife, cutting mat, a fine flat file, 240-grit paper on a flat plate | Cables through holes; sheet parts; the button cap's pad and the post tops (6.2) |
| Milligram scale (BP-62) | Balance weights |
| Luggage scale or a 5 kg weight | Pull tests at 45 N |
| Hot plate or oven with a probe thermometer | Thermostat test |
| A ring 85 to 115 mm inside and 35 mm or more tall (a roll of packing tape, a bowl) | Stand for the drum top upside down |
| A smoke source (incense stick) | Leak checks of the fresh-air seal, the hat flange and the skin hole (6.5) |
| Sealant (BP-20), threadlocker (BP-60), thermal paste (BP-61), aluminium foil tape (BP-31), polyimide tape (BP-26), lint-free wipes; **no isopropyl alcohol on the top ring** (polycarbonate crazes) | - |
| Safety: lithium charging bag, metal tray, safety glasses (BP-27) | Every step with a pack; every run of the bare wheel |

### 6.2 Checks when parts arrive

| Part | Check | Pass |
|---|---|---|
| Motors (all five) | The sixteen measurements of R6 section 10, written into its table; photographs beside a ruler | Inside the "absorbs" column. **Gate G1: the hat file (one of five seat heights), the hub cup and the screw lengths are chosen from these numbers** |
| Battery packs | Meter on the plug or wires: which contact is plus; voltage; length, width, **thickness**; lead gauge; the data sheet's continuous discharge current, PTC hold current at 60 C and temperature limits | Plus where E1-J1 pin 1 or E1-J2 pole 1 expects it; 3.6 to 3.9 V; **10.34 mm thick or less** (else not used in this head); leads 24 to 18 AWG for E1-J2, or the splice BP-63. **Gate G2** |
| Thermostats (all nine) | Body size; on the hot plate beside the probe thermometer with the meter across the leads: where each opens and closes again; meter from the case to each lead | Can 20 × 7.4 × 3.6 (over 20.5 × 7.6 × 3.8: return); opens between 125 and 135 C and closes again above 80 C. If the case is joined to a lead, it is fitted with polyimide tape under it |
| Cables | Beep every wire end to end; note whether pin 1 goes to pin 1; the wire's printed temperature rating | **Gate G4: the boards' socket pin order is set from this** |
| Lower drum, drum top | Joint faces flat within 0.2; **seam with the halves screwed together (sleeves in): a 4.3 mm pin enters vertically all round, a 4.7 mm pin nowhere**; neck bore 52.0 ±0.3; skin flat within 0.3; guard drops into its recess. Pull test: hang 45 N from the hooks through a spare ring or the hub; hang 45 N from the collar with the drum top held by its column heads | No crack, no white stress marks. A seam outside the pin band: reprint |
| Head shell | Pocket 63.0 × 41.5 (the pack or the dummy drops in); post tops 13.9 above the floor's underside (12.4 above its top face); recess depth 0.5 to 0.6; **each floor boss's height from the floor's underside, written down** (it sets the spacer and shims) | A post over +0.3: file it to 13.9 |
| Button cap | **Thickness at the centre pad 1.00 to 1.05** (calipers); cap drops into the ring's bore with play all round | Thicker: file the pad's underside on the 240-grit plate (this keeps the worst-case height under 133.0, 3.1) |
| Hat | Flange Ø51.8; seat depth from the flange's underside (the file chosen at G1) ±0.05; boss top 0.10 to 0.20 above (post tops - 0.5); a motor drops into its pocket; four M2 screws start by hand; threads and seat bare | - |
| Hub cup, clamp ring | Bore: the shaft stub enters without play and without force (bore masked, bare); flange runs true by eye when spun on a motor | A tight bore after anodising: return (it cannot be reamed at home) |
| Wheels | Blades complete; hub ring flat; weigh each | Within 1 g of each other |
| Top ring | Ring flat on a glass plate; frosted on all faces; 1.5 thick | - |
| Boards | JLC's assembly photos against the placement drawing, **the pin-1 mark of every chip**; meter: no short between any supply net and ground at the test pads | - |

### 6.3 Electronics on the bench, before anything is assembled

| Step | Do | Tool | Check |
|---|---|---|---|
| E1 | Head board alone. Bench supply 3.8 V, limit 0.3 A, on E1-J2 (pole 1 plus) | Supply, meter | Draws under 0.1 A; +3V3 is 3.3 V; the light ring runs its start pattern; `buzz` sounds |
| E2 | Plug in USB (supply off). Flash the firmware. `i2c scan` | Data cable | 0x58 and 0x19 answer; button and accelerometer read |
| E3 | Join the fan board with the head cable and the two supply wires; drum cable to a Hall board on the bench; an M-E04 on J6. Supply 3.8 V, limit 2.5 A, on E1-J2. `fan` supply on. Calibrate the battery-current estimate against the supply's ammeter at three loads | Supply | 9.0 V ±0.2 at the test pad; 0x40, 0x48, 0x49 answer; with a jumper wire across J3's poles 1 and 3 (in place of the thermostat) the driver answers at 0x01 and its register read-back matches; sensors read room temperature |
| E4 | Interlock: hold a magnet over the Hall chip, then take it away | Spare magnet | The log shows cartridge in and out; the ring blinks once on "in"; **DRVOFF and the fuse chip's EN both follow** at their test pads; the 9 V at the fall-back pads goes off with the magnet away |
| E5 | Thermostat in J3 instead of the jumper; warm it with the hot plate | Hot plate | VM drops to zero at its opening temperature; the log says "fire thermostat open" |
| E6 | A motor on its three leads in J1, lying free on the bench with no wheel. `mpet`, then `fan rpm 2000` up to `fan rpm 12000`; then High to Low to off while watching VM at its test pad. Once: read the INA219 and the ADS1115s while the motor runs for 10 minutes | - | It starts every time, runs smoothly, reaches 12,000 rpm at 9.0 V; no-load power under 1.5 W; VM stays under 12 V when slowing; the driver keeps running while the other chips are read (if not: the firmware also stops reading them while the motor runs, and the log says so). Seen from its base (the lead end) the bell turns counter-clockwise, which is counter-clockwise seen from above in the lid; if not, set the driver's direction bit or swap two leads |

If E6 cannot be made to work after the register set of R10 has been tried, the fall-back controller goes on the pads (5.3).

### 6.4 Assembly

**A. Motor group**

| Step | Do | Tool | Check |
|---|---|---|---|
| A1 | Hub cup onto the motor's bell: stub into the bore, 2 × M2 (length from G1) with threadlocker | 1.3 mm key | Cup seats flat; spins true |
| A2 | Motor leads through the wheel's hub, then the wheel over the motor's base onto the cup's flange and its spigot (crush ribs); clamp ring on top, its bosses through the hub ring; 3 × M2 × 4 with threadlocker | 1.3 mm key | Clamp ring flat on the flange; zero tick at screw 1 |
| A3 | Thermal paste on the motor's base. Leads through the hat's slot. Motor into the hat: 4 × M2 of the length chosen at G1, with threadlocker | 1.3 mm key | Screws go in by hand to the last turn; the bell turns freely (a screw that is too long locks it: stop) |
| A4 | Thermostat into its 0.6 seat on the hat's flange with thermal paste, held with a piece of foil tape pressed over it onto the flange; **leads toward the 44 degree end**. Sealant into the lead slot round the motor's leads; let it cure before B5 | - | Tape flat; leads free |
| A5 | Back plate to the hat flange: a 1.0 mm feeler passes all round | Feeler | If not: shim washers under the motor |

**B. Drum top group**

| Step | Do | Tool | Check |
|---|---|---|---|
| B1 | Four M3 nuts into the column heads' slots; four into the collar's pockets | - | Snap in; flush |
| B2 | Four sponge pads (cut with the template M-X10) on the four pilasters' tops with a dab of sealant, kept inside r 24.2 to 25.0 | Scissors | Pads clear of the sockets' places |
| B3 | Drum top upside down on the stand. Exhaust probe (an M-E04) into its rails under the skin, sensor end away from the service channel; plug its cable in; pass the cable's other plug out through the skin hole | Tweezers | Snaps; the probe's neck is clear of the skin |
| B4 | Lower the motor group into the skin's opening, notch on the key, until the flange lies on the four pilasters (the crush ribs centre it). Two strips of polyimide tape across flange and skin hold it. **A 0.5 mm feeler passes between the back plate and the skin all round at the wheel's rim** | Feeler | Flange flush with the skin's underside within 0.3; wheel turns freely. If the feeler does not pass: shims under the motor or the -0.2 hat file |
| B5 | Turn the drum top over onto the guard ring M-X08. From inside the neck run a bead of sealant round the flange's rim. Thermal pad disc on the boss | - | Bead unbroken |
| B6 | Pass one plug of the drum cable from inside the neck out through the cable hole (the larger plug first); then lay the exhaust cable in the groove and pass its plug through the cable hole into the neck | Tweezers | - |
| B7 | Hold the fan board over the neck. Motor leads up through its slot, cut to reach J1 with 25 mm to spare, stripped 8 mm, pushed into J1 **with the terminal's button pressed (2 mm screwdriver), then released and tugged**. Thermostat leads up through the slot's outer end, cut and stripped, into J3 poles 1 and 3 the same way. Plug the exhaust cable into J6, the drum cable into J5, the head cable into J4 (the sockets cannot be reached later). J7 stays empty in a normal build | Stripper, cutters, screwdriver | Each wire end pulled gently: it holds. No bare wire outside a terminal |
| B8 | Lower the board onto the posts, cables folded into the space round the boss, head cable up through notch N2. 3 × M3 × 5 with washers and threadlocker | 2.0 mm key | Board flat on the posts and springy on the four pads; nothing trapped; the wheel still turns freely |
| B9 | Push the supply wires (140 mm, stripped 8 mm) into J2 with the button pressed: red in pole 1, black in pole 3 | Screwdriver | Pull test by hand |

**C. Head**

| Step | Do | Tool | Check |
|---|---|---|---|
| C0 | Four M2 nuts into the posts' slots of the head shell | Tweezers | Snap in behind the bumps |
| C1 | **Bright foil tape over the whole underside of the head shell's floor, cut open over the two kidney slots.** Shell onto the collar, supply wires up through the back slot, head cable up through the front slot (the plug first). At each floor boss: washer, silicone washer (two layers of 0.5 sheet), and a spacer of 2.5 with shims stacked to 0.05 under that boss's measured height; 4 × M3 × 8 | 2.5 mm key, calipers | Shell does not rock; the finger room is clear all round |
| C2 | Aerogel disc into the recess, silicone ring round it, spreader plate on top (tape side up). Close each slot round its wires with a plug of sponge | Scissors | Plate lies flat |
| C3 | Hold the board tilted on its cables beside the head. Supply wires into E1-J3 (red pole 1) with the button pressed; head cable into E1-J5. Pack: **meter first**, then the Jauch pack's wires into E1-J2 (red pole 1; through the splice if they are thin) with its foam spacers, or the dummy pack with the bench supply's wires in E1-J2. The other pack connector stays empty | Meter, screwdriver | Light ring runs its start pattern |
| C4 | One 6 × 6 piece of 0.5 thermal pad on each of RT2 and TH1. Board onto the posts, slack folded into the D-spaces. Button cap onto the switch, its tabs into the board's slots. Top ring over it; 4 × M2 × 8 countersunk | 1.3 mm key | Button clicks; the cap sits 0.2 under the ring and can lift a little; ring on its bosses with an even shadow gap over the wall; USB plug seats through the notch |

**D. Lower drum group** (it stays off until the wheel is balanced, 6.5)

| Step | Do | Tool | Check |
|---|---|---|---|
| D1 | Lower drum upside down. Silicone ring (0.5) into the recess, guard on it. Sealant on the deck land; inlet sleeve onto its three snap hooks. **Measure the free gap: the sleeve's foot to the hook tops' plane, less 0.7** (hook top to the well rim); choose the sponge sheet: gap 1.44 to 1.92 → 2.4 mm; 1.92 to 2.56 → 3.2 mm; 2.56 to 3.2 → 4.0 mm. Cut the ring r 35.5 to 37.0 with the template and bond it under the foot | Calipers, knife, template M-X10 | Guard held without rattle; ring concentric; squeeze 20 to 40 % |
| D2 | Turn it over. Hall board into its pocket (crush ribs), Hall chip toward the middle; sealant round its edge | - | Top face 0.7 under the outer deck; nothing proud inboard of r 40 |
| D3 | Intake probe (an M-E04) into its rails under the deck, parts toward the deck; its 50 mm cable up through the plug hole into J2 of the Hall board; loop into the hook; sponge plug into the hole | Tweezers | Nothing hangs below the rails |
| D4 | After balancing: put the four steel sleeves into the stubs; bring the halves together (the sleeves locate them); pass the drum cable's plug down through the skin hole, plug it into J1 of the Hall board, lay it in the service channel behind its lips. Close the halves. 4 × M3 × 12 from below | 2.0 mm key | Seam: the 4.3 pin enters all round; the wheel turns freely; no cable in the chamber |
| D5 | Pull the cable's slack up through the skin hole and feed it through the cable hole into the neck. **Sealant round the cables in the skin hole and in the neck's cable hole**; when cured, foil tape over the groove | Tweezers | Sealant closes both holes all round |
| D6 | Drum onto the lower lid: hooks down beside the lugs, press down 0.5 mm, **turn 30 degrees clockwise (the LOCK arrow)**. Cartridge in and locked | - | The drum springs up against the lugs and is centred by the teeth; lifting by the head lifts the whole lid; the ring blinks once and the log shows "cartridge in" |

**Taking it apart.** The wheel comes off without opening the head: lid off the hub (turn), 4 × M3 × 12, lower drum off (unplug M-E03 J1 through the 30 mm gap), 2 × M2 in the bell face: the cup, clamp ring and wheel slide off the shaft stub, balance weights and all, and go back on the same bore and screws. The head opens with the lid assembled (four M2 screws on top). The thermostat and the motor need the head and the fan board off (about 30 minutes, est.) [FIT-37].

### 6.5 First power-on and balancing (lower drum off)

The drum top with the head stands upside down in the stand, wheel up, the guard ring M-X08 round the wheel. **A spare Hall board (one of the five assembled) lies on the bench on a spare drum cable with a spare magnet taped over its chip** [FIT-38]. Safety glasses. Jauch pack or the bench supply.

| Step | Do | Check |
|---|---|---|
| P1 | Start. `i2c scan`, `temps` | Six addresses; every sensor at room temperature ("intake probe not fitted yet" is expected); "cartridge in" |
| P2 | `mpet` with the wheel on, then `fan rpm 2000` | Starts cleanly, counter-clockwise seen from the lid's top (clockwise as you look at the upturned wheel) |
| P3 | `bal`: follow its four runs at 4,500 rpm, sticking the trial weight (a piece of foil tape of about 30 mg, weighed) inside the balance rib at the ticks it names; then the correction it prints; then its check run | Under 0.2 g·mm (8 mg at the rib). Press every weight down hard |
| P4 | Step up: `fan rpm 5000`, `7000`, `9000`, 30 s each | No rubbing, no growing shake; power close to the no-load figure plus the wheel's windage |
| P5 | Take the magnet off the Hall chip while it runs | The wheel stops within a second; the log says so |

Then steps D4 to D6, and on the counter with no pan: Low, Medium and High for a minute each. **Smoke check:** with the fan at Medium, hold a smouldering incense stick at the drum's foot, at the seam, at the skin hole's tape and at the neck under the head: the smoke must enter at the foot and leave at the seam only (a leak at the fresh-air seal shows as smoke drawn up the hub's well without passing the nozzle). The log should show the speeds of 4.2 within the battery limit, the exhaust and intake at room temperature, the fan board rising slowly. This first log gives the real fan curve point by point (`fan rpm N` in steps of 500), which replaces the start values in the firmware.

### 6.6 The heat test with the dummy pack, on induction

| Item | How |
|---|---|
| Dummy pack M-X09 | An M-E04 lies in its recess, sensor down in a spot of thermal paste; its 300 mm cable goes down the front slot to E2-J7. The block's top is flush |
| Power | The bench supply at 3.8 V, limit 2.5 A, on E1-J2 through two thin wires that leave by the USB-C notch. Not through USB (D-23) |
| Test | A 12 in pan of water at a simmer on induction, the lid on, still air. 60 minutes at Medium; on another day 45 minutes started at Low |
| Read | The log: dummy pack, cell sensor, head board, fan board, exhaust, intake, deck |
| Compare | 5.9: about 53 C after 60 minutes at Medium (52 to 55 at the end); fan board 89 to 94 C |
| Decide | Under 55 C at Medium after an hour: the Jauch pack may be used for cooking tests. Under 50 C: the USE pack too (induction only). Between: the USE pack only for cooks under 20 minutes, with `pack use` set |

### 6.7 Gas tests

| Rule | |
|---|---|
| No lithium cell | Dummy pack, power from the bench supply on the counter into the pack terminal E1-J2 (two thin wires out of the USB-C notch), `pack dummy` [brief 10.7, 10.8] |
| Flame | Low first, then medium. **Never a high flame** [brief 10.5] |
| First do the founder's own test | A plain glass lid on the same pan and burner, a probe thermometer 2 to 3 cm above the knob for five minutes [brief 10.5 item 11]; `P1_gas_thermal.md` 3.7 turns the reading into minutes. Over about 90 C: expect P1 to stop within minutes |
| What stops the test | The firmware's heat table (5.11); the thermostat at 130 C; **the clock: the lid comes off within 4 minutes of red**; you, at any smell of hot plastic |
| What to bring back | The log, with the minutes until each rule fired and every temperature at that moment; the test probe taped in the air under the head's rim on a second run |
| Afterwards | Look at the drum's skin, the seam's lips and the hooks for any change of shape (the hook wear check, 3.7); pull-test the hooks again at 45 N |

---

## 7. Gates, risks, cost and mass

### 7.1 The order plan and its gates

Nothing is paid for at JLC until the gate in front of it is passed.

| Step | What | Gate that must be passed first |
|---|---|---|
| **Now** | Buy: three Flash 2004 and two Flash 1804 motors; both battery packs (and the YDL 804060 alternate); nine thermostats; the ready-made cables; wire, sheets, tapes, screws, spacers, sleeves, shims, the milligram scale, the tools of BP-64. Send the dome enquiry [lid]. Ask the filter makers for samples [R5] | None |
| **G1** | Motors measured: the sixteen items of R6 section 10, all five motors | Picks the hat file (one of five seat heights), the hole circle, slot and screw lengths, the cup's bore and holes |
| **G2** | Packs measured: polarity, voltage, size (**10.34 mm or less**), lead gauge, data sheet (continuous discharge, PTC hold current at 60 C, temperature limits) | Sets the pack setting and its current; confirms the pocket |
| **G3** | The factory has confirmed the dome's section in writing [brief 10.9] | The lower lid's machined parts |
| **G4** | Every board part in JLC's library and in stock on the day, the PicoBlade sockets through parts sourcing, the buzzer chosen; the cables beeped, their wire rating read, and the socket pin order set | The board order |
| **G5** | Filter media measured [R5]: glass-fibre media for both hobs, no charged media [brief 10.8] | The cartridge's pack |
| **G6** | The board job's and the CAD job's own checks clean (8.1, 8.2), **including the pad-by-pad table of every footprint not from the installed KiCad library and the head board's front D-zone placed against Espressif's antenna keep-out** | Every JLC order |
| **Order A** (after G4, G6) | JLCPCB: M-E01 and M-E02 (five boards each, two assembled), M-E03 and M-E04 (five assembled each), plugged or tented vias where 5.3 and 5.4 say | |
| **Order B** (after G1, G6) | JLCCNC: hat × 2 (the chosen file), hub cup × 2, clamp ring × 2, top ring × 2, dummy pack, guard × 2, spreader plate × 2. JLC3DP: lower drum × 2, drum top × 2, inlet sleeve × 2, wheel A × 2, wheel B × 1, head shell × 2, button cap × 3, guard ring, cutting template | |
| **Order C** (after G3, G5) | The lower lid [lid] | |
| **T1** | Boards on the bench (6.3) | Before any pack is connected |
| **T2** | Wheel balanced, first run, fan curve logged, smoke check (6.5) | Before the drum is closed |
| **T3** | Dummy-pack heat test on induction (6.6) | Before a lithium pack cooks |
| **T4** | Cooking tests on induction with the Jauch pack | Before the USE pack is used |
| **T5** | Gas tests with the dummy pack on the bench supply (6.7) | No lithium pack over a flame until these are read |

Two of every printed and machined part are ordered because one may be used up in the pull tests or lost to a tolerance; the cost is small against a second order's delay.

### 7.2 Risks

Likelihood / impact: L low, M medium, H high.

| ID | Risk | L / I | What reduces it | Fall-back already in the order |
|---|---|---|---|---|
| R-1 | The printed wheel gives less pressure than the model | M / H | 30 % of speed in hand; the fan curve is measured first (6.5) | Wheel B; a second wheel A |
| R-2 | The MCF8316A cannot be set up for this motor | M / H | R10's register set, written at every power-up and read back; `mpet`; the bus used only at standstill | Pads for a model-shop controller (needs six solder joints) |
| R-3 | The motors differ from the listings (height, holes, leads, magnet grade) | M / M | Gate G1 before any made part; five hat files | The second source takes the same hat and cup |
| R-4 | The battery runs warmer than 53 C at Medium | M / H | Dummy-pack test before any cell cooks; the 60 C pack first; the heat table | Both packs; the test probe |
| R-5 | High is 5 to 20 % short of 6 L/s at 2.0 A | H / M | Stated; decision D-4 | Wheel B (3 % less speed for the same duty) |
| R-6 | Tone from the four column heads 7.0 mm from the wheel's tip | M / M | Unequal column angles | Wheel B has 13 blades; the heads can be filed slimmer |
| R-7 | The wheel cannot be balanced to 0.2 g·mm, or weights come off | M / M | Rib that the spin presses the weights against; the clamp ring holds the wheel metal to metal; tape rated 150 C | Three wheels |
| R-8 | Printed parts out of tolerance: seam width, heights, the button cap | M / M | Checks on arrival with pin gauges, calipers and the file (6.2); the seam widened to 3.92 | Two sets; three caps |
| R-9 | Nylon creeps or wears at the hooks or the skin when hot | L / H | Factors 1.55 to 1.6 at 130 C on the 45 N case; pull tests at 45 N on arrival and after gas runs; the wear check; no high flame | The aluminium drum set stays in reserve [brief 10.6] |
| R-10 | PicoBlade sockets or cables cannot be had, or the cable's pin order is not what was assumed | M / M | Gate G4: cables in hand before the boards | JST SH with the lead's waiver |
| R-11 | The two-pole push-in terminal is out of stock (150 seen) | M / M | Check on the day | DORABO type with the lead's waiver |
| R-12 | The controller module's land pattern is wrong, or its antenna is detuned by the socket beside it | M / M | Espressif's own library; the keep-out drawing for the front D-zone (G6) | Five bare boards |
| R-13 | The thermostat's metal case is live and shorts to the hat | L / M | Meter check on arrival; polyimide tape under it | Nine thermostats |
| R-14 | Exhaust leaks into the neck round the hat's flange, through the lead slot, **or through the skin hole and the neck's cable hole round the cables** | M / M | Sealant bead and sealant in both holes; the head's floor is closed over the bore; the smoke check (6.5) | - |
| R-15 | The sponge seal on the hub wears when the drum is turned on and off, or leaks | M / L | Squeeze set at assembly; the smoke check | Three sheet thicknesses |
| R-16 | JLC declines the frosted polycarbonate ring | L / L | - | The same model in white SLS nylon |
| R-17 | The intake or exhaust probe reads the board, not the air | M / M | Sensor on a 10 mm neck; compared with a thermocouple in the first runs | Spare probes |
| R-18 | The real gas kitchen is unlike the model (either way) | H / M | The founder's thermometer test first; bench supply; the heat table stops the fan; the clock | Dummy pack; thermostats at 125 and 135 C |
| R-19 | The lid is 150 g over its mass target | H / L | Accepted for P1 (D-13) | - |
| R-20 | With a dome at the top of its tolerance the head top is 0.02 under the 133.0 limit | L / M | Glass of 3.0 to 3.2 mm ordered first (0.75 in hand); the cap checked on arrival | - |
| R-21 | The hat's sponge pads relax and the hat rattles | L / L | The sealant bead holds it once cured | - |
| R-22 | The drum moves 0.5 mm when the head is pressed hard | M / L | It rides on the seal's 9 N; a normal button press is 1.6 N | A thicker seal sheet |
| R-23 | The outside of the head exchanges heat differently from the gas study's simulations | M / M | Both bases shown in 5.9 (1 to 2.5 K apart); the dummy-pack test | - |
| R-24 | The driver loses its link when the bus is busy with the other chips while the motor turns | M / M | Bench step E6 tests it; the driver itself is addressed only at standstill | The firmware can stop reading the other chips while the motor runs |
| R-25 | The shroud lip touches the bellmouth at the extreme of every tolerance (0.05 left) | L / M | Sleeves locate the halves; crush ribs centre the hat and the wheel; the wheel is turned by hand at every step | The lip can be filed 0.3 at r 29.6 |

### 7.3 Cost of the upper lid (estimates, before shipping and duty)

| Item | Estimate |
|---|---|
| JLC3DP, MJF nylon: fifteen parts and two tools (Order B) | $90 to 220 |
| JLCCNC: hats, hub cups, clamp rings, top rings, dummy pack (machined); guards, spreader plates (sheet) | $220 to 520 |
| JLCPCB: four designs; two-sided Standard assembly of the head board and the fan board, two of each; parts sourcing for the sockets | $220 to 450 |
| Motors (5) | $100 to 115 |
| Battery packs (3) | about $55 |
| Thermostats, cables, wire, sheets, tapes, screws, nuts, spacers, sleeves, shims, threadlocker, paste, milligram scale, gauges and tools | $200 to 320 |
| **Upper lid** | **about $890 to 1,680** |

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
| Wheel clamp ring M-FW05 | 1.3 |
| Wheel M-FW02 | 9.6 |
| Fan board with parts, thermal pad, thermostat | 11.1 |
| Hall board, two probe boards, three cables, two supply wires | 6.6 |
| Head shell M-G01 | 15.2 |
| Top ring M-G02 (1.5 thick) | 5.9 |
| Button cap M-G03 | 2.1 |
| Spreader plate, aerogel disc, silicone ring | 7.6 |
| Head board with parts | 14.0 |
| Pack, USE-104060 (the Jauch pack: 35) | 55.0 |
| Screws, nuts, spacers, sleeves, washers | 17.7 |
| Tapes, sealant | 2.0 |
| **Upper lid** | **245** (CAD V4's drum and head: 210) |
| Lower lid with 3.0 mm glass [lid, revision 3] | 1,202 |
| **Whole lid, 3.0 mm glass** | **about 1,450** (D-13: about 1.42 kg accepted for P1; the 1,300 g target stays the product's) |
| Whole lid, 4.0 mm glass | about 1,620 |

### 7.5 Counts

| What | Number |
|---|---|
| Made part designs for the upper lid | 17 (16 fitted; wheel B is a spare design), and 3 tools |
| Made pieces fitted | 17 |
| M3 screws / captive M3 nuts | 11 / 8 |
| M2 screws / captive M2 nuts | 13 / 4 |
| Steel spacers / column sleeves | 4 / 4 |
| Plugs to push in | 9 (the test probe adds 2 for tests) |
| Wire ends into push-in terminals | 9 |
| Solder joints, crimps, heat-set inserts | 0 |
| Screw sizes | M3 × 5, × 8, × 12; M2 × 4, × 8 and the motor's lengths |

---

## 8. The work plan that follows

Four jobs. Each reads only this document, the brief, the research reports and the lower-lid definition; each writes under `proto/` and keeps a status file current (this machine restarts without warning). The CAD job and the board job run side by side and exchange outlines; the firmware job starts when the board job's net lists exist; the guide job starts when the CAD job has pictures.

### 8.1 Board job (`proto/pcb/`)

| | |
|---|---|
| **Inputs** | Section 5 (boards, positions, zones, parts, pin-outs, protections); 3.5 and 3.6 (the spaces); `fig/arch_boards.svg`; the tool chain `proto/pcb/TOOLING.md`; the earlier projects and design notes in `proto/pcb/` (head board, power board, Hall board); R3, R6, R7, R8 and **R10** for the parts; Espressif's KiCad library for the ESP32-C3-MINI-1 |
| **Outputs** | Four KiCad projects: M-E01 (revised head board), M-E02 (new fan board; the power board's step-up, fuse chip and monitor circuits carry over; **the driver's footprint and circuit are new, from R10 sections 2 and 3**, the first-revision footprint is not reused), M-E03 (revised Hall board), M-E04 (new probe board). For each: schematic, layout, ERC and DRC reports, Gerbers, drill files, BOM and placement files in JLCPCB's format, a STEP model with every part at its height, a one-page design note with its calculations |
| **Also** | A table of every net on every connector pin for the firmware job; the board outlines and the connector positions as DXF or STEP for the CAD job; the list of parts that need JLC's parts sourcing |

| Acceptance check | Pass |
|---|---|
| Outlines, holes, notches, slot and fixed positions | As 5.2, 5.3 and 5.4, within 0.05 |
| Heights | Head board: nothing over 1.5 on top (the switch), 1.1 elsewhere (LEDs 0.8); nothing under the board within \|y\| 21.9 but RT2 and TH1; D-zone parts 9 or less. Fan board: top 4.5, underside 3.4 and only outside r 15.5; every zone's own limit (Z1 and Z3 2.0). Hall board: nothing over 0.5 inboard of x 9.5 |
| Zones and keep-outs | The job repeats the check script's layout tests (`sec_fan_board_zones`, `sec_head_board` in `P1_r2_checks.py`) with its real part positions, and they pass. **The front D-zone of the head board (module, PH socket, head-cable socket E1-J5) is placed against Espressif's antenna keep-out drawing**; E1-J5's position in 5.2 is provisional [FIT-32] |
| Ratings | Fan board: every part 105 C or more, capacitors X7R or better. Head board: 105 C wherever the part exists in that grade, none under 85 C [brief 10.5] |
| Protections | Each row of 5.10 traced on the schematic and written into the design note with its part references |
| Interlock | DRVOFF and the fuse chip's EN both follow the Hall switch with no programmable part between them |
| Footprints [brief 10.8 item 4] | Every symbol and footprint not from the installed KiCad library is compared with two independent sources pad by pad, in a table in the board's review file; the MCF8316A as 5.3 (pin 1 on a 12-pad side, 16 plugged or tented vias, 12 paste windows); the placement preview checked for the pin-1 mark of every chip |
| Driver circuit | R10 3: 22 Ω 1206 buck resistor and 22 µF; DIR 10 kΩ to AVDD; BRAKE 10 kΩ to ground; pins 22 to 25 and 36, 37, 39 open; FG pulled up to +3V3_SW; nFAULT joined to FG |
| Bus | 100 kHz rise times calculated with the real capacitance; both isolators shown to release the bus with their side unpowered |
| Power | Step-up at 9.0 V ±2 % from 3.0 to 4.4 V in, at 0.7 A out, switch-current limit about 3 A; path resistance on the head board 34 mΩ or less; heat per board within 10 % of 5.7 or explained; a fuse in each pack branch; the charger's TS on TH1 alone |
| Antenna | Espressif's keep-out drawing for the MINI-1 met; the land pattern from Espressif's library |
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
| Height | Head top (the ring) 127.6 above the seat plane with the lid's nominal stack, the cap 0.2 under it; each layer of 3.1; the worst case of 3.1 (132.98) re-computed from the model's toleranced dimensions |
| Interference | No two parts share volume (0.02 mm³ or less), with the wheel swept through a turn, the drum swept through its 30 degree clockwise bayonet turn and its 0.5 mm press, and the button cap through its travel and its tilt; the straight socket bodies against the pilasters (3.5) |
| Clearances | The table of 3.4 and the script's tables for the sensors and harness, reproduced from the model |
| Assembly | Every part moves in along its direction in the order of 6.4 without collision; every screw has a straight path for its key; every nut has its slot or pocket and can be put in |
| Cables | Every plug, modelled at its real size with the bend of its wires, passes its hole or slot (the 5-circuit plug beside the 2-wire cable through 11 × 5; the 6-circuit through the kidney slot); the plugs of M-E03 J1 and of the exhaust probe turn into the channel's funnel; every cable's path length within its bought length less 20 mm |
| Process rules | R1 section 6 per part: walls 1.0 or more in MJF (at the print's low limit for the nut slots), 1.5 or more in machined plastic, 0.8 in metal; static gaps 0.3, moving gaps 0.6, machined parts in printed holes with crush ribs (class R); holes; escape of powder. Machined drawings carry the notes of 2.2 (Type II, NO bead blasting, threads stated and masked, ISO 2768-m) |
| Fit classes | 2.2 applied and listed per mating pair |
| Strength | The hooks, the skin, the head floor and the collar at the 45 N case as 3.7; any change of section recomputed |
| Hat and hub cup | The hat exported at the nominal seat and at -0.4, -0.2, +0.2 and +0.4 mm (one named parameter) [brief 10.8]; the hole patterns from G1 |
| Mass | Each made part within 15 % of 7.4, or explained |
| Lower lid | The joint of 3.9 present in the assembly (hub top, lugs, well rim, chimney, magnets at r 32.1, Hall element at r 32.1 and z 11.0); nothing of the drum touches the nut or the glass; the LOCK arrow on the drum top |

### 8.3 Firmware job (`proto/firmware/`)

| | |
|---|---|
| **Inputs** | 5.5, 5.6, 5.10, 5.11; the board job's net table; firmware 0.4 and its host harness; R6 sections 7 and 8 and `R6_motor_calc.py`; **R10 and `research/R10_mcf8316a_regs.h`** for the driver |
| **Outputs** | P1 firmware 1.0 for the ESP32-C3 (Arduino core); the register tables for both motors; the host harness with the new scenarios; a bench manual of the console commands; a flashing and recovery page for the guide |

| Acceptance check | Pass |
|---|---|
| Builds | Compiles for the ESP32-C3 with no warnings in its own files; the host harness passes |
| Rules | Each row of 5.10, each rule of 5.11 and each constant of the heat table has a harness scenario that fires it and checks the action and the log line; no driver transfer happens while the motor is commanded to run |
| Battery limit | In the harness the battery current never exceeds the pack setting's limit by more than 5 % for more than 1 s at any cell voltage from 3.0 to 4.2 V |
| Pack settings | The three settings change the limits as 5.11 item 5; the setting survives a restart and is printed at start |
| USB | The fan never starts with USB present |
| Balancing | The routine reproduces `R6_motor_calc.py`'s self-test: 39.4 mg at 255 degrees |
| Log | Every field of 5.11 item 8 once a second; a stop writes all temperatures; the flash log survives a power cut |
| Start-up | The self-test of item 12 names a missing chip or an open probe in plain words |
| Safety | The fan cannot be commanded with the Hall level high, the thermostat open, a fan-board or exhaust probe open, the FG/nFAULT line low, or the cell over its stop temperature; no automatic restart after a heat stop; a watchdog test restarts a hung loop with the fan off |

### 8.4 Guide job (`proto/docs/`)

| | |
|---|---|
| **Inputs** | Section 6; 2.4 and 2.5; the CAD job's pictures; the firmware job's bench manual; the lower-lid definition's assembly section |
| **Outputs** | The founder's illustrated guide for the whole lid: shopping list with links, checks on arrival with tables to fill in (R6 section 10 for the motors), bench steps, assembly steps, first power-on, balancing, heat test, gas test rules, fault finding |

| Acceptance check | Pass |
|---|---|
| Completeness | Every step of 6.2 to 6.7 present, each with its tool, a picture and its check; every screw of 2.5 used exactly once; every bought part of 2.4 used or named as a spare; the cook's page: lift by the head only, "if the drum does not turn, hold the basket", the LOCK arrows |
| Safety first | The first page says: no high gas flame; no lithium pack over a flame; the meter check before every first pack connection; safety glasses for every run of the bare wheel |
| Plain words | Written for a mechanical-engineering student; every electronic term explained where it first appears |
| No soldering | No step asks for a soldering iron or a crimp tool; the fall-back controller's page says clearly that it needs six solder joints and who can make them |
| Dry run | A second reader follows the guide against the CAD assembly and reports every step that cannot be done as written |

---

## 9. Decisions for the lead, and what is not confirmed

### 9.1 Decisions (accepted by the lead, brief 10.8 item 1)

The lead accepted D-1 to D-24 as recommended, with the additions in brief 10.8. The table states each as it now stands; "2.1" marks what the correction of revision 2.1 changed inside an accepted decision.

| No. | Matter | As accepted |
|---|---|---|
| D-1 | Neck diameter | 56 |
| D-2 | Head height and floor | 17.6 to the ring; floor recessed for a 1.0 aerogel disc, 0.5 silicone ring, 0.5 aluminium plate; swell room 1.4 (1.34 over the tape). 2.1: the top is a 1.5 ring on bosses with the cap 0.2 under it (3.6) |
| D-3 | Which pack cooks | First cooking tests on the Jauch pack (if 10.34 mm or thinner). The USE pack for induction only and short cooks until measurements allow more |
| D-4 | Head heat and the battery current limit | 2.0 A; 1.6 A while the cell is above 50 C |
| D-5 | High | Accepted short of 6 L/s for P1 |
| D-6 | Signal cable | Six wires; 2.1: wire 5 is the speed command (pulse signal), wire 6 the speed pulses wired-AND with the driver's fault flag; the bus is used only at standstill (5.5) |
| D-7 | Sensor wires across the seam | No strut in the seam; service channel and taped groove |
| D-8 | Intake sensor | Probe board M-E04 under the deck, plugged into the Hall board [brief 10.8] |
| D-9 | Spare probe sockets | One (E2-J7), used for tests only |
| D-10 | Hall switch position | 2.1: r 32.1, element z 11.0 (brief 10.8: r 32.1, z 11.5 or lower), field 1.47 × at the worst |
| D-11 | Exhaust sensor position | Under the top skin 5 mm inboard of the seam's entry |
| D-12 | Motor seat | Machined to the measured motor; **one named parameter, the hat exported at the nominal seat and at -0.4, -0.2, +0.2, +0.4 mm** [brief 10.8] |
| D-13 | Mass | About 1.42 kg accepted for P1 with 3.0 mm glass (now 1.45 with the lid's revision 3); the 1,300 g target stays the product's |
| D-14 | Wheel B | 13 blades, exit 60 degrees |
| D-15 | Height margin | Nominal 127.6; worst 132.98 (2.1, with the lid's 4.226); 3.0 or 3.2 mm glass ordered first |
| D-16 | How the hat is held | Four nylon pilasters (2.1: at 34, 163, 209.4, 348.5 degrees), sponge pads, sealant bead |
| D-17 | Fresh-air seal and how the drum sits | 2.1: sponge on r 35.5 to 37.0 with its sheet chosen at assembly; the drum centred by teeth on the hooks |
| D-18 | Drum foot | z 0.30 |
| D-19 | Columns near the wheel | Noise risk accepted; 2.1: 7.0 mm (columns at r 51.2 with 1.3 walls round the nuts) |
| D-20 | Top of the head | One frosted polycarbonate ring; a nylon button cap; no metal |
| D-21 | Both-side assembly | Accepted |
| D-22 | The fall-back speed controller | Pads; six solder joints by someone with an iron |
| D-23 | Heat test with the dummy pack | Fed at the pack terminal from the bench supply; 2.1: the gas tests too (the fan supply cannot be fed from USB) |
| D-24 | Heat rules | **The gas study's values as one table of firmware constants** (5.11); **a buzzer on the head board**; **no paraffin and no battery tray** in the first build; foil tape and the aerogel floor as defined; the 55 C pack for induction only; **glass-fibre filter media on both hobs, no charged media**; the head-heat model with the gas study's outside heat transfer (5.9) [brief 10.8] |

**Open for the lead (new at 2.1).** (1) The gas tests are fed at the pack terminal, not "through the USB-C socket" as 10.7 item 3 words it: the fan's supply switch takes its power from the battery rail, which USB does not feed when no cell charges [PWR-1]; please confirm. (2) Brief 10.7's sentence "speed and faults are read from the driver over I2C" is replaced by brief 10.8 item 4 (pulse signal and FG at speed, bus at standstill); nothing else in the brief needs a change.

### 9.2 Not confirmed

Nothing in this document has been built or measured. Beyond that general statement, these specific facts are unchecked and each has an owner:

| No. | Fact | Who checks, and when |
|---|---|---|
| U-1 | The motors: every dimension of R6 section 10, the hole patterns, the lead exit, the magnet grade (N52SH is the maker's statement), resistance and no-load current | Founder, gate G1 |
| U-2 | The packs: plug polarity, thickness, lead gauge, continuous discharge current, PTC hold current, temperature limits, protection trip values | Founder, gate G2 |
| U-3 | MCF8316A: the register set of R10 for a 7 pole-pair motor at up to 1,400 Hz; whether bus traffic to the other chips while it runs disturbs it; whether an unpowered driver's DRVOFF and FG pins clamp | Bench (6.3 E3, E6) |
| U-4 | TPS61088Q1 current-limit resistor for about 3 A; TPS259621 limit resistor, clamp and retry variant | Board job |
| U-5 | PicoBlade: header and plug sizes (8.75 × 3.6 × 7.6 for five circuits is an estimate from the pitch), 105 C rating, the cable assemblies' part numbers, lengths and wire rating, the pin order of a bought cable, availability through JLC | Board job; founder at gate G4 |
| U-6 | WAGO 2060: stock of the two-pole type, body sizes | Board job, on the day |
| U-7 | Every LCSC number and stock figure; the buzzer part | Board job, gate G4 |
| U-8 | ESP32-C3-MINI-1-H4X: the antenna keep-out for the front D-zone; the antenna's range | Board job (G6); first power-on |
| U-9 | TMAG5231: depth of its sensing element (0.2 above the board taken), release point | Board job |
| U-10 | A 150 C thermistor in 0402 in JLC's library | Board job |
| U-11 | KSD9700 at 130 C in a 20 × 7.4 × 3.6 can: size, reset temperature, whether the case is live; TS-1187A travel and static load rating; LED heights 0.8 | Founder, 6.2; board job |
| U-12 | JLC: MJF tolerances on these parts, a 1.5 mm bead-blasted polycarbonate ring, two-sided assembly on a 1.0 mm four-layer board, Type II anodising with masked threads and bore, **M2 tapped holes at JLCCNC** (R1 6.3 recalls M2.5 and up; fall-back: through holes and M2 nuts) | CAD job and board job in their quotes |
| U-13 | Nylon's strength at 130 C (10 MPa taken) | Pull tests, 6.2 |
| U-14 | Silicone sponge forces (9 N at the seal, 1.1 N at the pads), aerogel sheet conductivity (0.021 W/mK taken) and dusting, thermal pad conductivity, foil tape's adhesive rating, the lever splice's 0.14 mm² rating | Founder on arrival; the heat test |
| U-15 | Every pressure, speed, power and temperature of sections 4 and 5; the gap coefficient at 1.4 mm | The first run (6.5), the heat test (6.6) |
| U-16 | The fan's direction and the blade geometry are CAD V4's; wheel B has never been modelled | CAD job; the first run |
| U-17 | Gas: the air round the head and the outside heat transfer are models of still air [gas] | The gas test (6.7) |
| U-18 | The lower-lid numbers used here (section 3.9 and `P1_r2_lid_numbers.json`) | If they change, `P1_r2_checks.py` is re-run; it reads the lid's tolerance and masses from the file |
| U-19 | The paths of the cables (to 5 mm) and the slack they leave | CAD job |
| U-20 | Both definitions use BP-50 and BP-51 for different parts | Purchase-list job renumbers one set |

### 9.3 Files

| File | What |
|---|---|
| `proto/docs/P1_architecture_r2.md` | This document |
| `proto/docs/P1_r2_checks.py` | Every computable number, asserted; prints the tables. `python3 proto/docs/P1_r2_checks.py` (add `--quiet` for the count only) |
| `proto/docs/P1_r2_figs.py` | Draws the sketches from the same table of dimensions |
| `proto/docs/fig/arch_stack.svg`, `arch_drum.svg`, `arch_neck.svg`, `arch_head_x.svg`, `arch_head_y.svg`, `arch_boards.svg`, `arch_harness.svg` | The sketches |
| `proto/docs/review/P1_r2_reply.md` | The reply to the two checks, one row per finding |
| `proto/docs/P1_r2_lid_group.md`, `P1_r2_lid_numbers.json` | The lower lid (not this document's) |
| `proto/docs/P1_airpath_check.py`, `proto/research/R3_motor_sizing.py`, `proto/research/R6_motor_calc.py`, `firmware/host_test/e1_rev3_calcs.py` | Models that the check script imports |

---

## 10. Revision record (revision 2.1)

Every finding of the fit check (`docs/review/P1_r2_check_fit.md`, 43 findings: 4 blockers, 23 major, 16 minor) and of the power check (`docs/review/P1_r2_check_power.md`, 26 findings: 2 blockers, 10 major, 14 minor), in turn. The evidence, with numbers, is in `docs/review/P1_r2_reply.md`; the check script asserts the corrected numbers.

Besides the findings, this revision applies brief 10.8 (decisions accepted with their additions, section 9.1; the joint to the lower lid, 3.9; the driver's footprint, circuit and bus rules, 5.3 to 5.6; the heat rules as one table, 5.11; the head-heat model with the gas study's outside heat transfer, 5.9) and reads the lower lid's revision 3 (its numbers file: tolerance 4.226, masses 1,202 / 1,374 g).

**Counts:** 67 findings right and corrected (one of them left open to the board job: FIT-32, the head board's front D-zone against the antenna keep-out); 1 partly right (FIT-40); 1 refuted (FIT-02: the brief's current text keeps the clockwise lock). No rule of the brief was weakened.

| Finding | Verdict | What changed |
|---|---|---|
| FIT-01 (blocker) Socket J4 on the 205 degree pilaster | Right; corrected | Pilasters; new script check of straight socket faces against the pilasters (3.5, 5.3) |
| FIT-02 (blocker) Lock direction of 10.8 sweeps a lug through the intake probe | Refuted | No change of layout; the text cites 10.8; LOCK arrows added (3.2, 3.3, 6.4 D6) |
| FIT-03 (blocker) Guard dia 73.9 in a printed recess r 37.0 | Right; corrected | Guard dia 73.3; ring of 0.5 silicone under its rim (2.3, 3.2) |
| FIT-04 (blocker) Hub cup bore H7 closed by anodise | Right; corrected | Drawing notes: bore and every thread masked; Type II; NO bead blasting on hat, cup and clamp ring; arrival check of the bore (2.2, 2.3, 3.4, 6.2) |
| FIT-05 (major) Back plate 0.76 mm from the crowned skin | Right; corrected | Wheel, cup, hat seat z values; clearance table on sum and root-sum-square; feeler steps A5, B4 (3.4, 6.4) |
| FIT-06 (major) Push-in terminals 0.40 under the head floor | Right; corrected | Board z 30.6 to 31.6; pilasters z 27.0 to 28.6; sockets keep 3.6 under the board (3.4, 3.5, 5.3) |
| FIT-07 (major) Thermal pad not squeezed | Right; corrected | Hat drawing: boss 0.10 to 0.20 above (post tops - 0.5); 0.6 pad also bought (2.3, 3.4) |
| FIT-08 (major) Button cap held between switch and ring with no gap | Right; corrected | Cap and ring redesigned; board slots; script checks of tab play and travel (3.6) |
| FIT-09 (major) Worst-case height 133.15 to 133.35 | Right; corrected | Height chain rebuilt on the ring; cap arrival check; script asserts both (3.1, 6.2) |
| FIT-10 (major) Packs have less room to swell than the brief asks | Right; corrected by a gate | G2 rule; recess depth a checked size; pack table restated (3.6, 6.2, 7.1) |
| FIT-11 (major) Three stacked pads on the cell sensor press on the pack | Right; corrected | RT2 and TH1 at (18, -2) and (18, +2), one pad each (5.2, 6.4 C4) |
| FIT-12 (major) Fresh-air seal narrow, drum not centred, squeeze wide | Right; corrected | Sleeve, seal, hooks, D1 step, smoke check (3.2, 6.4, 6.5) |
| FIT-13 (major) No radial location of the drum halves; lip clearance 1.39 not 1.94 | Right; corrected | Sleeves (also FIT-17); clearance computed as a true distance; R-25 (3.2, 3.4, 7.2) |
| FIT-14 (major) Seam 13.04 against 13.0 with printed walls | Right; corrected | Seam, arrival check, R-8 wording (3.2, 6.2) |
| FIT-15 (major) Guard holes 4.0 over the magnets | Right; corrected | Guard drawing (2.3, 3.2) |
| FIT-16 (major) Machined parts in printed holes at 0.15 per side | Right; corrected | Fit class R; hat, skin, wheel (2.2, 2.3, 3.4) |
| FIT-17 (major) Column screws can bottom; lid carried through hot nylon | Right; corrected | Screws, sleeves, stubs dia 8 (2.5, 3.2) |
| FIT-18 (major) Head-floor spacers as long as their printed bosses | Right; corrected | BP-58 shims, C1 step, 6.2 boss heights (3.6, 6.2, 6.4) |
| FIT-19 (major) Only one thermostat body fits | Right; corrected | BP-12, hat seat, 6.2 (2.4, 3.4) |
| FIT-20 (major) Socket J7 corner inside notch N1 | Right; corrected | Board outline, slot, thermostat route (5.3) |
| FIT-21 (major) Skin hole and groove let exhaust into the neck | Right; corrected | Step D5; R-14; 6.5 (3.3, 6.4, 7.2) |
| FIT-22 (major) Plugs jam in the holes they pass | Right; corrected | Holes, kidney slots, steps B6 and C1 (3.3, 3.6) |
| FIT-23 (major) Plugs point into the service channel's inner wall (probable) | Right; corrected | Channel; 8.2 cables check (3.2, 3.3, 8.2) |
| FIT-24 (major) Light ring 1.2 thick and held at two places | Right; corrected | Ring, posts with M2 nuts, LEDs (2.3, 3.6) |
| FIT-25 (major) Printed walls under 1.0 mm | Right; corrected | Cap, posts, column heads (3.2, 3.6) |
| FIT-26 (major) Wheel held by countersunk M2 in hot nylon | Right; corrected | New part M-FW05; hub ring 1.0 (2.3, 3.4) |
| FIT-27 (major) Jauch pack may not connect (gauge, length) | Right; corrected | BP-52, BP-63, C3 (2.4, 6.4) |
| FIT-28 (minor) Head-post nuts never fitted | Right; corrected | C0 (6.4) |
| FIT-29 (minor) Cable stowage and lengths | Right; corrected | 3.8, 5.5 (3.8) |
| FIT-30 (minor) Tools not listed; push buttons not in the steps | Right; corrected | 6.1, 6.4 (2.4, 6.1) |
| FIT-31 (minor) Zone height limits below R8's part heights | Right; corrected | 5.2, 5.3 (5.2) |
| FIT-32 (minor) E1-J5 inside the antenna keep-out | Right; open to the board job | 5.2, 7.1, 8.1 (5.2) |
| FIT-33 (minor) Hall-board pocket fit and leak window | Right; corrected | 2.3, 3.3 (3.3) |
| FIT-34 (minor) Guard trapped with zero clearance | Right; corrected | 3.2 (3.2) |
| FIT-35 (minor) M2 lengths, G1, countersinks into the bore | Right; corrected | 2.4, 3.4 (3.4) |
| FIT-36 (minor) Hat post threads through the flange; thermostat land | Right; corrected | 3.4 (3.4) |
| FIT-37 (minor) Numbers wrong but not decisive | Right; corrected | 3.2, 3.5, 3.6 (3) |
| FIT-38 (minor) 6.5 needs a Hall board after D2 sealed it | Right; corrected | 6.5, 5.11 (6.5) |
| FIT-39 (minor) 10.8 items missing: 45 N, wear, LOCK, buzzer | Right; corrected | 3.7, 3.2, 5.2 (3) |
| FIT-40 (minor) USB-C notch and the PH socket's room | Partly right; corrected / refuted | 3.6, 5.2 (3.6) |
| FIT-41 (minor) Spreader slots and end stops | Right; corrected | 3.6 (3.6) |
| FIT-42 (minor) Hook feet at z 1.45 pressed | Right; corrected | 3.2 (3.2) |
| FIT-43 (minor) Foil tape over the kidney slots | Right; corrected | C1 (6.4) |
| PWR-1 (blocker) USB bench mode cannot power the fan | Right; corrected | Bench mode removed; 5.11 item 10; 6.7; 9.1 (5.2, 5.11, 6.7) |
| PWR-2 (blocker) Charger TS shares RT1 | Right; corrected | TH1; 5.10 (5.2, 5.10) |
| PWR-3 (major) Driver addressed over I2C while running | Right; corrected | 5.5, 5.6, 5.11 items 2, 3 (5.11) |
| PWR-4 (major) Heat model assumes foil on the whole underside | Right; corrected | BP-31, C1, 3.5, 5.9 (5.9) |
| PWR-5 (major) 2 A limit is an estimate; hardware lets 3.2 to 5 A through | Right; corrected | 5.3 U2, 5.10, 5.11 item 4 (5.11) |
| PWR-6 (major) 2.0 A on the Jauch pack unconfirmed | Right; corrected | 5.11 item 5, G2 (5.11) |
| PWR-7 (major) Gas minutes use the old coefficients | Right; corrected | 5.9 gas table, plain words 8, 6.7 (5.9) |
| PWR-8 (major) 115 C hat stop above the 105 C parts | Right; corrected | 5.3, 5.8, 5.11 (5.8) |
| PWR-9 (major) Fall-back controller outside the interlock | Right; corrected | 5.3, 6.3 (5.3) |
| PWR-10 (major) Balancing sample rate folds the blade tone onto 1x | Right; corrected | 5.11 item 11 (5.11) |
| PWR-11 (major) Buck needs 22 ohm or 47 uH; its loss not counted | Right; corrected | 5.3, 5.7 (5.3) |
| PWR-12 (major) No rule on the head board's temperature | Right; corrected | 5.10, 5.11 (5.11) |
| PWR-13 (minor) Back plate in series with the gap | Right; corrected | 5.8 (5.8) |
| PWR-14 (minor) Wire lengths 150 mm in the model | Right; corrected | 5.9 (5.9) |
| PWR-15 (minor) Thermal pad not squeezed | Right; corrected | 3.4 (3.4) |
| PWR-16 (minor) Hat sensor reads the board | Right; corrected | 5.3, 5.8 (5.8) |
| PWR-17 (minor) No acceleration limit | Right; corrected | 5.11 items 2, 4 (5.11) |
| PWR-18 (minor) No deceleration or anti-surge | Right; corrected | 5.11, 6.3 (5.11) |
| PWR-19 (minor) 9.0 V tolerance | Right; accepted and stated | 5.3 U2 (5.3) |
| PWR-20 (minor) On gas some heat rules are dead | Right; corrected by D-24 | 5.11 table (5.11) |
| PWR-21 (minor) nFAULT not brought to the controller | Right; corrected | 5.3, 5.5 (5.5) |
| PWR-22 (minor) Run-on stop near the USE pack's cut-out | Right; corrected | 5.10 (5.10) |
| PWR-23 (minor) Cable insulation rating | Right; corrected | BP-54, G4 (2.4) |
| PWR-24 (minor) Charge currents of the old design | Right; corrected | 5.2 (5.2) |
| PWR-25 (minor) Small control points | Right; corrected | 5.6, 5.11, 9.2 (5.11) |
| PWR-26 (minor) Two pack connectors in parallel | Right; corrected | 5.2, 5.10 (5.2) |
