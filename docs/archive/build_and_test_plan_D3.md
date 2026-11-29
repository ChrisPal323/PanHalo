# PanHalo V2: Build and test plan

**Document E3, revised for spec D3. Monday 23 November 2026 (Week 0).** For the founder.

Built from the binding lead decisions (`docs/V2_lead_decisions.md`, sections 1 to 9), spec revision D3 (`docs/V2_design_spec.md`), the cost authority `docs/BOM_and_cost.md` with `docs/bom_prototype.csv`, `docs/electronics.md`, the prototype firmware `firmware/panhalo_proto/panhalo_proto.ino` (version 0.3), the research reports (R01-R02, P01-P04, K03-K14), the CFD runs (`analysis/cfd`, including the final-geometry runs in `analysis/cfd/final/final_results.md`), the 1-D model (`analysis/model`), the D3 sizing script (`analysis/spec_v2/v3_spec_sizing.py`) and CAD v3 (`cad/out_v3`).

**What D3 changes for you (lead sections 8 and 9).**
- **The cartridge is now a flat mini-pleat disc with up-flow** (lead 9.2): a flat round pleat pack, field Ø132 in a Ø140 frame, pleats 10 mm deep at 2.5 mm pitch, 0.110 m² gross and 0.099 m² net, potted to an ember-orange cap whose top is the air-wash slot floor. The radial pleated cylinder is gone. You make test cartridges by cutting a disc from a donor mini-pleat panel, or by pleating a flat strip on a simple comb, and potting it into a printed ring and cap. [§10: frame Ø146, field Ø138.]
- **The basket is Ø148** with a flat tray (2 mm raised lip, underside at z −36), a plain 3 mm band at the top and an 11.5 mm perforated band. Fumes go down a 3.6 mm gap round the filter frame, turn in under the pack and rise through it. [§10: replaced by the stepped basket, see below.]
- **No check-skirt** in the baseline (lead 9.2). The run-on handles the fan-off heat soak. The skirt is only an optional experiment.
- **The dome is the taller R 172 glass** (66 mm rise) and food headroom is a hard 30 mm on every pan (lead 8.1). Test T18 checks it with a go/no-go gauge block. [§10: one seat plane for all pans.]
- **Four pan sizes**: 10, 11, 12 and 12.5 in. Donor rims cover 10-12 in; the 12.5 in seat is tested with a cast silicone ring (lead 9.7).
- **Rev B fan** (lead 9.7): a printed Ø80 wheel on a small outrunner with a sensorless ESC is the planned route; a taller swap-in cap (+14 mm) that takes the Same Sky 7530 is the fallback, so Rev B never waits on the wheel. Rev B electronics run tethered from the Rev A box until the in-head board arrives.
- **The Delta bench blower is a required purchase** (lead 9.7). The anemometer is optional.
- **Temperatures and the cell** (lead 9.4, 9.5): step-up at 85 °C exhaust; fire trip provisional at 150 °C, rate trip armed only above 120 °C; no gas cooking with the fire stop enabled until the gas test has set the thresholds; dummy cell first; live-cell tests abort at 55 °C; charging only at 5-43 °C; discharge cut-off 65 °C.
- **Medium is a firmware set-point** between 3.6 and 4.0 L/s (lead 9.3). The prototype starts at 3.65 L/s. Test T9 now has an explicit step that sets it for 45 dBA.

**Lead section 10 arrived while this revision was being written (23 November, binding; it supersedes sections 8 and 9 where they differ).** It answers the final-geometry CFD with a new interior and exterior:
- one seat plane for all four pans at z −73 (the 10 in seal fin about 7 mm longer), so the lid sits the same height on every pan;
- a stepped basket: a solid Ø148 drum down to z −36, a solid flange from r 64 to 74, a perforated cone with the mesh from (r 64, z −36) to (r 60, z −43), and a solid dish floor; 30 mm of food headroom under the dish and 37 mm under the flange on every pan;
- a wider cartridge (frame Ø146, pleat field Ø138, pack still z −21 to −31, about 0.108 m² of media) whose frame seals on a ledge in the basket: no annular down-gap;
- an air-wash nozzle: the cap ends in a lip at r 76 with a 2.0 mm exit set by 12 small ribs touching the glass (jet about 4 m/s at Medium, about 9 Pa more fan pressure);
- a one-drum puck with a 5 mm shadow-gap inlet and one 4 mm outlet seam at z +19 to +23, aimed 10-20° up;
- pre-authorised fallbacks, the last one a ring of 12-16 holes through the dome at r 118;
- a mass target of 1,100 g and a hard limit of 1,120 g once the 10 in fin is extended.

**Spec D4 and CAD V4 do not carry section 10 yet, so this plan still uses the spec D3 sizes and numbers. Steps marked [§10] will change when they are released.** Two section-10 prototype rules apply now and are in this plan: the timed dome-sweep fog test on Rev A before the basket and cap are frozen (10.7; T5), and the fallback hole ring drilled in the PC dome and taped shut, so that it can be tried the same day (10.4, 10.7; 3.4 D).

**How to use it.** Section 0 is this week. Section 1 is the safety rules. Section 3 is the build, in the order you will do it. Section 4 is the tests. Section 5 is the calendar, budget and risks. Section 6 lists problems found in the spec and its sister documents.

**Honesty.** Every performance number in this plan is an estimate until you measure it. Quote smoke capture as a range (about 65-85 % of smoke mass per pass) and odour as about half per pass. Never "eliminates".

**Tags.**
- [WEB P0x] or [WEB R0x]: seen on the web in that report (web-confirmed).
- [recalled]: from a knowledge report or memory, not checked online.
- [unverified]: no source.
- [est.]: a calculated estimate. [calc]: arithmetic done for this plan.
- [CFD]: from the reviewed CFD runs: steady, axisymmetric models in still air (no draughts, no tilt, no condensation). The final-geometry runs have the older section-8 radial cartridge inside the basket, not the D3 flat disc or the section-10 stepped basket. [CAD v3]: from the CAD run that carries the D3 parts.

Prices and line items live in the prototype BOM: `docs/BOM_and_cost.md` section 3, and `docs/bom_prototype.csv` (IDs such as G0-20 or RB-19). This plan gives stage totals only (5.4).

**The most important open finding.** The CFD on the final geometry shows the fresh air leaving the slot and turning straight down into the basket band: a 100 % short circuit. The dome air is then replaced only every 28 s, not about once a second, the dome air is mostly steam (dew point about 90 °C, a qualitative figure), and the glass runs at 103 °C mean, 118 °C maximum [CFD, section-8 basket, reviewed; the dome-side flow applies to D3, lead 9.2]. Outside, about 91 % of the exhaust is drawn straight back into the fresh-air gap (lead 10.1; the CFD review corrected the first figure of 73 %). Spec D3 calls this Issue 1; lead section 10 sets the fix to be proved. **Your first Rev A test (week 3) is a timed fog test of the dome sweep** (T5; lead 10.7).

**Plain labels** (lead 8.7). This plan uses these names:
- **Fresh-air inlet**: the lower gap all the way round the foot of the puck (the spec's "make-up shadow gap"). It replaces V1's ring of 16 holes.
- **Clean-air outlet**: the upper gap round the puck (the spec's "exhaust reveal").
- **Air-wash**: fresh room air goes down through the hub and is blown outward along the inside of the glass. It is meant to sweep down over the food and be pulled in through the side band of the basket, down a narrow gap round the filter, in under the filter, up through it, and up the chimney through the carbon to the fan. [§10: the fumes enter through the basket's lower perforated step instead, from below and inboard of a solid flange, with no gap round the filter.]
- The fan removes more air than can leak in, so the dome stays under slight suction (about 13 Pa at Medium 4.0 L/s; 11 Pa in the final-geometry CFD) and every gap leaks inward.
- **Design intent, not yet shown:** the air under the dome (about 5 litres with a 12.5 in pan) is replaced about once a second at Medium. With 0.3 g/s of steam from the food the dome air would then have a dew point of about 47 °C and about 30 % relative humidity, against 86-97 °C under a plain closed lid [est., spec 6.3]. The final-geometry CFD does not show this yet (see above).

**Speeds.** Low / Medium / High = 3.0 / 4.0 / 6.0 L/s of room air (lead D5, 9.3). Medium is a firmware set-point, tunable from 3.6 to 4.0 L/s so that Medium meets 45 dBA at 1 m. The estimate reaches 45.0 dBA at 3.69 L/s; the prototype firmware starts at 3.65 L/s (`MEDIUM_LPS_DEFAULT`). There is no Auto mode (lead §3). The firmware still steps up one speed by itself when the exhaust passes 85 °C, runs on to cool a hot lid, and stops the fan on the fire trip.

**References.** "spec 9.3" means spec D3 (`docs/V2_design_spec.md`), section 9.3. "lead 9.2" means the lead decisions, section 9.2. "electronics A9" means `docs/electronics.md` section A9. "BOM RA-30" is a row of `docs/BOM_and_cost.md`.

---

## 0. This week (Week 0: 23-29 November)

Do these in order. Thanksgiving is Thursday 26 November and December parcels are slow, so order everything with a lead time now.

1. **Send the glass RFQ today** to four lid factories, to get two written answers (section 3.5).
2. **Send the other week-0 RFQs** (spec 0.1, 9.4). Send part drawings only, never the assembly (item 9).
   - Filter OEM (BOM RB-13): a **flat round mini-pleat disc**: pleats 10 mm deep at 2.5 mm pitch, F9/E10-low glass media between PET scrims, the perimeter potted with polyurethane or silicone rated 140 °C or more to an ember-orange PP-GF30 cap with a chimney, and the Ø66 × 22 mm 200 cpsi carbon honeycomb in the chimney (lead 9.2). [§10] Give the section-10 sizes, not D3's Ø132 field in a Ø140 frame: frame Ø146, pleat field Ø138, pack z −21 to −31, the frame's lower outer edge sealing on a ledge in the basket, and the cap ending in a nozzle lip at r 76 with 12 small ribs (lead 10.2). Say the drawing follows from CAD V4. Ask whether the frame must be flame-retardant or metal (lead 9.8). Also ask for at least 1 m² of F9/E10-low glass media and of E10 glass for your own tests (BOM G0-07, G0-08): you need it in week 2.
   - Fan OEM: the D3 acceptance points of spec 5.1: at least 113 Pa at 5.1 L/s, at most 4,850 rpm and 2.8 W (Medium 4.0 L/s, clean, hot); the High and gas points; **noise at most 45 dBA at 101 Pa and 4.7 L/s** (the 3.65 L/s set-point); a 120 °C rating (lead 9.4); the balance speed. [§10] Lead 10.2 adds about 9 Pa at Medium for the nozzle: tell the fan maker the pressure points will be re-issued with spec D4.
   - Stamping house: the rim's stainless trim band now. [§10] Hold the basket RFQ until CAD V4 draws the stepped basket of lead 10.2 (solid Ø148 drum, flange, perforated cone, dish), then send it with the finish order bead-blast, weld, electropolish, passivate (lead 9.8).
3. **Order the Gate 0 and Rev A lists** (3.1, 3.2; line items in the BOM).
   - The **Delta BFB1012VH-AF00 bench blower** (G0-20) is required (lead 9.7).
   - **Donor mini-pleat panels** (G0-22): buy one first and measure it (3.1 F). No web report has found a panel with the right pleat depth [unverified].
   - **Neutral-cure high-temperature silicone** for potting (G0-23, RA-35), not RTV108 (3.1 F).
   - Order two **170 °C thermostats** (RB-10) with the Rev A list: Rev A needs one before its first hot cook (T16), and the BOM lists them only under Rev B.
   - Spares of what breaks or wears: two 7530 blowers (RA-05), two 92 mm hole saws (one kept for plastic only), extra honeycomb blocks, extra media.
4. **Order the Rev B long-lead items now**: the clear polycarbonate (PC) dome (RB-01), the outrunner and ESC sets (RB-20), Smooth-Sil 940 or SORTA-Clear 37 for gaskets and the 12.5 in rim ring (RA-34), heat-set inserts, a second set of thermocouples. Order the printed wheels (RB-19) as soon as the 7-blade wheel and its hub are drawn (3.3).
5. **Buy the safety kit** before any hot or lithium work (section 1).
6. **Book the makerspace**: an enclosed printer with a hardened nozzle that reaches 310-340 °C (for PPS-CF), a drill press that runs slowly, a slip roll if there is one. Ask for its winter-break hours and its rules on student IP.
7. **Find your smoke-safe spaces**: a window for the rig exhaust; a room where the room-level smoke test (T7) will not set off a building alarm; a gas hob you may use (not a portable butane stove).
8. **Firmware.** Version 0.3 already follows lead §3 and 9.3-9.7: one button, three segments on a 24-pixel ring, Medium at 3.65 L/s with the `m<L/s>` command, fire stop at 150 °C or 5 K/s above 120 °C, sensor fault to High, 30Q discharge stop at 65 °C, the 55 °C abort event, the outrunner-ESC fan profile and the log-only mode for the gas test. **It has never been compiled for the XIAO** (electronics A12.6): compile it this week and fix what the first compile reports. Add the one missing test hook, the scripted typical cook (4.0), or run T11 by hand on a timer.
9. **Patent**: book the patent attorney (lead §6). Until the provisional is filed:
   - no public photos or video of V2;
   - a one-page confidentiality note for every user tester and panelist;
   - drawings to suppliers show only their own part.

---

## 1. Safety rules

These apply to every stage. Tests repeat their own limits.

| Hazard | Rule |
|---|---|
| **Lithium cell** (lead 9.5; electronics A11) | Never solder to a cell. The 30Q is a flat-top cell, always used with its 1S protection board rated 5 A or more (RA-10, RA-11). A 5 A fuse within 50 mm of the cell positive and the resettable 72 °C cut-off (SC72AAA) are in place from the very first power-up. XT30 pack connectors, never JST-PH (lead 9.6). At least 1 mm of insulation between the cell and any board. Charge only when you are there, on a tile or metal tray, in a lithium charging bag, away from the hob. Never charge a cell below 2.5 V, outside 5-43 °C, dented, or with a torn wrap. **Dummy cell first in every new thermal situation** (first hot cook, gas, fan-off): an 18 × 65 mm aluminium slug with a thermocouple, never a dead or discharged Li-ion cell. Fan-off abuse tests use the dummy only. **Abort any live-cell test at 55 °C cell surface**: firmware 0.3 logs `CELL_55_ABORT_TEST` there and blinks the lit segments red; it stops discharge at 65 °C (30Q profile) or 58 °C (35E profile). The protected 35E is for cold bench work only (rated to 60 °C). No TP4056/DW01 or MT3608 boards in the fan path (spec 5.3.3). If a cell vents: tongs, a metal pot with a lid, outdoors if safe, ventilate, do not breathe the fumes (K08 §8.7). |
| **Hot surfaces** | The stainless mule reaches about 115-125 °C in a soak and stays hot for 20 minutes [K09 est.]. If the air-wash short-circuits, the final-geometry CFD puts the glass at up to 118 °C inside and 115 °C outside, and the tray at about 177 °C, over a 230 °C pan [CFD]. Oven mitts; label it HOT; cool it on a trivet. Lift any lid by the grip head only. |
| **Glass** | Safety glasses and cut-resistant gloves for every glass test (shock, drop, fragmentation, slip torque). Tape the glass and work inside a large cardboard box. Never thermal-shock polycarbonate or annealed glass. Never drill, cut or grind tempered glass. |
| **Hot oil and fire** | No deliberate oil fires at home. Oil never above 250 °C (thermocouple in the oil), never unattended. Within reach: a metal lid or baking sheet, a fire blanket and a class K (wet-chemical) extinguisher [recalled]. Never water on oil. Working smoke alarm. The flare test (spec S3) is lab-only (4.20). |
| **Gas hob** (lead 9.4) | **No gas cooking with the fire stop enabled until the gas-stove test (spec A3, T10 step 4) has set the thresholds.** The A3 gas run itself: fire stop in log-only mode (`ALLOW_GAS_SURVEY_MODE = true` and the serial command `gasA3`; it ends at the next reset), the 170 °C thermostat in the fan supply as the only fire cut, the dummy cell, a second person at the hob with the fire kit, never on the PC dome. Set `ALLOW_GAS_SURVEY_MODE` back to false and upload again afterwards. Flame inside the pan base. CO alarm in the room. Ventilate. Never put a large pan and lid on a portable butane-cartridge stove: the cartridge can overheat [recalled]. |
| **Polycarbonate dome** | Fan on, induction or electric only, pan at 230 °C or less, never unattended. If the fan stops (fault, low battery, USB), turn off the heat and lift the lid off with oven gloves: with the fan off it reaches 120-140 °C and sags (K10). After a fire stop or a flame, turn off the heat and leave the lid on, even if the PC distorts. **The short circuit may make the PC run hot**: the final-geometry CFD puts glass at 103 °C mean and 118 °C maximum inside at Medium on a 230 °C pan [CFD]. So the first hot run on any PC dome uses a 180 °C pan, with thermocouples on the PC near the hub (r about 60), at mid-radius (r about 100) and at the edge where it meets the rim; go to 230 °C only if the PC stays below 100 °C. **Stop if the PC passes 110 °C anywhere.** Clean with mild soap and water only. |
| **Rotating parts** (3.3) | A printed wheel spins up the first time inside a closed clear guard box, with safety glasses, nobody standing in the plane of the wheel. Every wheel gets a proof spin before it goes into a puck. Hold the ESC throttle at zero while you power up: an RC ESC can start the motor as soon as it sees a throttle signal. Never stop a wheel by hand. The Delta bench blower is an 18 W fan with an open inlet: fingers and sleeves clear. No gloves, loose sleeves or loose hair at the drill press. Clamp every workpiece: a hole saw grabs thin sheet and spins it. |
| **Laser sheet** | A line laser of 5 mW or less, 532 nm goggles, beam below eye level, nobody else in the room. Never laser-cut polycarbonate. |
| **Dust, solvents, silicone** | Glass-fibre media, cut mini-pleat panels and carbon dust: nitrile gloves, long sleeves, P2/N95 mask, glasses; cut outdoors or under extraction; vacuum or wipe with a damp cloth, do not sweep or blow. Isopropyl alcohol (IPA): small amounts, ventilated, no flame. Let potting silicone cure in a ventilated place. |
| **Smoke alarms** | Never disable a building alarm. Vent the rig outdoors. Run smoky room tests only where they are allowed. |
| **Food** | Food cooked under a prototype with printed parts in the drip path is for you only, or the bin (K09 §8.5). The printed cartridge caps and frames sit below the glass. Odour panelists smell; they do not taste. |

---

## 2. The path at a glance

| Stage | What you get | Weeks | Ends at |
|---|---|---|---|
| **Gate 0** | Filter rig with the Delta bench blower and your V1 blower; flat mini-pleat test cartridges (donor-panel discs and hand-pleated glass-media discs); measured fan curves; a media choice | 0-2 | G0, end of week 2 |
| **Rev A** | Works-like mule: stainless basting cover, printed hub/nut/deck/puck, 7530 blower, laser-cut Ø148 basket, flat cartridge, tethered electronics | 1-4 | GA, start of week 4 |
| **Rev B fan** | Printed Ø80 wheel on an outrunner with a sensorless ESC, balanced and proof-spun on the bench (planned route); the 7530 under a taller cap as the fallback | 1-3 | GA |
| **Rev B** | Looks-like, works-like: clear PC dome, printed puck and grip head, electronics tethered from the Rev A box, 12.5 in rim ring; then moved onto a tempered-glass sample | 4-8 | GB, week 8 |
| **Glass samples** | RFQ to four lid factories; 5-10 samples from two | 0-7 | G1: answer week 2, samples weeks 4-7 |

At week 8 you decide whether this is the prototype you are happy with, and freeze it for tooling quotes (spec 9.4). Section 5.3 says what that means. The freeze also needs the air-wash fix of lead section 10 to meet its success criteria (lead 10.5) in the CFD fix study and in your T5 fog test.

---

## 3. Build

### 3.1 Gate 0: filter test rig and test cartridges

**Goal.**
- A rig that measures flow, pressure drop (Δp) and single-pass particle capture of flat media and of full cartridges, repeatable to ±5 % in Δp and ±5 points in efficiency (spec F0).
- At least four flat mini-pleat test cartridges built to the D3 geometry.
- Measured curves for your V1 blower, the Delta bench blower and the 7530.

**Parts** (prices in the BOM document)

| Part | Use | Tag |
|---|---|---|
| Delta BFB1012VH-AF00 blower (97 × 33 mm, 12 V, 1.5 A, 18 W, 486 Pa shut-off, 60 dBA), **required** (lead 9.7; BOM G0-20). P01 lists the -AF00 grades as 3-wire (tach and lock signal), so set its speed with the supply voltage (7.0-13.2 V) and the rig's throttle gate. Its own 12 V supply of at least 2 A, or the bench supply (G0-02); never on the cell | Bench suction. Your V1 blower cannot reach the High-speed pressure (spec 4.4) | Blower [WEB P01; price not seen]; supply [recalled] |
| Sanyo Denki 9BMB12P2K01 (alternative; needs 12 V 4 A) | Bench suction | [WEB P01] |
| Your V1 blower | Quiet low-flow source: about 3.9 L/s cold through the full stack, the Low and Medium cold-equivalent points, not High (spec 4.4). Measure its real curve, frame and wheel | 97 × 33 class [P01 est.] |
| Sensirion SDP810-500Pa ×2 (G0-03) plus one SDP810-125Pa (RA-38) | Nozzle Δp, filter Δp, dome pressure, leak checks | [recalled K03, K10] |
| 2 × Plantower PMS5003, or 2 × Sensirion SPS30 (same model for both; G0-05) | Upstream and downstream particles | [recalled K03, K10] |
| Raspberry Pi Pico (the BOM lists a XIAO RP2040, G0-04; the Pico is easier here because it brings out both I²C buses and both UARTs) | Rig logger | [recalled K08] |
| INA219 breakout (RA-23) in the fan supply | Fan electrical power (the firmware does not log it) | [recalled K08] |
| Hot-wire anemometer, Testo 405i class (RA-45), **optional** (lead 9.7) | Cross-check of the nozzle calibration; borrow one if you can | [recalled K10] |
| PETG filament (cold fixtures, G0-06); PPS-CF or PAHT-CF (cartridge caps, frame rings; RA-25, RA-26) | Duct, nozzles, holders, combs, rings, caps | Bambu PAHT-CF / PPS-CF data [WEB P04] |
| F9/E10-low glass microfibre media between PET scrims, at least 1 m² (G0-07) | Media test and hand-pleated cartridges | [unverified]: request samples (section 0) |
| E10 glass media (G0-08) | Media test | [unverified] |
| Levoit Core Mini-RF compatible (third-party) replacement filter 2-pack, charged "H13" composite media (G0-09) | Media test | [WEB P02] |
| VXB MERV 13 filter media roll, optional (G0-19) | Low-grade reference | [WEB P02] |
| **Donor mini-pleat panels** (G0-22): flat mini-pleat panel filter, pleat depth 10-12 mm, pitch about 2-3 mm (17 to 25 pleats over 50 mm), face at least 140 × 140 mm, glass-fibre media preferred; ×3 | Test cartridges (route A in F) | [unverified]: P02 found no panel with these numbers; look among replacement filters for small panel-type air purifiers and measure one before you buy more |
| **Neutral-cure (alkoxy or oxime) high-temperature RTV silicone**, rated 140 °C or more on its data sheet (G0-23, RA-35) | Potting the pack into the ring and the ring to the cap | [unverified]; part and price not scouted |
| Momentive RTV108 (G0-13) | Rig joints and the basket band seam only, **never filter media**: K06's auditor recalls it as an acetoxy cure, whose acetic acid would load the carbon and taint odour tests | Part [WEB P04]; cure chemistry [recalled] |
| Activated-carbon honeycomb blocks 100 × 100 × 50 mm, 200 and 300 cpsi (G0-10, G0-11) | Carbon plugs | [WEB P02] |
| FDA silicone sheet 1/16 in, 60A (RA-32); silicone cord 1/8 in (RA-33) | Gaskets, G4 lip, G5 bead, plug band | [WEB P04] |
| K&J Magnetics N42SH disc D41SH (RA-20) | Cartridge interlock | [WEB P04] |
| 2-3/4 in (70 mm) bi-metal hole saw (RA-03; leaves about a 66 mm plug, check the kerf), or a diamond core bit about 70 mm outside (check the bit's inside diameter before buying) | Honeycomb plugs | [recalled K06 B9] / [unverified] |
| 30-60 L clear storage tote with lid; small 5 V fan; incense cones; canola oil; small stainless cup; hot plate | Aerosol box and sources | [unverified] |
| 0.01 g scale with at least 200 g capacity (G0-16) | Cartridge loading, balance masses | [recalled K03] |
| 99 % isopropyl alcohol | Media discharge | [unverified] |
| Polyethylene film or packing tape | Release surface for potting (silicone does not bond to it well) | [unverified] |

**Tools.** Printer with a hardened nozzle (CF filaments), drill press, fine-tooth saw, long serrated knife, deburring tool, multimeter, soldering iron, hot plate, kitchen oven checked with a thermocouple, caulking gun or 20-60 mL syringe, flat spatula, bone folder, 1 mm steel rod.

#### A. The rig

Layout (suction; room air enters at the left):

```
room air -> TOTE (aerosol source + mixing fan) -> NOZZLE -> duct: upstream PM sensor, tap p1
         -> TEST SECTION (flat-sheet holder, or cartridge box)
         -> tap p2, downstream PM sensor -> THROTTLE (sliding gate)
         -> BLOWER (Delta BFB1012VH or V1) -> hose out of the window
```

1. Print a Ø100 mm duct in short flanged sections. PETG is fine; the rig runs cold. Seal each flange with a 1/16 in silicone gasket and four screws.
2. Print three long-radius inlet nozzles. Sand the inside smooth to 400 grit.
   - **30 mm throat** for cartridges and fans, 2-8 L/s: about 11 / 17 / 20 / 45 / 80 Pa at 3 / 3.65 / 4 / 6 / 8 L/s [calc, Cd 0.97].
   - **12 mm throat** for flat sheets: about 6 Pa at 0.34 L/s, which is 5.3 cm/s through a Ø90 sample [est.].
   - **5 mm throat** for leak checks.
3. Mount the nozzle in the tote wall, inlet inside the tote. Measure nozzle Δp between the tote and a ring of four 1 mm static taps at the throat.
4. Tote: a small 5 V fan stirs the air. One Ø50 open port lets room air in. The aerosol enters through a metal tube.
5. Put each PM sensor **inside** the duct on a printed sled, so its own fan sees the same pressure on both sides. Bring the cable out through a sealed grommet. Keep each sensor at least three duct diameters from the test section.
6. Taps p1 and p2: 1 mm holes in the duct wall, half a diameter before and after the test section. The second SDP810 reads p1 − p2.
7. Throttle: a printed sliding gate before the blower. Delta speed from its supply voltage; V1 speed from its supply voltage.
8. Exhaust: a hose out of the window, or into a fume hood. Never into the room.

#### B. The rig logger

- Pico, one CSV line per second over USB: `t_s, Q_noz_Pa, Q_Lps, dP_test_Pa, dP_split_Pa, PM1_up, PM25_up, PM1_dn, PM25_dn, T_air, RH, V_fan, I_fan, P_fan`.
- The two SDP810s have the same I²C address: put them on the Pico's two I²C buses. The INA219 shares one bus (it has its own address).
- The two PM sensors use the Pico's two UARTs.

#### C. Calibration

1. **Bag in a box** (primary, needs no anemometer): a thin bag inside a rigid box of known volume, on the blower outlet; time it from flat to full. A 50 L bag fills in 10 s at 5 L/s (K04 §8.1). Do it at three flows and fit the nozzle's discharge coefficient Cd.
2. If you have the anemometer (optional, RA-45): traverse a printed Ø50 calibration duct (2 m/s at 4 L/s; the anemometer is poor below about 0.5 m/s) at 10 points on two diameters, at three flows. Expect the two methods to agree within 5-10 %.
3. If the measured Cd differs from 0.97 by more than 5 %, check the nozzle surface and the taps before trusting it.
4. Calibrate the 12 mm nozzle the same way over its range.

#### D. Flat-sheet holder

- Two printed flanges clamp the sheet between 1/16 in silicone rings, Ø90 exposed.
- A coarse printed grid (80 % open) on the downstream side stops the sheet bulging.
- Leak check: clamp an aluminium-foil disc and set 60 Pa across the holder. Use the **5 mm** nozzle for this, read on the SDP810-125Pa (zero it first): it must read 0.2 Pa or less, which is a leak of about 0.01 L/s, 3 % of the 0.34 L/s sheet flow [est., Cd 0.9]. The 12 mm nozzle cannot see a leak this small.

#### E. Cartridge box

The Ø140 cartridge in its Ø148 basket does not fit a Ø100 duct, so it gets a housing that copies the inside of the dome.
- A sealed box about Ø200 × 120 mm (printed, or a stiff food container).
- Its lid is a printed **well plate** that copies the hub well: Ø70.4 bore, three L-slots, room for the G4 lip seal on the chimney, and the **six posts at r 58** that the cap is pulled up against in the lid (spec 7.3). Print the posts so the cap's top face sits where it does under the glass.
- The basket hooks onto the cartridge cap; the pair hangs from the well plate by the chimney bayonet, as in the lid. Air enters the box from the upstream duct, crosses the basket band and mesh, goes down the gap round the frame, turns in under the pack, rises through the media, collects under the cap and leaves up the chimney through the honeycomb into the downstream duct.
- Tap p1 moves to the box wall.
- **Split taps** (for T3 and the spec's CFD-7 check): a 1 mm tube through the tray centre into the dirty plenum, and one through the cap at about r 50 into the clean plenum, each sealed with silicone. The SDP810s then read three parts of the path: box to dirty plenum (band, mesh, down-gap and U-turn), dirty to clean plenum (the pack), clean plenum to the duct (turn into the chimney and the honeycomb).

#### F. Test cartridges (flat mini-pleat disc, lead 9.2) [§10]

[§10] Lead 10.2 widens the cartridge to a Ø146 frame with a Ø138 pleat field (about 0.108 m²), seals the frame's lower outer edge on a ledge in the basket (no down-gap), and ends the cap in a nozzle lip at r 76 with 12 ribs. The recipe below does not change; the sizes do, once spec D4 and CAD V4 give them. Until then, build to D3, and buy donor panels with a face of at least 146 × 146 mm so the same panels serve both.

**Geometry** (spec 3.2 rows 27-33; CAD v3 `cad/out_v3/stl/cart_cap.stl`, `cart_chimney.stl`, `cart_frame.stl`; ignore `cart_botcap.stl` and `check_skirt.stl` if they are still in that folder: they are left over from the radial version).
- **Cap** (ember orange): its top is a cone from (r 42, z −13.5) to (r 74, z −17.5): the air-wash slot floor. It lands on the nut's six posts at r 58 (z −15.5 there). An outer skirt runs down to about z −21 and turns in to meet the frame; the G5 bead sits on the skirt where the basket hooks on.
- **Chimney**: wall r 33.5 to 35.0 (OD 70.0 against the Ø70.4 well bore), honeycomb Ø66 × 22 mm from z −15.5 to +6.5, three bayonet ears at z −11.5, G4 lip seal at about z +1.5, the interlock magnet in the top rim. The chimney foot is 5.5 mm above the pack.
- **Frame**: Ø140 ring (wall at r 69 to 70), z −21 to −31, with comb bars that hold the pleat spacing (production: moulded combs, no hot-melt beads).
- **Pack**: straight parallel pleats, field Ø132, pleats 10 mm deep (z −21 to −31), pitch 2.5 mm, about 53 pleats across, mouths about 1.4 mm; 0.110 m² gross, 0.099 m² net.
- **Potting**: the pack perimeter is potted into the frame and the frame to the cap skirt. This is the only seal between dirty and clean air.
- **Plenums**: dirty plenum under the pack, z −31 to −35 (4 mm in lead 9.2; 4.65 mm to the tray top in CAD v3); clean plenum a wedge under the cap cone, 6.5 mm at the chimney, 3.5 mm at the edge of the field.

**Make at least four.**
- two donor-panel discs (route A) for fit, flow and pressure; one of them is the sacrificial "smoke" cartridge for visualisation (fog and incense load a cartridge). A donor panel's media is probably a charged synthetic (identify it in T2): if so, it also stands in for the charged media in the F1 comparison;
- two hand-pleated discs (route B) of the chosen glass media: one for loading (T12), one reference. Efficiency and life come from these.
- If the glass media has not arrived by week 2, build Rev A's cartridges from donor panels so Rev A is not held up, and add the glass ones later.

Wear the dust kit for every cutting step: glass media and cut panels shed fibres. Only scrim-covered glass media goes into anything that cooks (K09).

**1. Print the ring and the cap.** PPS-CF, or PAHT-CF, annealed (the cap sees 74-81 °C in use and 120-130 °C in a 60-minute fan-off soak; hot-side parts are rated 120 °C continuous, lead 9.4). Not PETG or PLA. Dry the spool, anneal a coupon first and scale for the shrink you measure.
- Ring: OD 140.0, 10 mm tall, wall 1.2-1.6 mm (the extra goes inward). Two comb bars across its bottom face, 3 mm wide, at about one third and two thirds of the diameter, running across the pleats. For a hand-pleated pack, give the bars teeth about 1.0-1.2 mm thick at 2.5 mm pitch, 2-3 mm deep, that sit in the pleat valleys; for a donor pack, plain bars (its own beads or threads hold the pitch). Print two loose bars of the same kind for the top face.
- Cap and chimney: from the CAD v3 files, as one print or two parts bonded with the potting silicone. Print the skirt and the chimney with solid walls (at least four perimeters, 100 % infill below the cone): a printed wall that leaks lets dirty air bypass the filter. Add a ledge inside the chimney at z −15.5 so the honeycomb plug cannot slide down into the 5.5 mm clean plenum. Add the G5 groove on the skirt and the magnet pocket in the top rim. A notch in the skirt takes the basket's drive tab (3.2 F).
- Paint the visible outer rim of the cap ember orange with a heat-rated paint if you want the look. No paint on the cone (the slot floor) or inside.

**2a. Route A: cut a disc from a donor panel.**
1. Measure the panel: pleat depth, pitch (count the pleats over 50 mm), media thickness, what holds the pleats (glue beads or threads). Cut a sample for T2.
2. Mark a Ø134 circle (about 1 mm of each pleat end will be buried in the potting; the open field stays about Ø132). Clamp the panel between two printed plates with a Ø134 hole, so the pleats cannot splay.
3. Cut round the plate with a long serrated knife or a fine-tooth saw, short strokes, outdoors. Do not crush the pleat ends.
4. **Pleat depth.** 10 mm pleats fit as drawn. A 12 mm panel gives about 20 % more media but takes 2 mm from the plenums: make its ring 12 mm tall, centred on z −26 (z −20 to −32), shorten the cap skirt by 1 mm, keep the tray at z −36 (the 30 mm headroom does not move), and note the thinner plenums when you compare T3 with the estimates. A different pitch changes the media area roughly as 1 / pitch: note it.

**2b. Route B: pleat a flat strip on a simple comb.**
1. **Cut the strip**: 140 mm wide and about 1.15 m long (56 pleat pitches × 2 flanks × 10.1 mm [calc]). That is about 0.16 m² per cartridge, so 1 m² of media makes about six.
2. **Score the folds**: print a scoring guide with a notch every 10.1 mm. Crease each line over a 1 mm rod with a bone folder, alternating faces. Glass media cracks at a sharp fold, not at a round one.
3. **Fold the accordion** loosely by hand.
4. **Pleat on the comb**: print a flat PETG plate about 150 × 150 mm carrying straight parallel ribs 1.0-1.2 mm thick and 4 mm tall at 2.5 mm pitch (about 57 ribs). Press the accordion onto it so each rib enters one valley. Put a second identical comb on top, ribs into the other valleys, and clamp the two at 10 mm pack depth with corner spacers. Now the pack is a flat block 140 × 140 mm with straight, evenly spaced pleats.
5. **Fit the comb bars**: lift off the top comb, set the printed ring over the block on its bottom comb bars (teeth in the valleys), lay the two loose bars on top with their teeth in the top valleys, and tack them to the ring with a dot of potting silicone. Let it skin for an hour.
6. **Cut round**: cut the block along the inside of the ring wall with the serrated knife, leaving about 1 mm of pleat inside the potting annulus (Ø134).

**3. Pot the pack into the ring.** Silicone with a neutral cure only (alkoxy or oxime), rated 140 °C or more (lead 9.2). Two-part polyurethane potting compounds are typically rated 80-110 °C, some 120 °C (K06 [recalled]), below that rating.
1. Lay the ring, bottom face down, on polyethylene film on a flat plate. Centre the disc with three printed spacer clips.
2. **First lift**: fill the annulus between the disc and the ring to half its depth (about 5 mm). Work the silicone into every pleat end with the spatula: each channel end must be closed for about 3 mm. Run a finger fillet where it meets the ring. Cure 24 h (a one-part silicone cures from its open surface inward, K06).
3. **Second lift**: turn it over and fill the other half the same way. Cure 24-48 h. Press a pin into a test bead from the same tube: if it is still soft inside, wait.
4. Hold it to a light: every pleat end buried, no bubbles or channels in the potting line.

**4. Pot the ring to the cap.** Set the ring's top edge onto the step at the bottom of the cap skirt. Run a bead of the same silicone round the joint inside (the clean side, through the chimney before the plug goes in) and outside. Cure 24-48 h. The joint must be straight and level: the frame's bottom sets the dirty plenum (lowest point of the comb bars about 3.65 mm above the tray top, CAD v3).

**5. Bake and air.** 2 h at 60-70 °C, then at least 48 h in moving air before any carbon or odour test (K06).

**6. Honeycomb plug.**
- Saw 22 mm slabs (and one 16 mm slab for the carbon comparison, lead D4) from the 50 mm block, channels running through the thickness.
- Core each slab to Ø66 with the 70 mm hole saw or the core bit: dry, slow, vacuum at the cut, outdoors, mask on.
- A band of silicone cord round the plug seals it snugly in the chimney, so you can swap 200/300 cpsi and 16/22 mm plugs. It sits on the z −15.5 ledge: check that the 5.5 mm clean plenum under the chimney foot is clear.
- Dry plugs for 2 h at 100 °C before weighing [recalled practice]. Expect about 26 g per 22 mm plug at 0.35 g/cm³, more for a denser grade (spec 5.2, P02).

**7. Magnet and seals.** Bond the N42SH disc into the chimney-rim pocket with the potting silicone. G4: silicone cord in a groove round the chimney at about z +1.5, about 0.4 mm interference in the Ø70.4 bore. G5: silicone cord in the skirt groove.

**8. Leak-check every cartridge** (on the rig; plug out).
- **Frame, joint and cap**: stretch cling film over the whole underside and tape its edge to the bottom rim of the ring. Air can now enter only through the ring wall, the ring-to-cap joint and the cap skirt. Connect the chimney to the downstream duct through the well plate. With the 5 mm nozzle, set 50 Pa across (about the pack's Δp at Medium, hot). A nozzle reading of 12 Pa or less means a bypass of 0.08 L/s or less, 2 % of Medium [calc, Cd 0.9]. Above that, find the leak with a smoke pencil and re-seal.
- **Potting line (scan)**: remove the film. Mount the cartridge in the open well plate so its underside is in room air, and run the rig at Medium flow. Hold a smoke pencil or incense stick 5 mm under the potting line, moving slowly all the way round, then under the middle of the pack. The downstream PM sensor jumps at a leak far more than under sound media. Mark and re-seal any spot that reads more than twice the mid-pack reading.

**9. Record** each cartridge: ID, route, media, pleat depth and pitch, net field diameter, mass with and without its plug, leak-check readings.

**Time.**
- Rig: 3-4 days (print 1-2 days, assemble and wire 1 day, calibrate half a day).
- Donor-panel cartridge: about 1.5 h of work plus two potting lifts and the ring-to-cap joint (24-48 h each). Hand-pleated: about 4 h the first time, about 2 h later, plus the same cures. Print the rings and caps in batches.
- Honeycomb plugs: 1-2 h.

**Done looks like.**
- Rig repeatable within ±5 % on Δp and ±5 points on efficiency (T1).
- Empty-rig particle ratio between 0.95 and 1.05 after swapping the sensors.
- At least four cartridges, each leak-checked under 2 %, with pack and path Δp logged on the split taps.
- Curves for the V1 blower, the Delta and the 7530 (T3).
- A media recommendation for lead decision D3, the particulate grade (T2).

### 3.2 Rev A: works-like mule

**Goal.** A hot-capable opaque lid with the real hub/nut interface, Ø148 basket, flat cartridge, air-wash slot and electronics, driven by the catalog 7530 blower. It answers flow, pressure, containment, temperature and loading questions before any glass exists. It is **not** a noise or runtime sign-off: the 7530 is louder than the target wheel and draws about twice the design fan power. At full speed it moves about 3.9 L/s hot through the D3 stack: Low and the 3.65 L/s Medium, **not** 4.0 L/s hot and **not** High (spec 4.4).

**Parts** (prices in the BOM document)

| Part | Tag |
|---|---|
| 12 in stainless basting / melting cover (for example the Blackstone 12 in round cover), about 5 in deep (RA-01) | [WEB P04] |
| Alternative dome: Thunder Group ALPC002 13-1/4 in aluminium wok cover (lower) | [WEB P04, partly confirmed] |
| 3-5/8 in (92 mm) bi-metal hole saw and arbor (RA-02); cutting oil | [recalled; spec 4.4] |
| Same Sky CBM-7530BF-150-493-22 (12 V, PWM + tach) ×2 (RA-05). If not stocked: -150-493-20 or -140-454-20 (no PWM wire: control speed by supply voltage) | [WEB P01]; US stock of -22 not seen |
| 304 stainless, 0.76 mm (0.030 in), laser-cut by SendCutSend: Ø148 tray disc, band strip, inlet guard (RA-30) | [WEB P04]; price unverified |
| 304 woven cloth, 40 × 40 mesh, 0.010 in wire (0.38 mm opening) (RA-31) | [WEB P04] |
| Stainless pop rivets, 3.2 mm | [unverified] |
| Walfos universal glass lid (ASIN B087F5ZXF8) ×2 (RA-04): silicone-rim donor and the "plain lid" test arm. It fits 10/11/12 in pans only, not 12.5 in | [WEB P04, partly confirmed] |
| PPS-CF filament (hub, nut, 7530 adapter deck, cartridge caps; RA-25) and PAHT-CF (puck shell, head, neck; RA-26) | [WEB P04] |
| CNC Kitchen M3 heat-set inserts (RA-28); ball-nose spring plungers for the bayonet detent (RA-29) | [WEB P04] |
| Electronics (electronics A3; BOM RA-06 to RA-24, RA-46): bare flat-top Samsung 30Q ×2 with a 1S protection board rated 5 A or more each (RA-10, RA-11); protected Samsung 35E for cold bench work only (RA-09); Keystone 1043 holder (RA-13); Adafruit bq24074 charger #4755; Pololu U3V70F12 (12 V for the 7530 or the ESC) and U3V70F5 (5 V logic); Seeed XIAO RP2040; ATH10K1R25 glass-bead exhaust NTC; two 10 k cell NTCs; Bourns SC72AAA 72 °C resettable cut-off; 5 A fuse and holder (RA-18); XT30 pack connectors; Adafruit NeoPixel 24-pixel RGBW ring (RA-21); 16 mm pushbutton; INA219; high-side fan-supply switch parts (RA-46) | Mostly [WEB P03]; the protection board, Hall switch and P-MOSFET are not scouted [unverified] |
| Hall switch for the cartridge interlock (RA-19) | [unverified] |
| 170 °C normally-closed bimetal thermostat (RB-10; order with Rev A) | [unverified]: P03 only confirmed a 65 °C KSD9700 |
| Aluminium dummy cell, 18 × 65 mm (RA-12) | [recalled K08] |
| Thermocouple logger, glass-braid K thermocouples, IR thermometer, UMIK-1, charging bag, USB-C power meter (RA-36 to RA-42) | [recalled] |

**Tools.** Drill press or low-gear drill, MDF for a backing buck, clamps, deburring tool, files, step drill to 10 mm, rivet gun, mallet and a Ø145 mm pipe or wooden form, feeler gauges, soldering iron, current-limited bench supply, multimeter.

#### A. Cut the dome

1. Remove the handle: grind off its rivets or spot welds. A centre handle comes out with the hole.
2. Measure the cover: diameter, sheet thickness, and its profile from r 40 to r 80 mm with a printed contour template. You need the slope at r 46-78 in step C4.
3. Make a backing buck that supports the crown from inside: two layers of 18 mm MDF, a 200 mm disc sanded to the crown's curve, on a block or stack tall enough to reach up inside the cover (it is about 5 in deep). Set the dome **crown-up** over the buck, so the saw cuts down through the crown with the buck right under the cut. Clamp the buck to the drill-press table and the cover's lip to the table or the buck. Thin stainless chatters and grabs when unsupported.
4. Find the centre with three chords. Drill the pilot.
5. Cut the 92 mm hole at **40-60 rpm**. That is 10-20 m/min at the teeth, right for a bi-metal saw in 304 (K10 audit).
   - Most drill presses do not go below 200-300 rpm. Use a low-gear hand drill with its side handle, or a variable-speed press.
   - Plenty of cutting oil; firm, steady feed. Let it cut. If it rubs, 304 work-hardens and the saw burns.
   - Back out every 10-15 s to clear chips.
6. Deburr and file the hole smooth.
7. Instrument holes, with the step drill:
   - two 3 mm pressure taps at r about 80 and 110 mm, each with a barbed fitting in a silicone grommet;
   - three 6 mm thermocouple pass-throughs with silicone grommets.
8. Rim: a strip of 3-5 mm high-temperature silicone sheet or split silicone tube round the lip, so it seals on your test pan. Kapton tape holds it for the first tests. Or fit the Walfos rim if it seats.

#### B. Flow pan (cold tests only)

A cheap pan you will not cook in, sized so your dome seats on its rim (about 30 cm, 12 in, for the 12 in cover; check by trial before you buy), with a 32 mm hole in its floor and the printed 30 mm nozzle sealed underneath. It stands on three blocks. With the fresh-air inlet taped shut, every litre the fan moves comes in through the nozzle, so you can map fan duty to flow (T3). Build it in week 1: the gas pre-survey uses it too.

#### C. Hub, nut and mule adapters

PPS-CF, annealed. Geometry from CAD v3 (`hub.stl`, `nut.stl`).

1. Print a test coupon first: 30 mm of the 4-start thread (hub and nut), a section of the Ø70.4 well bore with one L-slot, and one bayonet lug. Anneal it, measure the shrink, and scale the critical diameters before printing the real parts.
2. Print the hub flange-down, axis vertical. Threads and bore come out round, and the lugs lie along the layers.
3. Print the nut flat face down, posts up. CAD v3 has not drawn the nut's locking tab yet (lead 9.8): until it does, mark the nut and hub with a paint line and check it after every hot run.
4. **Mule adaptation: the cover is not the glass.** The hub and nut are drawn for 3.0 mm glass on an R 172 sphere, sloping 15.5° at the hole and 19° at r 56. The air-wash slot is 6.5 mm high at r 42, 6.1 mm at the posts (r 58) and 3.7 mm at the exit (r 74) (spec 3.2 row 26). Its roof from the nut lip (which meets the glass at r 65.7, CAD v3) to the exit is the glass underside, sloping 22.6-25.5° there; its floor is the cartridge cap cone. The cover is thinner and its slope differs (step A2). Print two mule-only parts so the slot heights stay as drawn:
   - a spacer ring between G1 and the cover that makes up the missing glass thickness;
   - a slot-roof ring under the cover, from r 62 to about r 78 (a few mm past the r 74 exit), that copies the underside of the R 172 glass.
   After assembly, check the slot heights at the posts and at the exit with feeler gauges, and record them. (Lead 9.2 says "about 4 mm" at the exit; the drawn cone gives 3.7 mm, spec Issue 7. Build 3.7 mm for the D3 cap.) [§10] Lead 10.2 replaces the open exit with a nozzle: the cap's lip at r 76 with a 2.0 mm gap set by 12 ribs that touch the glass (the slot stays 4 mm or more upstream). With ribs on the cap, the slot-roof ring must copy the glass underside out to about r 80.
5. Gaskets G1/G2: cut from 1/16 in (1.6 mm) silicone sheet. Lead 9.8 asks for 1.5-2 mm gaskets to take glass waviness, so this matches. Check that the nut still reaches its hard stop: the stop sets the preload, never the torque.
6. There is no check-skirt (lead 9.2). If you later run it as the optional experiment, cast a 0.35-0.5 mm silicone flap for the slot exit and log every run with it as "skirt in".

#### D. Deck and puck around the 7530

PPS-CF; PAHT-CF only for electric and induction runs. You draw the 7530 adapter deck; the interface is fixed by the spec. [§10] Lead 10.3 turns the production puck into one drum (z 0 to +27) with a 5 mm shadow-gap inlet and one 4 mm outlet seam at z +19 to +23; on the mule, keep the 7530's outlet at least that far above the inlet and aimed 10-20° up.

| Interface | Value (spec) |
|---|---|
| Bayonet | 3 hooks onto the hub lugs at r 52-56, spaced 115/120/125°; push 2 mm, turn 30°; detents at both ends; release torque 0.5-1.0 N·m (7.2) |
| Deck seal G3 | Silicone lip at r 36.5-37.5 on the well rim at z +3.7 (cast lip, or cord in a groove) |
| Fresh-air inlet | At the puck foot, r 61.5; effective height 6.5 mm, about 25 cm² |
| Fan inlet | Bellmouth eye Ø52 with an R6 lip; the 7530 inlet seals on a silicone gasket over it |
| Inlet guard | 304 perforated, Ø4 holes, at least 4.5 mm below any blade (spec 3.2; CAD v3 has 3.8 mm); laser-cut at 0.76 mm |
| Interlock | Hall switch on the deck, 2-4 mm from the chimney magnet |
| Exhaust sensor | Glass-bead NTC in the clean air just ahead of the 7530 inlet; leads in glass-fibre or silicone sleeving (electronics A7) |
| Fire cut | 170 °C thermostat clipped hard against the metal guard ring, in series with the fan supply |
| Test tap | A boss in the deck with a tap into the fan-inlet plenum (for T3) |

Mule notes:
- The 7530 is 30 mm thick, so the mule puck is tall. Duct its side outlet to an open band at least 10 mm above the fresh-air inlet, aimed up and away from it. The reviewed final-geometry CFD found about 91 % of the exhaust drawn back into the inlet gap on the section-8 puck (lead 10.1; spec Issue 2 still quotes the first figure, 73 %): log TC1 at the inlet on every hot run.
- Print the hooks as separate PPS-CF pieces lying flat and screw them to the deck, so the hook load runs along the layers. An upright printed hook carries the lid's weight across its layers.

#### E. Grip head

A printed head on a neck at production height. It holds the dummy cell with a thermocouple at mid-length, a thermocouple in the head air (TC8; firmware 0.3 has no third NTC channel), the button and the light ring. The electronics stay tethered (step G).

#### F. Basket (stainless only below the glass; no printed parts there) [§10]

[§10] Lead 10.2 replaces this basket with a stepped one: a solid Ø148 drum down to z −36, a solid flange r 64-74 at z −35/−36, a steep perforated cone lined with the two-layer mesh from (r 64, z −36) to (r 60, z −43), and a solid dish floor (top z −42, underside z −43). Build the D3 basket below first: T5 needs it as the "as drawn" case. Build the stepped basket from the CAD V4 flat patterns when they are released (the cone is a rolled, riveted annular sector of perforated sheet).

**Sizes** (lead 9.2; spec 3.2 rows 32-36; CAD v3 `basket.stl`): Ø148 outside in production (0.35 mm sheet); a plain 3 mm band at the top (about z −19.5 to −22.5); an 11.5 mm perforated band (z −22.5 to −34; Ø3.0 holes on a 4.5 mm hexagonal pitch, about 40 % open [calc]) with the two-layer mesh sleeve inside; a flat tray with a 2 mm raised lip, underside at **z −36**. It hooks onto the cartridge cap skirt with about 0.25 mm clearance; the filter frame then sits 3.6 mm inside the basket wall. That gap is the down-gap the fumes go down before they turn in under the pack. There are no standoff dimples in the tray: the cartridge hangs on its cap and its lowest point is about 3.65 mm above the tray top (CAD v3).

**Prototype allowance.** The prototype is 0.76 mm sheet (the thinnest SendCutSend stocks) with 0.25 mm-wire mesh.
- Keep the **inside** of the top band at the production size, about Ø147.3, so it hooks onto the printed cap skirt as drawn. The outside is then about Ø148.8.
- Two layers of the thicker mesh are about 1.0 mm against about 0.72 mm in production. They leave about 2.65 mm clear round the frame instead of 2.9 mm: a little more down-gap loss. Measure the gap and note it in T3. (Or find 40-mesh with about 0.18 mm wire, as in the spec [unverified source].)

1. Order from SendCutSend at 0.76 mm (RA-30):
   - a tray disc about Ø146.5 (a sliding fit inside the band) with three or four tabs;
   - a band strip about 475 mm long (465 mm, π × 148.1, the mid-thickness circumference, plus a 10 mm overlap) and tall enough to put the tray underside 20.5 mm below the cap's top face at r 58 (that is z −36, spec 3.2; take the exact height from CAD v3), with three spring tabs at the top edge, plain metal for 3 mm under them, an 11.5 mm perforated field (Ø3.0 holes, 4.5 mm hex pitch), and 2 mm of plain metal at the bottom: the tray's raised lip.
2. Roll the band round a form about 2-3 mm smaller than the band, for springback (slip roll, or pipe and mallet). Rivet the overlap with three stainless pop rivets; seal it with RTV108, let it cure, then bake 2 h at 120-150 °C before you cook under it (K09; spec 4.4).
3. Mesh sleeve: two layers of 40-mesh, about 12 × 460 mm, rolled inside the band over the perforated field, held by small tabs and a thin RTV108 bead at the ends. The 0.38 mm opening is under the about 0.9 mm flame-trap limit (spec 5.2).
4. Fold the tray tabs and rivet the tray inside the bottom of the band.
5. Bend one top tab into the notch in the cap skirt, so twisting the basket turns the cartridge (spec 7.3). The other tabs clip over the G5 bead.
6. Passivate in citric acid (K09), rinse, dry. (Production order: bead-blast, weld, electropolish, passivate, lead 9.8.)
7. **Build check**: hook the basket on a cartridge and measure from the cap's top face at r 58 down to the tray underside: 20.5 mm ± 0.5 [calc from spec 3.2]. This is what keeps the 30 mm of food headroom on glass (T18).

#### G. Electronics: tethered first (K08 stage A; electronics A9, A10)

All electronics and the cell sit in a pod on the counter. A 300-500 mm silicone-wire umbilical runs to the fan and sensors on the lid. The dummy cell sits in the head.

1. Follow electronics A9 stages 1-5 on the bench supply, with no cell anywhere. Stage 1 checks every module alone and **records the 12 V boost's output with EN low**.
2. **True off (lead 9.6).** If that output is above about 1 V, the boost passes the cell voltage through when disabled. Fit the high-side P-MOSFET switch (RA-46; electronics A4) in its supply, driven from the same enable node, so every interlock gives a true off. No cooking test until electronics A9 stage 5 step 7 passes: in OFF with the supply at 4.2 V, the fan does not turn at all.
3. Hardware interlocks, with the microcontroller in reset, in its bootloader and removed: no fan without a cartridge (Hall), no fan with USB power present, the 170 °C thermostat in the fan supply (electronics A9 stage 4).
4. Battery lead: holder + → 5 A fuse within 50 mm → 72 °C cut-off → XT30. Check polarity at the connector with a meter before it meets the charger.
5. Load firmware 0.3 with `CELL_TYPE` and `FAN_TYPE` set to match, and confirm the 1 Hz CSV.
6. Insert the cell (electronics A9 stage 6). First charge while you watch, on a tile or tray, in the charging bag (stage 7).
7. Fault checks with the NTC test plugs (stage 8): level, rate and sensor-loss fire stops at the 0.3 thresholds, the latch across a reset, the sensor fault to High, the cell stops, and `gasA3` refused in the normal build.
8. Strain-relieve and insulate everything. Conformal-spray the perfboard before any steamy test.

**No hot cook until T16 (bench fire-trip and erased-MCU checks) has passed.**

#### H. Assembly order

1. Dome: G1 on the hub flange; hub down through the hole; spacer ring; G2; nut to its hard stop; slot-roof ring.
2. Cartridge (plug and magnet in): hook the basket onto the cap skirt; push the pair up into the well; turn about 20° until it clicks.
3. Deck with the 7530, guard, NTC, thermostat and Hall; puck shell; head.
4. Puck onto the hub dot-to-dot; push and twist.
5. Check: no cartridge, no fan; first press Medium, then Medium → High → Low → Medium, hold 1 s for off; USB plugged in, no fan.

**Time.** Dome: half a day. Printing and annealing hub, nut, deck, puck, head: 3-4 days of printer time. Basket: 3-7 days' lead plus a day of work. Electronics pod: 2 days. Assembly and first checks: 1 day. About two weeks elapsed, overlapping Gate 0.

**Done looks like.**
- Mule assembled; slot heights measured and within ±0.5 mm of 6.5 / 6.1 / 3.7 mm.
- Tray underside 20.5 mm below the cap top at r 58; headroom on the deep basting cover measured and recorded (T18).
- Low and Medium (3.65 L/s) duties set on the flow pan and corrected on the hot run (T3). High is the 7530's full speed and stops at about 3.9 L/s hot.
- Cold system curve, split taps and dome pressure logged (T3, T4).
- T16 passed; the true-off check passed.
- Ready to cook on induction.

### 3.3 Rev B fan: printed Ø80 wheel on an outrunner (planned), the 7530 under a taller cap (fallback)

Lead 9.7. The printed wheel is the only production-type wheel you can build. It is the only prototype fan that should reach High, and the only one whose sound tells you anything about the 45 dBA target. The fallback means Rev B never waits for it.

**Parts.**

| Part | Tag |
|---|---|
| Printed Ø80 wheel ×3 (RB-19): D2 80, D1 54, eye Ø52, b1 10 → b2 8.5 mm, **7 blades** on the prototype, 40° exit angle, 1.0 mm blades, closed shroud (spec 5.1). High-temperature SLA with its thermal post-cure (Formlabs High Temp class) or MJF PA12-GF. Hub drawn to suit the motor you receive | Materials [WEB P04]; print price [recalled] |
| Hobby 2212-class 920 KV outrunner + 30 A sensorless ESC, lot of four sets (RB-20), $66.86 | [WEB P01 §3.6] |
| Optical tachometer, reflective-tape type (RB-25; optional in the BOM, **needed here**: the ESC fan profile has no tach) | [unverified] |
| Nidec 24H bench motor with built-in driver (RB-23; optional): spins the same wheel on 24 V for a quieter noise check | [WEB P01]; pinout and PWM polarity not confirmed |
| Fallback: taller swap-in upper shell, +14 mm (RB-21), and two 7530s (RB-05) | [recalled] / [WEB P01] |
| Clear guard box for spin tests: 3 mm or thicker polycarbonate sheet box with a lid, about 200 × 200 × 150 mm, or a plywood box with a polycarbonate window | [unverified]; not in the BOM |
| Knife-edge balancing stand (two steel rules on blocks, levelled); Kapton or aluminium tape for trial masses; the 0.01 g scale (G0-16) | own |

**Build and balance.**
1. **Draw the wheel and hub.** CAD v3 draws the 11-blade production wheel (`impeller.stl`); the prototype needs the 7-blade variant (spec 5.1, RB-19). Measure the motor's bell, shaft or prop adapter first and draw the hub to it (K04: the rotor bell bolts straight to a printed hub). Order RB-19 as soon as it is drawn: MJF prints take 7-12 days door to door [recalled K10].
2. **Fit check.** A "2212" is named for a 22 mm stator with a 12 mm stack [recalled]; the can and mount add height. The production puck has about 14.5 mm of inside height above the deck at the wheel (spec 3.2: wheel z +14.5 to +25.0, puck top +27). If motor and wheel do not fit under the production-height shell, run the outrunner under the taller cap (RB-21) as well, and keep the production-height shell for looks and handling. Record which.
3. **Inspect each wheel.** No cracks at the blade roots, shroud fully bonded, eye round. Post-cure SLA as the resin maker says. Weigh it.
4. **Mount.** Bolt the wheel to the bell through its printed hub. Spin it by hand against a fixed pointer at the shroud eye and at the tip. Reject a wheel that wobbles visibly.
5. **Static balance.** If the motor lets you take the rotor (bell and wheel) off the stator, roll its shaft on the knife edges and add tape opposite the heavy point until it stays wherever you leave it.
6. **Dynamic balance** (single plane, K04 8.1). In the guard box, at a Medium-like speed, read the vibration at shaft rate (rpm ÷ 60: 72 Hz at 4,320 rpm [calc]) with a phone accelerometer app on the box. Four runs [recalled method]: without a trial mass, then with the same trial tape at 0°, 120° and 240° round the rim. The correction lies towards the lowest reading; refine it the same way. Target about 0.2 g·mm (K04 8.1), only about 5 mg at the 40 mm rim [calc]: weigh ten pieces of tape and divide.
7. **ESC set-up** (electronics A6). ESC on the 12 V rail through the 170 °C thermostat; signal on J9; the ESC's red BEC wire not connected. Calibrate its throttle range to 1000-2000 µs as its manual describes [recalled]. Firmware `FAN_TYPE = FAN_OUTRUNNER_ESC`: it sends no pulses while the rail is off and holds 1000 µs (stop) for 3 s after the rail comes on, so the ESC arms at zero throttle.
8. **Proof spin, before the wheel goes into any puck.** In the closed guard box, glasses on, nobody in line with the wheel, raise the speed in steps to about 1.2 × the fastest speed you will ever run it [recalled practice]. If you cap it at 7,400 rpm (the fan RFQ's maximum, spec 5.1), that is about 8,900 rpm, a tip speed of about 37 m/s [calc]. Hold 1 minute, stop, inspect. A wheel that cracks, creeps or rubs is scrap.
9. **Cap the throttle.** The outrunner can spin far faster than the wheel needs: about 11,000 rpm unloaded at 12 V (920 KV × 12 V [est.]). Set the firmware's HIGH throttle point from T3 and never above the proof-spin speed. Never use `t100` with this fan.
10. **Curve and noise on the rig.** Print a test housing with the spec bellmouth, the vaneless gap (r 40-52) and a collector leaving through a 5 mm slot. Measure the curve at 3-4 throttle settings (T3) with the tachometer, and the noise at 1 m (T9). Expect the ESC's six-step drive to whine (P01, K04): its noise reading is an upper bound.
11. **Running gap in the puck** (lead 9.8). Check the wheel-to-bellmouth gap all round with a 1.0 mm feeler, the puck upright and upside down (grommet sag): 1 mm or more everywhere (CAD v3 nominal 1.09 mm).

**Safety: a spinning printed wheel.**
- First spin of every wheel, and every proof spin, inside the closed guard box. Glasses on. Nobody in the plane of the wheel.
- Throttle at zero whenever power is applied. Unplug the ESC signal before you reach into the puck.
- Never touch a spinning wheel or stop it by hand. No loose sleeves, gloves or hair near it.
- High-temperature SLA is brittle: no snap fits, no press fits on the blades. Inspect after every hot session and after any rub or knock; retire it on any crack.
- Printed-part limits (K09 §7): high-temperature SLA about 150 °C unloaded, MJF PA12 about 110 °C. The exhaust is 73-78 °C over a 230 °C pan; about 103 °C on gas (est., LOW).
- The firmware cannot see a jammed wheel (no tach in the ESC profile): stay with it and switch off at SW1 if it rubs or its sound changes.
- In the puck the inlet guard stays fitted: fingers cannot reach the wheel.

**Fallback: the 7530 under the taller cap.** The taller shell (RB-21, +14 mm) goes on the production deck interface. Mount the 7530 (RB-05) on a printed adapter deck as on Rev A, and duct its outlet to the reveal, at least 10 mm above the fresh-air inlet and aimed up and away from it. Firmware `FAN_7530_4WIRE`. It reaches Low and the 3.65 L/s Medium hot, not 4.0 L/s hot and not High, and it is rated only to 70 °C (spec Issue 18): treat it as a consumable. The lid stands 14 mm taller: note it on every photo and in T18.

**Time.** Draw the wheel and hub: 1 day. Prints: 7-12 days. Balance and proof spin: about a day per wheel. Rig curve: half a day.

**Done looks like.**
- One balanced, proof-spun wheel per Rev B unit, and a spare.
- A measured curve against the D3 cold-bench points: about 57 / 74 / 84 / 151 Pa at 3.0 / 3.65 / 4.0 / 6.0 L/s through the full stack [est., spec 6.1].
- A noise reading at the Medium set-point (ESC: upper bound; Nidec, if built: closer to the production drive).
- The fit decision: production-height shell, or the taller cap.

### 3.4 Rev B: looks-like, works-like

**Goal.** A unit that looks like the product (the floating discs of lead §4 at the section-8 heights) and works like it. First on the clear PC dome (fan-on only), then on a tempered-glass sample. It carries the thermal, noise, handling and user sign-off.

#### A. What to print from

`cad/out_v3` is CAD v3: regenerated on 23 November with the D3 cartridge and basket, the R 172 glass, the four pan seats and the floating-disc module. The CAD is being rebuilt in parallel for lead section 10 (CAD V4: stepped basket, wider cartridge with the nozzle lip, one-drum puck, one seat plane). **Print the Rev B cap, basket, puck shell and rim parts from CAD V4 when it is released** [§10]; the table below maps the CAD v3 files, which stay valid for the hub, nut, head, neck, halo and button. Per-part STLs are in `cad/out_v3/stl/`; the STEP is `panhalo_v3_assembly.step` (58 MB).

| Spec part | CAD v3 file | Check before you print |
|---|---|---|
| Hub (PPS) | `hub.stl` | |
| Clamp nut + 6 posts | `nut.stl` | The locking tab (lead 9.8) is not drawn yet |
| Gaskets G1 / G2 | `gasket_top.stl`, `gasket_bottom.stl` | Drawn 1.2 mm; lead 9.8 asks 1.5-2 mm (cast them thicker, G below) |
| Deck + skirt + bellmouth; hooks | `puck_deck.stl`; `puck_hooks.stl` | |
| Upper shell, struts, reveal liners | `puck_shell.stl`, `struts.stl`, `reveal_liners.stl` | CAD draws a 4 mm reveal; the decision record says 5 mm (spec Issue 5). The outlet may also change after the lead's ruling on recirculation (spec Issue 2) |
| Felt liners | `felt_lower.stl`, `felt_upper.stl` | |
| Inlet guard | `guard.stl` | 304, laser-cut, not printed |
| Wheel | `impeller.stl` | 11-blade production wheel; print the 7-blade variant (3.3) |
| Neck, head shell, service top cap, button | `neck.stl`, `head_shell.stl`, `head_top.stl`, `button.stl` | Print a second top cap with a cable exit for the tethered build (J) |
| Halo light guide | `halo_on.stl`, `halo_off.stl`, `halo_dividers.stl` | Three segments with opaque dividers |
| Basket, mesh sleeve | `basket.stl`, `mesh_sleeve.stl` | Sheet metal: laser-cut flat parts (3.2 F) |
| Cartridge | `cart_cap.stl`, `cart_chimney.stl`, `cart_frame.stl`, seals, pack | The cap and basket may change after the lead's ruling on the air-wash short circuit (spec Issue 1) |
| Glass, rim, trim band | `glass.stl`, `rim.stl`, `rim_trim.stl` | |
| Test pans | `pan_10in.stl` to `pan_12_5in.stl` | Use them to check the 12.5 in ring (I) |

#### B. What you decide at GA (start of week 4)

- **Fan.** The printed wheel on the outrunner if it passed 3.3 (fit, balance, proof spin, curve). Otherwise the 7530 under the taller cap. Either way Rev B goes ahead.
- **Basket, cap and puck shell** [§10]. Lead section 10 has set the fix: the stepped basket and the nozzle cap (10.2) and the one-drum puck with its outlet seam (10.3). The CFD fix study, the pre-authorised fallbacks (10.4) and your T5 fog test decide the final version you print from CAD V4. The head and neck do not depend on them and can be ordered earlier.
- **Electronics: already decided** (lead 9.7). Rev B runs tethered from the Rev A box (J) until the in-head board (RB-04) arrives. Before you order RB-04, decide which Rev B fan it must drive: the ESC and the 7530 both want 12 V (electronics Issue 24).

#### C. Parts (prices in the BOM document)

| Part | Tag |
|---|---|
| LightBulbSurplus 12013-CL clear polycarbonate dome, 12.13 in with a 13.13 in flange (RB-01) | [WEB P04]; dome height not published |
| A fresh 92 mm hole saw, kept for plastic only | [recalled] |
| MJF PA12 dyed black (JLC3DP) for shells, neck, head and top cap, two sets (RB-02); MJF PA12-GF or Protolabs PA12-GF40 for warm parts | [WEB P04] |
| Clear SLA halo light guide, three segments (RB-03) | [recalled K10] |
| Custom in-head board ×5 (RB-04), when the schematic is done | [recalled] |
| Printed wheels, outrunner and ESC sets, taller caps, fallback 7530s (RB-19, RB-20, RB-21, RB-05) | 3.3 |
| Cells, protection boards, cut-offs, NTCs, thermostats, Hall switches for two units (RB-06 to RB-11); light ring for unit 2 (RB-22) | [WEB P03] / [unverified] |
| Basket, second iteration, two sets (RB-12) | [WEB P04]; price unverified |
| OEM flat-disc cartridge samples (RB-13), if they arrive in time | [unverified]; P02 shows round OEM cartridges at MOQ about 100 [WEB P02] |
| PETG mould for the 12.5 in rim ring (RB-24); casting silicone (RA-34) | [unverified] / [WEB P04] |
| PPS-CF and PAHT-CF filament for hub, nut, deck, cartridge caps and rings | [WEB P04] |
| Smooth-On Smooth-Sil 940 (on Smooth-On's food-safe list) or SORTA-Clear 37 | [WEB P04] |
| CNC Kitchen M3 heat-set inserts (M2.5 if needed) | [WEB P04]; M2.5 price not seen |
| Water-based paint for polycarbonate (RC-car body type); filler primer; satin warm-graphite and matte black paint | [unverified] |

**Tools.** Drill press at its lowest speed (or a low-gear drill), the plastic-only 92 mm hole saw, plywood clamp frame and MDF buck, scraper and wet sandpaper (400, 1000), soldering iron with heat-set insert tips mounted in a guide, mixing cups and scales for silicone (a vacuum degassing pot helps), spray booth or a ventilated space, masking tape and vinyl, the Rev A electronics tools, the 3.3 guard box and tachometer.

#### D. Cut the polycarbonate dome without cracking it

1. Leave the protective film on. Measure the dome: height, thickness, and its slope at r 46-78 (contour template). Trim the flange only as far as the rim needs (step 9); the lid is about Ø330 (lead 8.4), close to the 13.13 in (333 mm) flange.
2. Clamp the **flange** to a plywood frame, never the dome. Put a crowned MDF buck under the top, so the cut zone is supported from below.
3. Mark the centre with three chords. Pilot with a 3-4 mm bit ground for plastic (zero rake) or a step drill, at low speed, with no push at breakthrough.
4. Cut with the plastic-only 92 mm saw at low speed (150-300 rpm [recalled]) and a light feed.
   - Back out every 5-10 s to clear chips and let the kerf cool.
   - A little water is the only coolant: no oil, no WD-40, no solvent.
   - If the chips come out stringy or melted, slow down.
   - Alternative: a router with a printed template and a single-flute O-flute bit (K10).
   - **Never laser-cut polycarbonate**: it chars and gives off toxic fumes (K10).
5. Deburr with a scraper. Sand the edge wet, 400 then 1000 grit. No flame polishing.
6. Drill the two pressure-tap holes and three thermocouple holes (near the hub, mid-radius, edge) the same way. No thread-locker or solvent glue on polycarbonate: both can craze it [recalled].
7. Inspect the hole edge with light at a low angle. A crack or craze line means a new dome: cracks grow.
8. Clean with mild soap and water only. Alcohol and many degreasers craze polycarbonate (K10).
9. Rim: the Walfos donor rim or a silicone strip, so the dome seals on your 10, 11 and 12 in pans [WEB P04]. The 12.5 in seat uses the cast ring (I).
10. Frit look: mask a 12 mm band round the hole and an 8 mm band at the edge on the outside, and paint them graphite with polycarbonate-safe paint. Or use matte vinyl for photos.
11. As on Rev A, print a dome-specific spacer and slot-roof ring (to about r 78) so the slot heights stay at 6.5 / 6.1 / 3.7 mm (r 42 / 58 / 74). Measure them.
12. **Fallback hole ring** (lead 10.4 item 4, 10.7). Drill 12-16 evenly spaced holes, Ø10-12 mm, through the dome at r 118, the same way as step 6: flange clamped, buck under the cut, step drill or a plastic-only hole saw at low speed, no push at breakthrough, water only. Deburr and inspect each edge for cracks. Tape them shut from the outside with aluminium tape for every normal run; T5 opens them for the fallback run the same day. They are your test of the V1 principle (fresh air in through the dome) if the section-10 fixes do not sweep the dome.
13. Measure the volume under the lid once for each test pan: the dome's own volume (tape the centre hole and the hole ring shut from outside, turn the dome over, fill it with water from a measuring jug up to the rim seat) plus the pan's volume up to its rim. T5 needs it.

#### E. Material and orientation per part

Temperatures from spec 6.3 (electric or induction, 230 °C pan, air-wash working), the CFD and K09 §16. "Abuse" means a fan-off soak or gas. Hot-side parts are rated 120 °C continuous (lead 9.4).

| Part | Temperature it sees | Rev B material | Print orientation | Notes |
|---|---|---|---|---|
| Hub | 60-95 °C at the glass in use; glass 115-123 °C in a fan-off soak | PPS-CF, annealed (own print) | Flange down, axis vertical | Threads and bore round; lugs along the layers. Fallback MJF PA12-GF: fine fan-on, marginal in a soak |
| Clamp nut + posts | Make-up air 25-45 °C (36 °C in the reviewed CFD with a cool, short-circuited exhaust; much hotter if a working air-wash feeds the recirculation loop); glass contact as above | PPS-CF, annealed | Flat face down, posts up | Posts take the cartridge pull-up in compression |
| Deck + skirt + bellmouth | Clean exhaust 73 °C at Medium 4.0 L/s (75 °C at 3.65), 81 °C on a 260 °C pan, about 103 °C at Medium on gas [est., LOW]; 61-83 °C in a soak | PPS-CF or PAHT-CF, annealed; or MJF PA12-GF for electric/induction only | Plate down; hooks as separate flat pieces | Hooks carry the lid: T14 pulls 200 N |
| Upper shell (skin, boss, struts, drop lip) | Inside: exhaust as above. Outside: touch, at most 60 °C (R14) | MJF PA12 dyed black for looks (HDT about 95 °C at 1.8 MPa [WEB P04]); a PAHT-CF copy for gas runs | MJF: ask the bureau to treat it as warp-sensitive. FDM: crown up, tree supports inside | Struts and reveal matte black |
| Wheel | Exhaust as above | High-temperature SLA after thermal post-cure, or MJF PA12-GF | Bureau's choice, hub axis vertical | SLA is brittle: no snap fits (3.3) |
| Inlet guard | Exhaust as above | 304, laser-cut | — | Not printed |
| Neck | 30-46 °C; about 59 °C in gas abuse | MJF PA12 | Axis vertical | Thermal break; wires in a side channel |
| Grip head shell, service top cap | As the neck | MJF PA12 dyed black | Parting face down | Holds the cell later. PA12 is HB: use a flame-retardant grade before any unit leaves your hands (K09) |
| Floating cap button | As the neck | MJF PA12 or tough SLA | Visible face up, supports underneath | 0.3 mm travel onto the switch |
| Halo light guide | As the neck | Clear SLA, frosted to opal | Chamfer face up, supports underneath | 0.6 mm black shadow gaps each side; three segments |
| Cartridge cap, chimney, frame ring (until OEM samples arrive) | 74-81 °C in use; 120-130 °C in a 60-minute fan-off soak | PPS-CF, annealed (PAHT-CF for electric/induction only) | Cone up, chimney vertical; ring flat | Solid walls (3.1 F); paint only the visible outer rim |
| Basket, mesh, tray | 100-215 °C (177 °C tray in the short-circuit CFD) | 304 only | — | Nothing printed below the glass except the cartridge |

Annealing: follow the filament maker's data sheet. Dry every PA and PPS spool before printing. Anneal a coupon first, and scale the bore, thread and sleeve diameters by the shrink you measure.

#### F. Heat-set inserts

- **Where:** the head shell, the service top cap, neck to puck, upper shell to deck (screws from below), PCB standoffs. Keep inserts out of the hot deck: put them in the cooler shell and screw up through the deck.
- **Hole size:** the insert maker's figure for the insert you bought.
- **Iron temperature**, starting points to try on a coupon [recalled]: PA12 about 230 °C, PAHT-CF 260-280 °C, PPS-CF 320-340 °C. Start low.
- **Press straight:** mount the iron in the drill press or a guide. Stop flush. Hold 5-10 s while it cools.
- **Coupon first:** pull it by hand and check it is square, then do the parts.
- **Hot parts creep:** let a silicone gasket be the spring and the plastic the stop (K10 §C5).

#### G. Gaskets and seals

All seals are silicone (production: LSR, not TPE, lead 9.8).
- **G1/G2:** cast 1.5-2 mm thick (lead 9.8: to take glass waviness) in Smooth-Sil 940 in printed moulds and post-cure as Smooth-On says; or cut 1/16 in sheet. Check that the nut reaches its stop.
- **G3** deck lip, **G4** chimney lip (0.4 mm interference in the Ø70.4 bore), **G5** cap bead: cast lips, or silicone cord in printed grooves.
- **G8** head, service top cap, USB-C: O-ring cord or cast gaskets.
- No G6: there is no check-skirt (lead 9.2).
- Some SLA resins stop platinum silicone curing: seal the mould or test first. Latex gloves and sulphur clay do the same (K10).

#### H. Finishing and paint

- MJF parts come dyed black. Vapour smoothing at the bureau is optional (RB-16): it gives a sealed, wipe-clean surface (K10).
- For the warm-graphite look (K14 palette A): scuff lightly, prime, paint satin warm graphite, finish matte.
- FDM parts that show: sand 220 then 400, filler primer, sand, paint.
- No paint in the exhaust path (deck, bellmouth, the inside of the struts). If you must, use a heat-rated paint.
- Struts and reveal: matte black. Halo: frosted opal; mask the shadow gaps.
- Nothing painted in the food zone.

#### I. The 12.5 in seat ring (lead 9.7)

The donor rims fit 10-12 in pans. The 12.5 in seat (r about 158, lead 8.4) gets a cast silicone ring.
1. Print a two-part PETG mould (RB-24) for a ring that clips over the dome edge and gives a flat seat land from about r 150 to r 165. On the PC dome it sits under the 13.13 in flange. On a glass sample it grips the glass edge: size the groove to your measured edge thickness. In production the 11-12.5 in seats sit on a land about 7 mm below the 10 in seat plane (CAD v3: −73.0 to −73.9 against −66.0); copy that step if you can.
2. Cast it in the silicone you have (RA-34). Check the silicone's service temperature on its data sheet before any hot run (not in the reports). If it is too soft to hold its shape over the 20-25 mm overhang on glass, cast it thicker or bond a printed stiffening ring into it, and keep that version to cold tests.
3. Check the fit against `pan_12_5in.stl` and on a real 12.5 in (about 31.8 cm) pan: the lid must sit level and seal all round (T4), and the tray must clear the gauge (T18).

#### J. Tethered electronics (lead 9.7; electronics A10)

- The live cell and all modules stay in the Rev A pod on the counter. The looks-like head carries the ring, the button and the dummy cell with its thermocouple.
- The puck carries the fan (ESC or 7530), the 170 °C thermostat, the exhaust NTC and the Hall switch.
- The umbilical (fan supply through the thermostat, fan signal, Hall, NTC, ring, button) leaves through a second, works-like service top cap with a cable exit, in braided sleeve, up and away from the burner, strain-relieved at both ends. The looks-like top cap goes back on for photos.
- After extending the umbilical with the ring and button wires, repeat electronics A9 stages 4, 6 and 8.
- When the in-head board arrives: bring it up on the bench supply first (stages 1-5 again), then the cell. The live cell goes into the head only after the dummy cell has passed S1 and S2 in that position (T10, T15), with at least 1 mm of insulation between cell and board (lead 9.5).

#### K. Assembly order

1. Check every print: annealed, inserts set, threads chased. Dry-fit the hub and nut on the dome, and the puck on the hub, before any glue.
2. Dome assembly: G1 on the hub flange; hub down through the dome hole; spacer; G2; nut to its hard stop; slot-roof ring; rim (or the 12.5 in ring) on.
3. Basket and cartridge, as on Rev A: hook, push up, turn about 20°.
4. Puck: guard into the deck; motor and wheel onto the shell boss on silicone grommets; check the running gap (3.3 step 11); felt liner in the collector; Hall, exhaust NTC and thermostat on the deck; wiring up the neck; deck to shell.
5. Head: ring, light guide, button, dummy cell; works-like top cap with the umbilical.
6. Head and neck onto the puck.
7. Bring-up on the bench supply, then on the pod's cell (as Rev A).
8. Puck onto the hub dot-to-dot. Check the interlocks and the button sequence.
9. When a glass sample passes T17, move the hub, nut and puck onto the glass in the same order, without the spacer and slot-roof ring.

**Time.** MJF prints 7-12 days door to door [recalled K10]. Own prints 3-4 days. Finishing 2-3 days. 12.5 in ring: 2 days with the cure. Assembly 2 days. Moving to glass half a day. About three weeks elapsed from the CAD release after GA.

**Done looks like.** From 1 m it looks like the renders. It runs Low/Medium/High from the cap button with the three-segment ring. It survives a cook on the PC dome with the fan on, with the PC below 110 °C. It seals on the 10, 11, 12 and 12.5 in pans. It moves to a glass sample once one passes T17, and T18 then checks the headroom, the height and the mass on glass.

### 3.5 Tempered-glass samples

**When.**
- RFQ this week (Monday 23 November). Chase on day 5.
- Written answer on the hole by the end of week 2. Order samples then.
- Samples take 2-5 weeks [recalled K10]: expect them in weeks 4-7. A stock form takes no new tool; a new R 172 form would add tooling and time, so ask.
- Chinese New Year (early February 2027 [recalled]) closes factories for weeks. Get pilot quotes in before mid-January.

**Who.** Four lid makers from P04, to get two good answers [all WEB P04]:
- Chaozhou Shixing Tempered Glass Lid Factory;
- Fujian Master Xiao (silicone-rim lids);
- Yongkang Proshui (prices for sample quantities);
- Meanco (high-dome lids).

**What to send.** A one-page 2-D drawing of the glass only, and this list. `docs/materials_cleaning_assembly.md` section 4.5 adds tolerances and more lines: merge the two and send one RFQ.

| Item | Content |
|---|---|
| Part | Tempered soda-lime glass lid dome, spherical cap R 172 mm (lead 8.2). Your existing stock high-dome form with a 62-68 mm rise at Ø280 is acceptable if our food-headroom rule still holds: tell us its R and rise |
| Size | Ø280 mm, your tolerance; rise (hole edge to glass edge) about 66 mm |
| Thickness | 3.0 mm (our baseline); quote 3.2 mm for comparison only |
| Hole | One centre hole Ø92 ± 0.5 mm, ground and polished, arrised 0.5-1 mm on both faces, cut before tempering. No knob or vent holes |
| Edge | Ground and arrised; no chips over 0.5 mm |
| Temper | Fully tempered; surface compression ≥ 69 MPa (ASTM C1048) or your equivalent; send polariscope or stress data |
| Fragmentation | Your standard (EN 12150-1 or GB 15763.2). State the count you reach at 3.0 mm, including one 50 × 50 mm square at the hole |
| Thermal shock | ΔT ≥ 180 K; state your method |
| Frit (quote as an option; samples may be plain) | Lead- and cadmium-free graphite ceramic frit on the outer face: a 12 mm band round the hole, an 8 mm band at the edge, one alignment dot |
| Rim (option) | Your stepped platinum-silicone rim, heat-stabilised, with seats for 10, 11, 12 and 12.5 in pans (at about r 128 / 139 / 149 / 158 mm; rim r 126-165, lid about Ø330). Quote it with and without a slim brushed-stainless trim band (0.3 mm, about 18-20 mm wide) on its top face, held by a rolled edge over a moulded bead with no adhesive (lead 8.4, 9.8). Samples may come with your stock rim |
| Food contact | Declarations for glass, frit and silicone (FDA / LFGB) |
| In writing, please | The largest centre hole you have tempered in 280 mm and in 300 mm domes. Do you accept Ø92 in Ø280 × 3.0 mm? If not, quote Ø300 × 3.0 mm with a Ø100 hole (lead D2 fallback) |
| Quantities and prices | 5-10 samples, mostly 3.0 mm; sample price, set-up fee and courier; price at 1k and 5k; MOQ; sample and production lead times; tooling if a new mould is needed |
| Packing | Each piece in a rigid carton, edge protected |

Why the rise matters: the rim hangs from the glass edge, so a form with less than about 66 mm rise lifts the pan seats by about the difference and takes the same amount off the 30 mm food headroom, unless the rim is made taller [calc]. Why 3.0 mm: with the steel trim band, 3.2 mm glass takes the lid to about 1,134 g, over the 1,100 g limit of spec D3 (spec 4.2) and over the 1,120 g hard limit that lead 10.6 sets once the 10 in fin is extended.

**Pass at G1** (spec 9.3): written confirmation of the hole; ΔT ≥ 180 K; sample price ≤ $30; production ≤ $3.5 at 1k.

**Tools for receiving samples.** Calipers, printed go/no-go gauges (91.5 and 92.5 mm), an R172 template, the T18 bridge gauge, two polarising sheets, a loupe, clear packing tape, a centre punch, a kitchen scale (1 g), safety glasses and cut-resistant gloves.

**Time.** About 2 h to write and send the RFQ; 15 min a day to chase; half a day to inspect a batch (T17, T18).

**Done looks like.** Two written answers on the Ø92 hole; samples ordered by the end of week 2; samples in hand and through T17 by week 7.

**On arrival.** Run T17 before any sample goes on a hot pan.

---

## 4. Test plan

### 4.0 Common rules

**Logging.**
- Firmware 0.3 writes one CSV line per second on the USB serial port (electronics A12.4): `t_s, state, user_spd, run_spd, stepup, cap, rail, duty_pct, rpm, rpm_set, T_exh_C, dTdt_Kps, T_cell_C, V_bat, V_bus, usb, ce_inhibit, charged, cart, hotlid_wake, filter_wh, filter_due, fault, events`. Lines starting with `#` carry the settings, including the fire-trip level and rate, at every start.
- It does not log fan power, dome pressure or head-air temperature. Log fan power with the INA219 in the fan supply and the dome taps with the SDP810s on the rig logger (3.1 B), and the head air on a thermocouple (TC8).
- Thermocouples go on a separate logger.
- At the start of every run, press the button three times quickly. The `events` column shows the presses; note the other loggers' times. That lines the files up.

**Firmware test hooks.** Version 0.3 has:
- `t<duty>`: a fixed duty with no automatic step-up, for calibration runs (`t0` or `x` ends it);
- `s`: a duty sweep, 20-100 % in 10 % steps of 20 s;
- `m<L/s>`: the Medium set-point, 3.60 to 4.00 L/s, until the next reset (T9);
- `g`: hot-lid wake (guardian) on or off until the next reset. For fan-off tests set `HOT_LID_WAKE_DEFAULT = false` and upload, so a reset cannot turn it back on;
- `gasA3`: fire stop log-only until the next reset, for the gas-stove test only (refused unless `ALLOW_GAS_SURVEY_MODE = true`);
- a `fault` code and an `events` entry for every protective action, with the fire-stop cause (`FIRE_LEVEL`, `FIRE_RATE`, `FIRE_SENSOR_LOST`).

Not yet in it: the scripted typical cook for T11 (10 min Medium + 2 min High + 5 min Low, repeated). Add it, or run T11 by hand on a timer.

Rules for the hooks (safety):
- No test mode ever disables the fire trip, the cell-temperature stop or the low-voltage cut-off, with **one exception: the gas-stove test** (spec A3, lead 9.4), where the fire stop only logs so that you can learn the gas maximum. That mode needs the build switch and a deliberate command each time; its name is on every CSV line; every reset returns the normal fire stop. During it the 170 °C thermostat in the fan supply is the only fire cut, the cell is the dummy, a second person stands at the hob with the fire kit, and it never runs on the PC dome.
- Every power-up or reset starts in normal mode with all protections on and the trips at the lead 9.4 values: **150 °C level, 5 K/s rate armed only above 120 °C** (provisional until A3). A sensor lost while it last read above 120 °C also counts as fire (electronics Issue 19).
- The fire-stop latch survives a reset, a brown-out, USB and a puck or cartridge refit (it is kept in flash): the fan stays off until T_exh is below 60 °C and the button is pressed (spec 5.3.4).
- Button: debounced (about 30 ms); the 1 s hold is timed from a debounced press, so a bounce never reads as "off" or as an extra step. A cap held down never starts the fan.

**Run sheet** (one per run, paper or spreadsheet):
- run ID, for example `T10-RA-20261215-03` (test, revision, date, run);
- configuration: dome, puck, fan, cartridge ID and cook count, basket and cap (D3 as drawn, or section 10), hole ring taped or open, Medium set-point, firmware version and build switches;
- pan and size, hob and setting, starting pan temperature;
- room temperature and RH, background levels;
- what happened; photos.

**Thermocouple map** (K09 §17.4; spec A3). With the 4-channel logger, run each case two or three times with different sets. An 8-channel logger saves time.

| Channel | Position |
|---|---|
| TC1 | Fresh air at the inlet gap: r 61.5, 2 mm above the dome (recirculation shows here) |
| TC2 | Dome or glass, outside, at r about 100 mm |
| TC3 | Dome or glass at the hole, under the puck foot |
| TC4 | Dirty plenum, 2 mm under the pack's underside (through the band and the down-gap) |
| TC5 | Tray underside |
| TC6 | Fan deck or motor (the 7530 or the outrunner) |
| TC7 | Puck top, outside |
| TC8 | Grip-head underside where the knuckles go, and the air 10 mm below it |
| TC9 | Silicone rim underside (and the trim band when there is one) |
| TC10 | Cartridge cap underside at the skirt, next to the potting |
| TC11 | Dome or glass, inside, at r about 60-80 mm (where the CFD finds the hottest, wettest glass) |
| NTCs | T_exh (exhaust NTC in the clean air), T_cell (dummy or live cell) |

- Fix junctions with Kapton tape. Run wires through the dome grommets, never under the rim.
- Stainless reads wrong on an IR thermometer: put a dot of high-temperature black paint or Kapton on it first.

**Pans and hobs.**
- A 12 in (30 cm) cast-iron pan for thermal and loading runs (K09).
- **The four seats** (lead 8.4): 10, 11, 12 and 12.5 in pans (about 25.4, 27.9, 30.5 and 31.8 cm), plus one spouted skillet for fit and containment. Each dome only seals the pans its rim fits: the Walfos donor rim covers 10-12 in; the 12.5 in pan uses the cast ring (3.4 I).
- A portable 1.8 kW induction hob for repeatable heat [recalled K03]; a household radiant or gas hob where a test names it.

**Repeats.** Thermal and flow: 2 runs. Particle and Δp: 3 runs. Room smoke: 4-5 runs per arm in random order. Odour: 6 or more panelists. Noise: each set-point twice, on different evenings.

**Stop the test at once if:**
- a live cell reaches 55 °C (lead 9.5; the log shows `CELL_55_ABORT_TEST`);
- oil reaches 250 °C;
- any printed part reaches its realistic limit (K09 §7: MJF PA12 about 110 °C, PAHT-CF about 130 °C, PPS-CF about 180 °C, high-temperature SLA about 150 °C unloaded);
- the fan on the PC dome has stopped, or the PC passes 110 °C anywhere;
- in the A3 log-only gas run, the exhaust passes 150 °C (the provisional trip level that the firmware is only logging): heat off;
- anything burns: lid on, heat off, metal cover.

### T1. Rig qualification (spec F0)

- **Purpose.** Prove the rig measures Δp and efficiency well enough to choose a media.
- **Set-up.** The rig (3.1): flat-sheet holder, then the cartridge box.
- **Instruments.** Nozzles, SDP810s, two PM sensors; the bag-in-box calibration (anemometer optional).
- **Procedure.**
  1. Empty rig. Incense on a metal dish in the tote; upstream PM2.5 between 50 and 300 µg/m³ (cheap sensors saturate and mis-size above that [recalled]). Log 5 min at 0.34 L/s and at 4 L/s. Swap the two sensors and repeat. The mean down/up ratio is the rig factor k.
  2. One media sheet, clamped and re-clamped three times: Δp at 0.2 / 0.34 / 0.5 L/s, efficiency at 0.34 L/s.
  3. One cartridge in the cartridge box, removed and refitted three times: Δp at 3 / 3.65 / 4 / 6 L/s (6 L/s needs the Delta), efficiency at 3.65 and 4 L/s.
  4. The foil-disc and cartridge leak checks (3.1 D, 3.1 F step 8).
- **Record.** Rig CSV; k; every repeat.
- **Pass.** Δp repeats within ±5 %. Efficiency repeats within ±5 points. 0.95 ≤ k ≤ 1.05 after averaging both sensor positions. Leak checks as in 3.1.
- **If it fails.** Leaks at flanges and taps (smoke pencil); sensor too close to a fitting; aerosol not mixed (stronger tote fan); concentration too high (dilute); nozzle Cd wrong (recalibrate).

**Efficiency used in T2 and T6:** η = 1 − (C_down / C_up) / k, from 2-3 minute steady averages, background subtracted, averaged over both sensor positions.

### T2. Media screening on flat sheets (spec F1)

- **Purpose.** Choose the particulate grade by discharged efficiency per pascal (lead D3), and find out what media the donor panel carries.
- **Set-up.** Flat-sheet holder, Ø90 exposed, 5.3 cm/s (0.34 L/s). (The D3 pack runs at 5.15 cm/s at Medium 4.0 L/s and 4.77 cm/s at 3.65 L/s, spec 3.3.)
- **Samples.** F9/E10-low glass; E10 glass; the charged composite (Levoit donor); a flat piece of the donor mini-pleat panel's media; MERV 13 as a low reference. Three pieces of each, in three states:
  - fresh;
  - discharged: 24 h in a closed box over an open dish of 99 % IPA, not touching it (ISO 16890-4 style), then 24 h airing outdoors in the shade;
  - heat-aged: 24 h at 85 °C in an oven checked with a thermocouple.
- **Procedure.** For each piece:
  1. Δp at 0.2 / 0.34 / 0.5 L/s.
  2. Efficiency at 0.34 L/s with incense.
  3. Efficiency with heated-oil smoke: 5 mL canola at 230-250 °C in a stainless cup on the hot plate, thermocouple in the oil, the fumes led into the tote. Never above 250 °C, never unattended.
- **Record.** Δp; PM1 and PM2.5 efficiency for each state; quality factor q = −ln(1 − η) / Δp.
- **Pass** (spec F1; confirmed on cartridges in T6).
  - Discharged PM2.5 by mass ≥ 65 % (goal 75 %).
  - Sensor-reported PM1 ≥ 55 %. Indicative only: these sensors do not see below about 0.3 µm (section 6).
  - Flat-sheet Δp ≤ 50 Pa at 5.3 cm/s for the chosen grade (design 40-50 Pa, spec 5.2).
  - Donor media: if its efficiency falls sharply after IPA, it is a charged synthetic. Use donor-panel cartridges for fit, flow and pressure only, and take efficiency from the glass discs (spec 4.4).
- **If it fails.** If the glass grade misses on efficiency, test E10 glass in a cartridge (more pressure at Medium, spec D3). If the charged media wins fresh but loses after IPA or 85 °C, it stays rejected (spec 10). Tell the lead before changing grade.

### T3. System curve and flow at each speed (spec A1, F1)

- **Purpose.** Know the real flow at Low, Medium and High, where the pressure goes, and the duties that give each speed hot.
- **Set-up.**
  - Fans alone on the rig: V1 blower, Delta, 7530, the printed wheel (3.3). Throttle from open to shut at fixed duties or supply voltages (60 / 80 / 100 %).
  - The cartridge box with the split taps (3.1 E): basket, flame-trap mesh and cartridge, honeycomb in and out.
  - The full Rev A stack on the flow pan, cold. Taps: dome (p_dome) and fan-inlet plenum in the deck (p_plen).
  - Hot: the same lid on the cast-iron pan on induction, empty pan at 230 °C.
- **Instruments.** Nozzle and SDP810 (flow); SDP810s for the split taps, p_dome and p_plen; INA219 (fan power); firmware CSV (rpm, duty).
- **Procedure.**
  1. Fan curves: flow against static pressure rise at each duty.
  2. Cartridge box: Δp of the three split parts and of the whole path at 3.0 / 3.65 / 4.0 / 6.0 L/s.
  3. Full stack, fresh-air inlet taped shut, so all air comes through the nozzle. Duty sweep (`s`). At each step record Q, p_dome, p_plen, rpm and P_fan. This calibrates the filter stack's Δp (p_dome − p_plen) against flow in place.
  4. Inlet open, nozzle plugged: normal operation. Same sweep. Read the flow from step 3's calibration, and so calibrate **p_dome against flow**. The fresh-air path carries room air even when the pan is hot, so this curve is your flow meter for the hot runs. Repeat this calibration whenever the cap, the slot-roof ring or the basket changes (the section-10 nozzle roughly doubles the dome suction at Medium, lead 10.2).
  5. Hot: each speed, 10 min steady. Record p_dome, p_plen, rpm, P_fan, TC1 and T_exh. Read the room-air flow from step 4's curve after multiplying p_dome by 298 / (273 + TC1 in °C) [calc; about ±5 %]. Set the duties (or rpm) for Low 3.0, Medium 3.60 and 4.00, and High 6.0 L/s on this hot run, and write them into the fan profile: firmware 0.3 interpolates Medium between the 3.60 and 4.00 points (the same duty moves about a quarter less air when the gas is hot). On the 7530, the 4.00 L/s and High points are full speed.
  6. Optional, 30 min: your V1 lid on the flow pan, to settle its real flow. The model's estimates range from 1.7 to 4.1 L/s (model README §9).
- **Record.** CSV `duty, rpm, P_fan`; rig Q; split-tap Δp; p_dome; p_plen; T_exh; TC1.
- **Expected, cold bench** [est.; D3 sizing script, cold state, computed for this plan without changing the project script; totals as spec 6.1]. Cold values, because the rig and the flow pan run cold:

| Element (Pa, cold, 25 °C) | 3.0 L/s | 3.65 L/s | 4.0 L/s | 6.0 L/s |
|---|---|---|---|---|
| Make-up path (= dome under-pressure) | 7.5 | 10.8 | 12.9 | 27.5 |
| Basket band (perforated, 40 %) | 1.6 | 2.3 | 2.8 | 6.2 |
| Flame-trap mesh, 2 × 40-mesh | 1.2 | 1.7 | 1.9 | 3.6 |
| Down-gap + U-turn into the dirty plenum | 5.2 | 7.5 | 8.9 | 19.4 |
| Particulate media | 26.4 | 32.1 | 35.1 | 52.7 |
| Pleat channels (10 mm mini-pleat) | 2.2 | 2.7 | 3.0 | 4.5 |
| Clean plenum + turn into the chimney | 2.2 | 3.3 | 4.0 | 8.9 |
| Carbon honeycomb, 22 mm, 200 cpsi | 7.4 | 9.3 | 10.3 | 16.7 |
| Inlet guard, bellmouth, collector and outlet (production puck; Rev A differs) | 2.8 | 4.2 | 4.9 | 11.1 |
| **Total** | **56.5** | **73.8** | **83.8** | **150.7** |
| Split tap: box → dirty plenum (band + mesh + down-gap) | 8.0 | 11.5 | 13.6 | 29.2 |
| Split tap: across the pack (media + channels) | 28.6 | 34.8 | 38.1 | 57.2 |
| Split tap: clean plenum → duct (turn + honeycomb) | 9.6 | 12.6 | 14.3 | 25.6 |
| Whole cartridge path (band to the top of the honeycomb) | 46.2 | 58.9 | 66.0 | 112.0 |

  Hot, over a 230 °C pan, the spec gives 81 / 101 / 113 / 189 Pa (spec 6.1). The flat pack's short pleats save about 15 Pa against D2's radial pack, but the turn under the pack and the turn into the chimney cost about the same. No CFD has modelled the cartridge interior yet: the down-gap, U-turn and chimney-turn values are handbook estimates (spec 9.1, CFD-7). Your split taps are their first check.
- **Pass** (spec A1, F1).
  - Pack (media + channels) ≤ 42 Pa at 4.0 L/s cold (design 38 Pa). Basket + cartridge path ≤ 72 Pa at 4.0 L/s cold (design 66 Pa). Correct the pack for your actual media area first (at equal flow the media part scales as 1 / area).
  - Down-gap + U-turn within ±30 % of the estimate (8.9 Pa cold at 4.0 L/s; spec CFD-7 sets this check on 12.2 Pa hot).
  - Each element within ±25 % of the column above.
  - Medium ≤ 99 Pa hot at 4.0 L/s (≤ 74 Pa cold) is the requirement (R2), set where the noise estimate reaches 45 dBA. **The D3 design misses it on paper** (113 Pa hot, 84 Pa cold at 4.0 L/s; spec Issue 3). At the 3.65 L/s set-point it is 101 Pa hot, 74 Pa cold. If your measurement agrees, the lever is the Medium set-point (T9), not a hardware change.
- **If it fails.**
  - Pack high: pleat pitch (crowding), potting that blinds pleat ends near the ring, media grade.
  - Down-gap and U-turn high: measure the actual clear gap (2.65 mm on the prototype, 3.1 F) and the dirty plenum height. The spec's cheap CAD details: round the bottom edge of the frame (R2, about −2.4 Pa at Medium) and keep the 4.65 mm plenum (−0.9 Pa) (spec 6.1).
  - Clean plenum high: the plug sitting low (check the ledge); flare the chimney foot (about −2.6 Pa, spec 6.1).
  - Make-up path high: slot heights, posts.
  - Together the three CAD details are worth about 6 Pa, which would let Medium run at about 3.8 L/s for 45 dBA (spec 6.1). Lead decision.

### T4. Dome under-pressure and inward flow at the rim (spec A1, A2)

- **Purpose.** Every rim gap must draw inward at every speed, on all four pan sizes.
- **Set-up.** Rev A on the pan its rim fits. Rev B on the 10, 11 and 12 in pans (donor rim) and the 12.5 in pan (cast ring, 3.4 I), and a spouted skillet. Cold first, then an empty pan at 200 °C on induction.
- **Instruments.** SDP810-125Pa on the dome taps, zeroed with the fan off and the dome at test temperature (a hot dome has about 0.2 Pa of stack effect; K10 audit). Incense stick or smoke pencil. Video.
- **Procedure.**
  1. Read p_dome at Low, Medium (3.65 and 4.0 L/s) and High.
  2. Hold the smoke source 5 mm outside the rim at 8 points, at the spouts and at the pan handle. Film each.
  3. Repeat with the lid shifted 5 mm off-centre.
  4. On the 12.5 in pan, check the ring's seal at the 8 points first; record whether the lid sits level.
- **Record.** p_dome per speed and pan; pass or fail at each point.
- **Expected** [est.]: dome under-pressure 7.5 / 10.8 / 12.9 / 27.5 Pa at Low / Medium 3.65 / Medium 4.0 / High (spec 6.1; calibration band 5.8-9.9 Pa at Low, 9.9-16.9 Pa at Medium 4.0). The final-geometry CFD with a seated rim gave 6.5 / 11.2 / 24.7 Pa at Low / Medium 4.0 / High, and inflow at every opening, even with a 0.75 mm leaky seat (6.1 Pa) [CFD]. The dome suction does not depend on whether the air-wash sweeps the dome. Rev A cannot reach High.
- **Pass.**
  - p_dome at least 5 Pa below the room at Low, and 8-15 Pa below at Medium (R3).
  - Inflow at every point at Low; no visible escape at Low to High with the lid seated, on all four pan sizes and the spouted skillet (R4, A2).
- **If it fails.** Leak at a spout or a warped pan: rim lip softness and height (K03 §5.1). On the 12.5 in pan: the cast ring's fit before anything else. Dome pressure low: too much rim leakage (seal), or the slot too tall.

### T5. The dome-sweep fog test, smoke visualisation and fog clearing (lead 10.7; spec A2, A4; checks CFD-2 and CFD-3)

This is the first Rev A test (week 3). The final-geometry CFD found that **all** of the fresh air leaving the slot turns straight down into the basket band (spec Issue 1). Lead 10.7 makes a smoke test of the dome sweep, with visible fog fed at the pan floor and a timed clearance, a condition before the basket and cap tools are frozen.

- **Purpose.** Time how fast fog fed at the pan floor clears (the dome sweep); see whether the fresh air runs along the glass to the rim or short-circuits into the basket; see whether the exhaust is drawn back into the inlet.
- **Set-up.**
  - A clear dome: the Rev A puck on the cut PC dome (week 3), then Rev B. PC rules: fan on, electric or induction, first hot runs on a 180 °C pan, stop at 110 °C (section 1). You need its volume with each test pan (3.4 D step 13).
  - **Configurations, the same day:**
    - a. the D3 basket and cap as drawn (perforations from 5 mm below the slot-exit floor, behind the cap skirt and the plain 3 mm band), hole ring taped shut;
    - b. as a, with the hole ring in the PC dome opened (lead 10.4 item 4: the V1 principle);
    - c. [§10] the section-10 stepped basket and nozzle cap (lead 10.2), hole ring taped, as soon as CAD V4 releases them;
    - d. [§10] as c, hole ring opened, if c fails.
  - Dark room; a 532 nm line laser (5 mW or less) fanned into a vertical sheet through the axis.
  - Glycol fog (or incense) led through a thin metal tube passed down one of the dome's instrument holes to the pan floor. Use the sacrificial "smoke" cartridge.
- **Procedure.**
  1. **Dome sweep: timed clearance** (lead 10.7). Empty pan. With the fan off, fill the dome with fog from the pan floor until the rim area is opaque. Start the fan at Medium (3.65 L/s, then 4.0 L/s if the fan can) and film the dome side-on against a dark background. Time from fan start to 90 % clear (read the video brightness at the rim and at mid-radius). Three repeats per configuration. Then the **hot start**: run 10 min at Medium on a 180 °C pan, feed a 5-s puff of fog at the pan floor with the fan running, and time it the same way (lead 10.5 asks for the same result from a hot dome).
  2. **Tag the fresh air.** Feed smoke only into the fresh-air inlet gap, through a thin tube held at the gap, at four points round it in turn. Cold pan first, then 180 °C, then 200 °C. Low, Medium and High (if the fan can). Film at 60 fps in the laser sheet. Does the tagged air run down the glass past r 120 before it turns in, or turn into the basket within a few centimetres of the slot exit?
  3. **Outlet-to-inlet recirculation** (lead 8.8, 10.3). Hold a thin smoke stream at the clean-air outlet at each speed and watch whether it is pulled down into the inlet gap. On every hot run (T10), compare TC1 with the room: the reviewed CFD gives 90.6 % of the exhaust drawn back in and fresh air at 35.6 °C, 10.6 K above the room, with the cool 32 °C exhaust of the short-circuited dome; with a hot exhaust the loop would carry the heat round again (the review's rough figure is fresh air near 97 °C in still air, an order of magnitude only) [CFD]. Lead 10.3 targets 10 % or less.
  4. **Fog and rain-back (A4).** A cold lid on a pan of water at a steady simmer at a fixed induction setting. Time to a clear dome at Medium. Watch for drops falling back into the pan and for condensation on the glass. Weigh the tray and the cartridge (plug out) before and after an 8-minute sear: the CFD says that with the short circuit the gas reaching the cartridge is cool and supersaturated, so the pack would get wet.
- **Record.** Video; clearance times per configuration, cold and hot start; tray and cartridge mass gain; a sketch of the flow pattern; TC1 against room.
- **What the times mean** [calc, well-mixed dome]: 90 % clear takes about 2.3 × the time to replace the dome air once. Lead 10.5's target, an effective dome flushing of 2 L/s or more, therefore means 90 % clear within about **1.15 s per litre** of air under the lid: about 4 s with a 3.5-litre dome (10 in pan) and about 6 s with 5 litres (12.5 in pan). The CFD's short circuit (air replaced every 28 s) would take about a minute.
- **Pass.**
  - Timed clearance within 1.15 s per litre at Medium, from a cold and from a hot start (lead 10.5 flushing of 2 L/s or more).
  - The tagged fresh air goes past r 120 or below the basket before it enters it (lead 10.5: half or more; A2); judged by eye.
  - No visible smoke from the outlet drawn into the inlet in still air (lead 10.3, CFD-3: 10 % or less; judged by eye).
  - Glass clear within 2 min at Medium; no condensation on the glass once steady; no drip-back onto the food (A4; lead 10.5).
- **If it fails.** Send the videos and times of every configuration to the lead the same day: lead 10.4 lists the pre-authorised fallbacks in order (perforated step moved inboard, nozzle 1.5 mm, cap lip 8 mm longer, then the hole ring). Recirculation: the outlet seam and its lip (lead 10.3). Slow fog with a working sweep: preheat with the lid on (K09) before changing hardware.

### T6. Single-pass particle capture, new and after oil loading (spec F1, F3)

- **Purpose.** Confirm the chosen media in cartridge form, and that its efficiency holds after grease.
- **Set-up.** Cartridge box on the rig, cold, basket fitted. Efficiency on the hand-pleated glass-media cartridge (a donor-panel cartridge only if T2 shows its media is glass).
- **Procedure.** Efficiency at 3.0 / 3.65 / 4.0 / 6.0 L/s with incense and with heated-oil smoke (T2 limits). New, then after 5, 10, 20 and 25 bacon cooks (T12: the same cartridge, plug fitted).
- **Record.** η for PM2.5 and PM1; pack and path Δp; cook count.
- **Expected** [est.]: about 65-85 % of smoke mass per pass (lead §6, spec 5.2).
- **Pass.**
  - PM2.5 ≥ 65 % at Medium (F1, R7).
  - Pack and path Δp as in T3 (≤ 42 and ≤ 72 Pa at 4.0 L/s cold).
  - After loading, no more than 5 points below the new value (proposed; the spec says mechanical media does not decay with oil).
- **If it fails.** Recheck bypass (3.1 F step 8). Compare with the flat-sheet result. If the media itself falls, go to the next grade (lead D3).

### T7. Room-level smoke: PanHalo against an open pan and a plain lid

- **Purpose.** What the room sees, which is what users notice (K03 test 5).
- **Set-up.**
  - A closed room of 30-40 m³: door and windows shut, HVAC off. Only a room where smoke will not trigger a building alarm.
  - Portable induction hob.
  - 2-3 PM sensors at 1.5 m height: one 1 m from the hob, one at the far side.
  - A small fan stirs the room from far away.
- **Arms.** Open pan; plain glass lid (the Walfos); PanHalo lid-down at Low, Medium (the set-point in use) and High; PanHalo at Medium with two 5-second lifts (realistic use). 4-5 runs per arm, in random order.
- **Source.** 10 g of canola at 250 °C for 3 min in the same pan at the same setting (K03), with a thermocouple in the oil; never above 250 °C.
  - Heat off at 3 min.
  - PanHalo runs on for 2 min, then the lid comes off.
  - The plain lid lifts at 5 min.
  - Log for 30 min.
- **Procedure.** Background below 10 µg/m³ before each run. Emitted mass M = V × [ΔC(T) + L × ∫ΔC dt], with the loss rate L fitted to the decay (K03).
- **Record.** PM time series; room volume V; L; M per run.
- **Expected** [est.]: with the lid down, the room sees about 20-35 % of an open pan's smoke (spec 5.2). Optical sensors miss particles below about 0.3 µm, so they flatter the filter (K03, K10).
- **Pass** (proposed; not in the spec). Medium lid-down cuts M by at least 50 % against the open pan, and beats the plain lid by more than the run-to-run scatter.
- **If it fails.** Look first at T4 (leaks) and T6 (filter). If both pass, the smoke escapes at lid-off: look at run-on length and lifting.

### T8. Odour (spec F2)

- **Purpose.** Show that the carbon makes a difference people can smell.
- **Part A: blind panel (at home).**
  1. Bacon protocol (T12) in the kitchen: open pan against PanHalo at Medium (and the plain lid if time allows). Separate sessions, random order. Air the room back to the MOX sensor's baseline between sessions.
  2. Five minutes after cooking ends and the pan is taken out, 6 or more panelists enter one at a time. They rate odour at 1.5 m from the hob on a 6-point scale (0 none, 5 very strong). Again at 30 min.
  3. Panelists do not know which arm they are smelling. No tasting.
- **Part B: carbon single pass (lab).** Toluene probe with a PID upstream and downstream of the honeycomb at Medium flow, in a fume hood (university lab). Toluene is toxic: not at home. At home, an ethanol probe with an SGP41 pair is a rough rig check only; ethanol is weakly adsorbed and will read low (section 6).
- **Record.** Scores per panelist; MOX trace; PID ratio (lab).
- **Pass** (spec F2). Lid-on at least 2 points better than the open pan at 1.5 m. At least 45 % initial single pass on toluene at Medium (R8; estimate 48 % at 4.0 L/s, 51 % at 3.65 L/s, 58 % at Low, 36 % at High).
- **If it fails.** Try the 300 cpsi plug, and 22 mm against 16 mm (a 16 mm plug saves about 3.4 Pa but drops the estimate to 38 %, below R8; spec 6.1). Then the spec's options: an acid-impregnated slice for amines, KMnO₄-alumina for aldehydes (spec 5.2). The granular ring only if F2 misses (lead D4).

### T9. Noise at 1 m, and setting the Medium set-point for 45 dBA (spec A5; lead 9.3)

- **Purpose.** Medium at 45 dBA or less at 1 m is the lead's target (lead §5, 9.3), and the estimate sits right on it with no margin and about ±4 dB of uncertainty. Measure early, and set the Medium flow between 3.6 and 4.0 L/s so that it meets 45 dBA.
- **Set-up** (K04 §14.2).
  - The quietest, softest room, late in the evening. Fridge, HVAC and computers off. Background 30 dBA or less.
  - The unit on its pan on a hard table, cold, fresh cartridge.
  - Microphone 1.0 m from the puck centre, on a line rising 45° from the table. Nothing reflective within 1 m.
- **Instruments.**
  - A class 2 sound level meter, checked with a 94 dB calibrator if you can borrow one [recalled]. Budget meters bottom out at 30-35 dBA (K04 §14.1): check that yours reads the quiet room's background before you trust a Low reading. The BOM has no class 2 meter (only the UMIK-1, RA-39): borrow one or add it.
  - A calibrated USB microphone (miniDSP UMIK-1) with REW software for spectra [recalled].
  - A phone app is for quick A/B only. Its microphone's self-noise is about 30-35 dBA, so readings below about 38 dBA are not trustworthy (K04).
- **Which fan tells you what.**
  - The 7530 on Rev A (week 3): the first, upper-bound reading (spec 9.4). It is a forward-curved blower, louder than the target wheel (P01: about 48 dBA rated at a lower duty, 53.5 dBA at full speed), and it cannot hold 4.0 L/s hot.
  - The printed wheel on the outrunner (3.3): the production-type wheel, but the ESC's six-step drive whines (P01, K04). An upper bound too, and closer.
  - The printed wheel on the Nidec 24H (RB-23, bench housing on the rig at the same flow and pressure): the quietest drive you can build; its driver type is not confirmed [unverified]. Use it when the outrunner reading is within about 2 dB of 45.
  - The fan OEM's sample is the final check: its RFQ asks for 45 dBA or less at 101 Pa and 4.7 L/s (spec 5.1).
- **Procedure: the general noise map.**
  1. Background: Leq over 30 s, before and after.
  2. Each speed: A-weighted Leq over 30 s at four positions round the unit; energy average and maximum.
  3. Correct for background. A difference under 6 dB is not a valid reading.
  4. Spectrum at each speed and during a slow 20-100 % sweep. Mark shaft rate, blade-pass (7 blades: 504 Hz at 4,320 rpm, spec 5.1) and their harmonics. A line outside those families is a whistle or a resonance. Note the ESC's whine separately.
  5. Dome tap test: tap the dome with a fingertip and record its ring. Keep fan set-points away from those frequencies (K04 §12).
  6. Repeat hot after a cook, and on the 10, 11, 12 and 12.5 in pans.
  7. A/B comparisons at 0.25 m for development only; never quote them.
  8. Compare: the 7530 on Rev A; the printed wheel on each drive; hard-mounted against grommets.
- **Procedure: the Medium set-point step** (do it on Rev A in week 3 for the first value, on the printed wheel in weeks 3-6 for the value that counts).
  1. Start at the firmware default, 3.65 L/s (`MEDIUM_LPS_DEFAULT`).
  2. Put the hot duties (or rpm) from T3 step 5 in the fan profile: the fan's sound follows its speed and pressure, and the lid needs more speed hot than cold for the same room-air flow. Step Medium with the serial command through `m3.60`, `m3.65`, `m3.70`, `m3.80`, `m3.90`, `m4.00` (the 7530 stops at about 3.85-3.9 L/s hot).
  3. At each step, lid on a cold pan on the table: the four-position Leq at 1 m, background-corrected, twice, and the rpm. Separately, on a 230 °C pan (T10), log T_exh and p_dome at the same set-points.
  4. **Choose the highest flow in 3.60-4.00 L/s whose Leq is 45.0 dBA or less** on the production-type wheel. Check at that flow: exhaust 75 °C or less on a 230 °C pan (R11; the estimate is 74.6 °C at 3.65 L/s, at the limit), dome suction 8-15 Pa (R3; 10.8 Pa at 3.65 L/s).
  5. Write the value into `MEDIUM_LPS_DEFAULT`, recompile, and record it with its evidence on the run sheet. The filter-due speed cap depends on it (4,690 rpm at 3.65 L/s, 4,930 rpm at 4.0 L/s, spec 5.3.4); ask for the cap at any other value.
  6. If even 3.60 L/s is above 45 dBA on the printed wheel's quietest drive: leave Medium at 3.60 L/s, note the miss and take it to the lead with the spec's levers (the three CAD details, about −6 Pa; felt liner; grommets; blade count). Never go below 3.60 L/s: lead 9.3 fixes the range.
  7. Then measure Medium at "filter due" with the loaded T12 cartridge at the speed cap (R6: 48 dBA or less; estimate 46.8 dBA at 3.65 L/s).
- **Record.** Leq per position, speed and set-point; background; spectra; rpm; the chosen set-point.
- **Expected** [est., bare fan at 1 m, no installation credit, about ±4 dB; spec 6.2]: Low 42.2, Medium 44.9 dBA at 3.65 L/s and 46.1 dBA at 4.0 L/s, High 52.2 dBA. 45.0 dBA is reached at 3.69 L/s. Medium at filter due 46.8 dBA (3.65 L/s set-point at its 4,690 rpm cap). The enclosed inlet, felt-lined outlet and grommets may be worth 3-6 dB (K04), not counted.
- **Pass** (spec A5, R5, R6). Medium ≤ 45 dBA at the chosen set-point. Goals: Low ≤ 41, High ≤ 52 dBA (missed by 1.2 and 0.2 dB on paper). No tone more than 6 dB above the neighbouring third-octave bands. Medium at filter due ≤ 48 dBA. Rev A with the 7530 is expected to fail; it is the baseline.
- **If it fails.** The levers above; for tones: unequal strut spacing, rounded edges (K04 §12.5). Every claim states its condition: "dBA at 1 m on Medium, table-top, quiet room, new filter".

### T10. Temperatures on electric/induction and gas, and fan-off soaks (spec A3, S1)

- **Purpose.** Map exhaust, glass, puck, grip and cell temperatures. Collect the gas data that sets the fire-trip thresholds (lead 9.4).
- **Set-up.** The thermocouple map (4.0). Dummy cell first; a live cell on electric/induction only, with the 55 °C abort. Rev A first. The sign-off repeats on Rev B on a glass sample, because stainless and polycarbonate domes run at different temperatures from glass (K10 §E4).
- **Procedure.**
  0. **Gas pre-survey (weeks 1-2, spec 9.4).** No prototype electronics on the lid.
     - Mule dome with a Ø50 tube through the 92 mm hole, reaching down to basket level, connected by aluminium flex duct to the Delta bench blower, which stands away from the hob.
     - Room air enters through the annulus round the tube, like the fresh-air path.
     - Set the blower supply voltage for 3 / 3.65 / 4 / 6 L/s from a cold calibration on the flow pan.
     - The blower is rated to 70 °C (P01). Give it at least 1 m of flex duct, log the air at its inlet, and stop if that air passes 70 °C.
     - Air temperature at r 61.5 just above the dome (where the fresh-air inlet will be) and at the head position (40-65 mm up); rim; dome.
     - Three flame settings at each flow, plus 10 min passive (blower off). Empty pan, IR on its floor, 260 °C at most.
  1. **Induction, empty 30 cm cast iron.** Pan floor at 230 °C (IR at three marked spots). Lid on at Medium (the set-point in use) for 20 min to steady state. Then Low 15 min, High 15 min (the highest the fan can). Then Medium on a 260 °C pan for 15 min.
  2. **Food on induction.** Bacon (T12 protocol); two 25 mm strip steaks, 3 min a side (K09 §22).
  3. **Radiant electric:** as step 1, at Medium.
  4. **Gas: the gas-stove test (spec A3).** Rev A on the metal mule (later the Rev B puck on the mule; never the PC dome). Firmware built with `ALLOW_GAS_SURVEY_MODE = true`; type `gasA3` after every reset so the fire stop only logs; the 170 °C thermostat in place; dummy cell; a second person at the hob with the fire kit. Largest burner, flame inside the pan base, low / medium / high flame, at Medium and at High, 10 min each, and one bacon cook. No prototype fan is rated for this: the 7530 is rated to 70 °C (P01) and the outrunner's rating is not known. Keep each run short; replace the fan if it slows or rattles. Heat off if the exhaust passes 150 °C. Afterwards set the build switch back to false and upload.
  5. **30-minute fan-off soak.** At the end of a 260 °C Medium run: heat off, then
     - a. **as the user would**: hold 1 s to switch off. The run-on keeps Low until the exhaust is below 45 °C (10-15 min at most). Log 30 min. This is how the lid now handles the soak without a check-skirt (lead 9.2). Watch whether run-on and guardian alternate (spec Issue 19).
     - b. **worst case**: fan stopped with the run-on and guardian unable to start it (`HOT_LID_WAKE_DEFAULT = false`, then the pod switched off at SW1), lid left on. Log 30 min. On induction, and on radiant electric with the hob still hot.
  6. **Back to back (S1).** Three normal cooks in a row with the live cell (electric/induction only).
- **Record.** All channels at 1 Hz; each maximum and when it occurs; T_exh against p_dome flow; TC1 against room.
- **Expected** [est.; spec 6.3; air-wash working].
  - Exhaust 78 / 75 / 73 / 66 °C at Low / Medium 3.65 / Medium 4.0 / High on a 230 °C pan; 81 °C at Medium on a 260 °C pan.
  - Gas (LOW confidence; 45 °C fresh air assumed): about 103 °C at Medium 4.0 L/s and 95.5 °C at High, so the 85 °C step-up runs High on gas, below the 120 °C rating of the hot-side parts and below the 120 °C arming point of the rate trip. K11 and K03 quote 117-153 °C on a high flame, so A3 may still move the level (electronics Issue 4).
  - **If the air-wash short-circuits** (final-geometry CFD): exhaust only about 32 °C, fresh air about 36 °C, glass 103 °C mean and 118 °C maximum inside, tray about 177 °C, and about two thirds of the 0.3 g/s of steam condensing inside the lid [CFD, reviewed]. A cool exhaust is a symptom, not a benefit: check T5 before you read anything into T_exh.
  - Soak with the fan stopped: deck about 61 °C, cartridge about 85 °C, cell about 37 °C (K09, isolated mount, D1 geometry).
- **Pass.**
  - Exhaust ≤ 75 °C at Medium on electric/induction with a 230 °C pan (R11).
  - Exhaust ≤ 85 °C continuous on electric/induction with the step-up working; hot-side parts (deck, hub, nut, cap and potting) ≤ 120 °C (lead 9.4, spec A3).
  - Cell ≤ 45 °C in use (R13). Grip ≤ 50 °C, puck top ≤ 60 °C (R14). Knuckle air ≤ 45 °C (U1).
  - Rim and trim band ≤ 230 °C (A3).
  - Soak: fan deck ≤ 70 °C, cartridge ≤ 90 °C, cell ≤ 45 °C (K09 test T5), with the run-on (5a), and record the worst case (5b).
  - **Gas: record the highest exhaust temperature in normal gas cooking, at every flame and speed.** The lead sets the fire-trip level, the rate-trip arming point and the 170 °C thermostat from it (lead 9.4); the spec's rule puts the thermostat at least 25 K above the measured gas maximum (spec 5.3.1). Until then: no gas cooking with the fire stop enabled.
- **If it fails.** Exhaust high: confirm the flow (T3) before anything else. Exhaust suspiciously low and glass hot: the short circuit (T5). Deck or cell hot in the soak: the thermal-break mount (three lugs, lip seal, air gap) and the run-on. Gas too hot for the trips: lead decision on the gas rating.

### T11. Runtime per charge and electrical checks (spec E1, E2)

- **Purpose.** Cooks per charge; the protection behaves.
- **Set-up.** Full charge (log the charge too). Lid on the flow pan, cold, clean cartridge, so the fan sees its real load.
- **Procedure.**
  1. **E1 first**, on the bench supply in place of the cell (electronics A9 stages 4, 5 and 8):
     - the highest current the firmware allows (High just above 3.50 V, the lowest voltage at which it allows High) for 10 min: no trip of the protection board (5 A or more) and the 5 A fuse intact; record the current;
     - the button and ring logic of lead §3 (first press Medium; short presses Medium → High → Low → Medium; hold 1 s for off), including the cap held down for 60 s: it turns off once and stays off, and a held cap never starts the fan;
     - charging from a C-to-C and an A-to-C cable; charging refused outside 5-43 °C (test plug on the cell NTC);
     - with the microcontroller erased, held in reset or removed: no fan with USB connected; no fan without a cartridge; the fan rail at 0 V (the true-off check, lead 9.6); the 170 °C thermostat cuts the fan (T16);
     - open and short the exhaust NTC while running: the fan goes to High, the ring blinks red, a 1 s hold still switches it off (lead 9.4);
     - force a fire stop, then plug and unplug the cable, remove and refit the puck, and reset the microcontroller with the exhaust probe held above 60 °C: the fan stays off and the ring stays in fire stop until the exhaust is below 60 °C and the cap is pressed.
  2. Scripted typical cook (or by hand on a timer), repeated to cut-off. On a tray, with you nearby.
  3. Continuous Medium to cut-off, on a second charge.
  4. Charge time and cell temperature rise.
- **Record.** V_bat, P_fan (INA219), T_cell; cooks completed; hours; charge time.
- **Expected** [est.; spec 6.4, production fan]: 9.7 typical cooks per charge with Medium at 3.65 L/s (7.4 at end of cell life); 8.9 (6.7) at 4.0 L/s. Continuous Medium 3.1 h at 3.65 L/s, 2.6 h at 4.0 L/s; Low 4.3 h; High 1.1 h; a protected reserve of about 56 min at Low; charge about 3.3 h. On Rev A the 7530 draws much more: continuous Medium about 1.5-2 h (electronics A12.8 [est.]), so roughly 5-6 typical cooks.
- **Pass.**
  - ≥ 8 cooks new, ≥ 6 at end of cell life (R16). This applies only with the production-type fan: no prototype fan can show it (section 6).
  - ≥ 3 h continuous Medium (R16; met on paper only at 3.65 L/s); reserve ≥ 45 min at Low; charge ≤ 3.5 h (R17).
  - No protection trip at the highest allowed current (E1). Every interlock works with the microcontroller erased (R23).
- **If it fails.** Runtime low: measure P_fan against the 2.10 W Medium target at 3.65 L/s (2.50 W at 4.0 L/s; spec 5.1), and the boost efficiency. Trips: the protection board's rating (5 A or more) and the wiring.

### T12. Cartridge life: bacon protocol (spec F3)

- **Purpose.** Cooks to "filter due", the grease path of the up-flow pack, and data for the life estimator.
- **Protocol** (proposed, built from K09 §19 and §22; the K03 protocol the spec cites does not exist, section 6):
  1. Bacon: 8 slices, 225 ± 10 g, the same brand and cut every time, straight from the fridge.
  2. The same 30 cm cast-iron pan; induction at a fixed setting; preheat with the lid on to a 200 °C pan floor (IR, three spots).
  3. Before heating, run 60 s at the fixed Medium duty and log rpm and P_fan. This is the estimator signal.
  4. Bacon in, lid on at Medium. 4 min; flip (lid up 10 s or less); 4 min. Heat off; run-on as the firmware does it.
  5. Weigh the cooked bacon and the poured-off fat.
  6. Basket and mesh into the dishwasher after every cook. This also counts for T13.
  7. Cartridge: let it cool 30 min in a closed box. Weigh it without its plug to 0.01 g, next to an unused control cartridge weighed at the same time (this corrects for humidity). Weigh the plug separately.
  8. **Grease path (lead 9.2).** Look at the underside of the pack, the down-gap and the dirty plenum with a torch: grease should collect on the underside of the media and drip onto the tray, not pool in the down-gap or the plenum. Photograph them.
  9. Pack Δp on the rig at 4 L/s cold after every cook. Full efficiency (T6) at cooks 5, 10, 20 and 25.
  10. Stop at 25 cooks, or when the pack Δp reaches 2 × clean.
- **Record.** Mass gain per cook; Δp; rpm and P_fan at the fixed duty; fat mass; grease photos; room temperature and RH.
- **Expected** [est.]: about 120 mg per typical cook reaches the cartridge (spec 5.2). K06's 15-30 g/m² holding capacity on the 0.099 m² pack is 1.5-3.0 g before the Δp doubles: about 12-25 typical cooks by mass. The spec's own figure, area-scaled from K06's cook counts, is 19-37 cooks, "about 30" (section 6). Carbon 18-36 cooks. Bacon is a heavy load, so cooks-to-due on bacon will read low.
- **Pass** (spec F3, R9). Media Δp ≤ 2 × clean after 20 cooks. The estimator flags 2 × within ±15 %. A projection of ≥ 25 typical cooks (goal 35). Grease drains to the tray, not into the down-gap.
- **If it fails.** Grams per cook high: the mesh stage and the U-turn must catch more grease before the pack. Δp climbs fast: check that the underside drains (drip points, tray lip). Then tell the lead: life sets the cartridge cost per cook.

### T13. Dishwasher cycles (spec S4, R21)

- **Purpose.** The washable parts survive.
- **Parts.** Basket with its mesh sleeve and tray, silicone gaskets, the donor rim and the cast 12.5 in ring, a glass sample with frit (when one exists), and a trim-band sample if the factory sends one. Not the PC dome, the puck, the cartridge, or the printed hub and nut (not production material).
- **Procedure.**
  1. Passivate the 304 parts first.
  2. Normal cycle, standard detergent, one to three cycles a day. Every bacon cook adds one.
  3. Inspect every 10 cycles: rust or tea staining; rivets and seams; mesh shape; silicone tack or swelling; the glass hole edge under a loupe; frit colour against a grey-card photo; the trim band on its edge.
  4. Once: does a Ø330 dome assembly fit your dishwasher's bottom rack, and the basket the top rack (spec Issue 15)?
- **Pass.** Interim, at 50 cycles within the 8 weeks: no rust, no loose rivet or seam, mesh flat, no glass chips. The full 300 cycles (R21) come later, on production-material parts.
- **If it fails.** Electropolish; welded seams instead of rivets; another silicone grade.

### T14. Handling and mechanics (spec U1, S4)

- **Purpose.** One-handed use is safe and obvious, and the lid never separates from the module.
- **Rules.** Users handle a warm lid, not a hot one; knuckle-air temperature comes from T10. Every user signs the confidentiality note. No photos.
- **Part A: users.** 8-10 people, at least 3 with small hands; bare oily fingers, then an oven mitt.
  1. Lift the lid off the pan one-handed by the head and its 10 mm neck. Set it rim-down on the counter.
  2. Tilt the far edge up 30-40 mm as if to flip food, then to 90°.
  3. Slide the lid 50 mm sideways on the pan, and back.
  4. Press the cap, the first time without instructions: on (Medium), step to High, Low, Medium; hold 1 s for off. Read the speed from the ring; read the amber (filter due) and red (fault, low battery) states.
  5. Twist the puck off and on. Change the cartridge: unhook the basket, fit a new cartridge, reset the counter in the 10 s window.
  6. Tall food on the 10 in pan (T18 part C).
  Record: success unaided, time, errors, comfort (1-5), any touch on the glass or the exhaust, comments. The finger clearance under the head is 10.2-10.4 mm (CAD v3) against K14's 12-14 mm: ask about it.
- **Part B: bench** (Rev A parts, then Rev B parts).
  1. Bayonet: 200 N axial for 60 s, and 3 N·m bending. Mount a spare hub and nut on a 6 mm aluminium or plywood plate with a 92 mm hole (a stand-in for the glass), lock the puck on, clamp the head in padded jaws, and hang about 20.4 kg from the plate. Hang it over a padded box with a 20-30 mm drop, feet clear. For the bending load, clamp the plate flat and hang about 3.1 kg from a bar fixed across the head, 100 mm from the axis. At room temperature, and again with hub and deck heated to about 85 °C. Never hang loads from a glass sample.
  2. Release torque: a lever fixed to the puck and a luggage scale. At 100 mm, 0.5-1.0 N·m reads 0.5-1.0 kg.
  3. Unintended unlock: on the pan, push down and twist the head as a user might. Record whether it unlocks (K14 audit).
  4. **Hub slip torque on glass** (lead 9.8; R22). On one sacrificial glass sample, lying convex side up on a rubber mat inside the box, held by a padded strap round its edge: lock the puck on and turn it with a lever and the luggage scale at 100 mm. At 3.1 kg (3 N·m) the hub must not turn on the glass and the nut must not back off. Gloves and glasses. Repeat after a hot run.
  5. Lift cycles: 500 oily cycles by hand or with a simple cam jig, checking the detent every 100. The full 10,000 (R22) come before tooling freeze.
  6. Rest stability: lid rim-down on the counter; push sideways at the head; record the force or angle at which it tips.
  7. Puck drop: the puck alone, with the dummy cell, three drops from 0.9 m onto wood (S4).
  8. Lid drop onto the module: the full lid upside down, three drops from 150 mm onto a wooden counter, landing on the head. The PC dome first; then one sacrificial glass sample, taped, in a box, with glasses and gloves.
- **Pass.**
  - ≥ 8 of 10 users succeed unaided (U1); knuckle air ≤ 45 °C.
  - No release or damage at 200 N and 3 N·m (R22). Release torque 0.5-1.0 N·m. No unintended unlock. No hub slip below 3 N·m.
  - Puck drop: cell enclosed and undented, cap shut (S4).
  - Lid drop: no glass fracture, hub and nut intact, bayonet still locked (proposed; the spec has no lid-drop criterion).
- **If it fails.** Grip: undercut and finger clearance (K14). Bayonet: lug and hook sections, detent, material. Slip: gasket thickness and hardness, the nut's locking tab. A lid drop that breaks glass is a safety finding: tell the lead at once.

### T15. Fan-off steam path without a check-skirt (spec S2, R15)

- **Purpose.** With the fan off (flat cell, fire stop, cable in, no cartridge) and no check-skirt (lead 9.2), find where the steam and fumes go, how much leaves by the fresh-air path, and whether the cell and the head stay cool.
- **Set-up.**
  - The stainless mule (never the PC dome), dummy cell.
  - Thermocouples: fresh-air inlet air (TC1), outlet air, grip surface, air 10 mm below the head, cartridge cap and potting (TC10), deck.
  - A strip of moisture-indicator paper inside the head and one in the under-deck channel.
  - A dark background and side light to see the steam.
  - Guardian and run-on unable to start the fan (`HOT_LID_WAKE_DEFAULT = false`, pod off at SW1).
- **Procedure.**
  1. 2 L of water at a rolling boil; lid on; fan off; 60 min.
  2. Dry abuse: 30 min on an empty pan at 250 °C, fan off (S2).
  3. Steps 1 and 2 on induction first, then on gas (S2 asks for both), dummy cell only, deck in PPS-CF, with the stop rules in 4.0. On gas, follow the gas rules of section 1 (second person, fire kit).
  4. Outflow through the fresh-air inlet (S2 asks for it): film the steam leaving the inlet gap and the outlet; log TC1 and the outlet air. If you have the anemometer, read the air speed at four points round the inlet gap.
  5. Wetted pack: after step 1, dry the cartridge (24 h in moving air) and re-measure its pack Δp on the rig.
  6. A live cell only if the dummy stays at or below 55 °C, with the 55 °C abort. Never on gas.
  7. Optional experiment only: repeat step 1 with a cast check-skirt fitted, logged as "skirt in".
- **Record.** Where the steam leaves (video); all temperatures; water on the indicators; pack Δp before and after; any deformation.
- **Pass** (spec S2, R13, R15; K11).
  - Dummy cell ≤ 60 °C (goal) and ≤ 75 °C (must).
  - Grip ≤ 60 °C. No water at the board.
  - Cartridge cap, potting and frame ≤ 150 °C and undeformed (potting rated 140 °C or more, lead 9.2).
  - Outflow through the fresh-air inlet measured and recorded (no pass mark in the spec).
  - Pack Δp back within 10 % of its clean value once dry.
- **If it fails.** Steam at the grip or water at the board: deflect the steam, or a guardian that keeps a minimum speed (K11); tell the lead before re-introducing the skirt (lead 9.2 keeps it only as an experiment). Cell hot: the K11 options. Pack does not recover: a drip shield over the clean face under the chimney (spec 7.5, Issue 21).

### T16. Over-temperature and fire-trip check (spec S3 home part, E1, R23)

**At home you test the trips with controlled heat, never with flame.** Run this before the first hot cook on Rev A, and again on Rev B.

- **Set-up.** Puck off the lid, on the bench, on a metal tray, fan at Medium, powered from the current-limited bench supply in place of the cell (no live cell near the hot-air gun). A magnet held at the Hall sensor (test only; remove it after). The glass-bead exhaust NTC pulled out on its leads, with a reference thermocouple tied to it. Normal build: `ALLOW_GAS_SURVEY_MODE = false`.
- **Procedure.**
  1. **Level trip.** Heat the NTC slowly with a hot-air gun aimed at the bead only; shield the plastic with foil. Keep the rise under about 2 K/s once above 120 °C (watch the CSV), or the rate trip fires first and the level trip is not tested. Stop heating when the fan trips, and at 170 °C at the latest (the bead is rated to 270 °C [WEB P03]). The fan must stop and latch when T_exh passes **150 °C** (lead 9.4, provisional).
  2. **Rate trip.** Bring the NTC to between 120 and 150 °C, then heat it fast (more than 5 K/s). The fan must stop within 3 s. Then check that a fast rise **below** 120 °C does not trip it (the rate trip is armed only above 120 °C).
  3. **Latch.** It must stay off until T_exh is below 60 °C and the button is pressed. Then trip it again, reset the microcontroller while T_exh is still above 60 °C, and check that the fan stays off (4.0, rules for the hooks).
  4. **Sensor fault.** Open, then short, the NTC lead while running below 120 °C: the fan goes to High, the ring blinks red, a 1 s hold switches it off (lead 9.4). Open it while it reads above 120 °C: fire stop.
  5. **Thermostat.** The 170 °C thermostat alone on an aluminium block on the hot plate, with a thermocouple. Note where it opens and where it recloses. Then in circuit, with the microcontroller erased: heating it stops the fan.
  6. **Pack cut-off.** The Bourns SC72AAA alone on the aluminium block, never attached to a cell: note where it opens (rated 72 °C) and where it recloses (about 40 °C [WEB P03]). Lead 9.5 and spec S2 need it open by 77 °C.
  7. **The other hardware layers with the microcontroller erased** (R23): USB present, no fan; no cartridge, no fan; fan rail at 0 V in OFF (the true-off check); cell NTC hot, no charge.
  The NTC test plugs of electronics A9 stage 8 (180 Ω reads about 155 °C, 330 Ω about 128 °C, 560 Ω about 108 °C on the default curve) repeat steps 1-4 electrically; run them as well.
- **Record.** CSV (T_exh, fault, events, rpm); the reference thermocouple; stop time from video.
- **Pass.** The fan stops within 3 s of either trip and stays latched, also across a reset. No trip on a fast rise below 120 °C. The sensor fault runs High and can be switched off. The thermostat opens at 170 °C within its tolerance. The pack cut-off opens by 77 °C. Every hardware layer works with the microcontroller erased.
- **If it fails.** Fix it before any further hot test.

The **flare test itself (S3) is lab-only**: see 4.20.

### T17. Glass sample acceptance (spec G1, S4 glass)

- **Purpose.** Check the factory glass before it goes on a pan.
- **Procedure.**
  1. Measure every sample: OD; thickness; hole diameter at three angles (printed go/no-go gauges at 91.5 and 92.5 mm); dome radius with a printed R172 template and the rise (hole edge to glass edge, about 66 mm; 62-68 mm is accepted only if T18 holds, lead 8.2); mass to 1 g (about 533 g bare at 3.0 mm, 541 g with frit; spec 3.1).
  2. Hole and edge under a loupe. Reject chips over 0.5 mm.
  3. Look at the quench pattern between two polarising sheets. Compare samples; a faint or uneven pattern round the hole is a warning [recalled method].
  4. Sacrifice one sample per thickness: five thermal shocks from 180 °C (checked oven) into a cold rinse (S4). Lift it out with oven gloves over the cut-resistant gloves, set it convex side up in a plastic tub inside the box (never on metal or stone), and pour 1-2 L of cold tap water over it from a jug; stand back. Tap water at about 15 °C makes this about ΔT 165 K, a proof test below the RFQ's 180 K. Then tape the convex face, centre-punch near the edge, and count the fragments in a 50 × 50 mm square, and in one at the hole. Glasses, gloves, inside a box.
  5. Fit check: hub, 1.5-2 mm gaskets (lead 9.8) and nut reach the hard stop with no radial contact between glass and plastic (1.25 mm clearance).
  6. Run T18 on every sample that passes.
- **Pass.** Dimensions within the RFQ tolerances. No edge chips. Survives five shocks. Fragment count meets the factory's stated standard for that thickness. Fits. T18 holds.
- **If it fails.** Second factory; then the Ø300/Ø100 fallback (lead D2). 3.2 mm glass breaks the mass limit with the trim band (1,134 g), so it is a comparison only (lead 9.8).

### T18. Food headroom, pan fit, height and mass (lead 8.1, 8.4-8.6, 9.2; spec R18-R20, R28) [§10]

- **Purpose.** Prove the hard 30 mm of food headroom on every pan seat, and check the height and mass limits, with gauges you can trust more than a ruler.
- **The numbers** [CAD v3; spec 3.2, R18-R20]. Tray underside 30.0 / 37.0 / 37.4 / 37.9 mm above the pan-rim plane of the 10 / 11 / 12 / 12.5 in seats; the 10 in seat is the worst case, with **no margin**. The larger pans sit about 7 mm lower on their land. The 10 in seat plane is about 0.2 mm below the plane of the glass edge (z −66.0 against −65.8). Height above the pan rim 126 / 133.0 / 133.4 / 133.9 mm; 126 / 332 = 0.380 (rule ≤ 0.38 on the 10 in seat; the larger pans read 0.40, spec Issue 9). About 60 mm above the glass at the hole. Lid 1,097.6 g against the 1,100 g limit.
- [§10] **What lead section 10 changes here.** All four seats move to one plane at z −73 (10.2 item 1), so the lid sits about 133 mm above every pan rim; the headroom becomes 30 mm under the basket's dish and 37 mm under its flange on every pan; the mass target stays 1,100 g with a 1,120 g hard limit (10.6). The gauges and the method below do not change. The new seat plane lies about 7.2 mm below the glass-edge plane (z −73 against −65.8), so the bridge-gauge post gets shorter by that much (about 22.8 mm for the dish); check both the dish (30 mm) and the flange (37 mm) once spec D4 gives the final values.
- **Gauges** (print in PETG; check each with calipers).
  - **Pan gauge (go/no-go), one per pan.** Lay a straightedge across the pan rim through the centre and measure down to the floor at the centre with the calipers' depth rod: that is d. Print a hollow block (about Ø40) of height d + 29.0 mm. On its top press a 1.0 mm layer of modelling clay flat between two 1.0 mm shims, so the clay top is d + 30.0 mm. Label it with the pan size.
  - **Bridge gauge (go/no-go), for glass samples.** A stiff straight bar about 300 mm long with a printed post at its centre whose tip, with its 1.0 mm clay pad, sits 29.8 mm below the bar's underside. It checks the tray against the glass-edge plane, so it reads the production seat height whatever donor rim you use.
  - **r 100 post (information).** A second pan-gauge block of height d + 38.0 mm (clay included), stood 100 mm from the centre of the 10 in pan.
- **Procedure.**
  - **Part A: every build (Rev A, Rev B on PC, each glass sample), every pan it seals.**
    1. Stand the pan gauge on the pan floor under the centre of the tray. Lower the lid gently onto the pan; do not press. Lift it straight off.
    2. **GO**: the clay is untouched and the lid sat level and sealed (no rocking when you press lightly at four points on the rim). **NO-GO**: any mark in the clay, or the lid rocked: the headroom is under 30 mm.
    3. On a NO-GO, find the real value: swap in a block of d + 25.0 mm and measure the gap with stacked feeler gauges through the clear dome, or read the clay imprint.
    4. On the 10 in pan only: the r 100 post. Record whether the glass touches its clay. CAD v3 puts the glass underside 36.5 mm and its top surface 40.2 mm above the 10 in plane at r 100; the lead has not yet said which surface the 38 mm rule means (spec Issue 8), so record, do not judge.
  - **Part B: every glass sample, before the rim goes on.** Fit the hub, nut, a cartridge and the basket. Turn the dome over and rest it in a padded pot so the glass edge is level. Lay the bridge gauge across the edge through the centre. **GO**: the bar rests on the glass edge at both ends and the clay is untouched. NO-GO: the tray is less than 30 mm below the production 10 in seat plane. A sample with a rise under about 66 mm will usually fail: the seats move up with the glass edge (3.5).
  - **Part C: food** (with T14). Tall food on the 10 in pan, for example bone-in chicken thighs standing up or a 76-78 mm roast: nothing touches the basket.
  - **Part D: height.** On glass, on the 10 in pan: height of the head top above the pan rim (straightedge across the rim, ruler to the head top), about 126 mm; height above the glass at the hole, about 60 mm; lid diameter. Ratio ≤ 0.38. Repeat on the larger pans (about 133-134 mm) and record. On a taller-cap fallback puck add the 14 mm and say so.
  - **Part E: mass.** Weigh the glass sample with its frit to 1 g. Add the CAD v3 masses of the other groups (rim with trim 139.2 g, hub/nut/gaskets 67.5 g, basket 64.0 g, cartridge 83.2 g, puck 118.5 g, head 83.8 g: 556.2 g together [CAD v3]) and compare with 1,100 g. That leaves 543.8 g for the glass with frit [calc]: a sample only about 0.4 % over its nominal 541 g uses up the whole margin. The 1.5-2 mm gaskets of lead 9.8 add 3-7 g more (spec Issue 4). Printed and laser-cut prototype parts do not weigh like production parts, so weigh them only for information.
- **Record.** GO or NO-GO per pan and build; measured headroom where NO-GO; glass at r 100; heights; masses; photos of the clay.
- **Pass** (hard requirements). GO on all four seats with production-type cartridge and basket dimensions (tray underside 20.5 mm below the cap top at r 58, 3.2 F); bridge gauge GO on the chosen glass; height ratio ≤ 0.38 on the 10 in seat; complete lid ≤ 1,100 g by Part E on the D3 parts (lead 10.6: target 1,100 g, hard limit 1,120 g once the 10 in fin is extended). Any miss goes to the lead (lead 8.5 lets the head and neck come down before anything else changes).
- **If it fails.** Headroom: first check the basket depth and the slot heights (a cap sitting low takes the tray with it), then the glass rise and the rim's seat height. Height: the head and neck first (lead 8.5). Mass: the spec's mass-down levers (upper shell, basket gauge, cap wall; spec Issue 4), or the all-silicone rim (1,053 g).

### 4.19 Tests mapped to the spec's gates (spec 9.3)

| Plan test | Spec ID | Stage | Gate |
|---|---|---|---|
| T1 | F0 | Gate 0 | G0 |
| T2 | F1 | Gate 0 | G0 (lead D3) |
| T3 | A1, F1 (pack and path), CFD-7 check | Gate 0 (fans, cartridge box), Rev A, Rev B | G0, GA, GB |
| T4 | A1, A2, R3, R4, R28 | Rev A, Rev B (four pans) | GA, GB |
| T5 | Lead 10.7 dome-sweep test, A2, A4; CFD-2 and CFD-3 checks | Rev A puck on the PC dome (week 3), Rev B | GA (basket and cap for Rev B), GB |
| T6 | F1, F3 | Gate 0, then alongside T12 | G0, GB |
| T7 | Supports the R4/R7 claims (K03 test 5) | Rev B | GB |
| T8 | F2 | Rev B (panel); lab (probe) | GB (lead D4) |
| T9 | A5, R5, R6; the Medium set-point (lead 9.3) | Rev A baseline, Rev B fan on the rig, Rev B | GA (first value), GB (final value) |
| T10 | A3 (incl. the gas-stove test), S1 | Rev A; Rev B on glass | GA (gas data), GB |
| T11 | E1, E2 | Rev A (E1), Rev B (E2) | GB |
| T12 | F3 | Rev A | GB |
| T13 | S4 (dishwasher), R21 | Runs alongside | GB (interim) |
| T14 | U1, S4 (mechanical), R22 | Rev A bench, Rev B users, glass (slip torque) | GB |
| T15 | S2 | Rev A; Rev B puck on the metal dome | GB |
| T16 | S3 (home part), E1, R23 | Rev A before hot tests; Rev B | Before any hot work |
| T17 | G1, S4 (glass) | Glass samples | G1, GB |
| T18 | R18, R19, R20, R28 (lead 8.1, 8.4-8.6, 9.2) | Every build; glass samples | GB |
| Lab | S3 flare, F2 toluene, 10,000 lift cycles, 300 dishwasher cycles, sound power | After week 8 | Tooling freeze |

### 4.20 What needs a lab, and what to ask for

| Test | Why not at home | What the lab needs |
|---|---|---|
| Flare / fire test (S3; K11 test 15) | It is a deliberate oil fire | A fire-rated bay or outdoor fire-training area; a trained operator; class K and CO₂ extinguishers; a metal cover. A small measured quantity of oil ignited in the pan under the metal dome (never the PC dome), fan on High; a thermocouple at the basket band; the exhaust NTC logged; video. Pass: fan stops ≤ 3 s after flame reaches the basket; no flame past the mesh; flame out ≤ 60 s with the lid on. Ask a university fire-protection lab, or the safety lab at a preliminary design review (K11 §10). Ask too whether the cartridge frame must be flame-retardant or metal (lead 9.8) |
| Oil-loaded cartridge self-heating (K09 §14.1) | Oily-rag ignition risk in a home oven | Load a cartridge with 10-20 g of used oil, hold it at 140 °C for hours with a thermocouple in the core, and watch for the core rising above the oven temperature |
| Carbon single pass on toluene (F2, R8) | Toxic solvent; needs a fume hood and a PID | A university lab with a PID |
| Particle number; PM1 below 0.3 µm | Cheap optical sensors cannot see it | A condensation particle counter or SMPS (university lab) |
| Declared noise (sound power) | Needs a qualified room | ISO 3744 / IEC 60704 lab ($1,500-4,000, K11 [recalled]) |
| 10,000 lift cycles; 300 dishwasher cycles | Time | A jig or a lab, on production-material parts |
| Live-cell fan-off abuse beyond the dummy | Cell hazard | A battery lab, as part of the IEC 62133-2 and product safety work |

---

## 5. Schedule, budget and risk

### 5.1 Calendar

Weeks 4 and 5 are the holidays: parcels slow down and the makerspace may close. If you travel, slide weeks 4-5 by two weeks. Only the supplier lead times are tied to dates.

| Week | Dates | Build | Test | Suppliers and admin | Decision |
|---|---|---|---|---|---|
| 0 | 23-29 Nov | CAD for the rig, rings, combs, test caps and the 7530 adapter deck (D3 sizes from CAD v3); draw the 7-blade wheel and its hub; compile firmware 0.3 | — | All RFQs (glass R 172; filter OEM flat disc; fan OEM at the D3 points; stamping Ø148 basket and trim band); all Gate 0 and Rev A orders, with the Delta blower, donor panels, potting silicone and the 170 °C thermostats; PC dome, outrunner and ESC sets; safety kit; makerspace; attorney | — |
| 1 | 30 Nov-6 Dec | Rig; mule dome cut; flow pan; electronics pod (electronics A9 stages 1-5); first donor-panel cartridge; first pleated strip; order the wheels (RB-19) | T1; T10 step 0 (gas pre-survey, no electronics on the lid) | Chase the glass answers | — |
| 2 | 7-13 Dec | At least four cartridges; Rev A assembly; outrunner on its bench mount | T2; T3 (fans incl. the Delta; cartridge box with split taps; cold stack); T4 cold; T16; T11-E1; T6 new | Glass written answer; order samples | **G0** (end of week): media (lead D3), cartridge recipe (donor or pleated, potting), pack and path against the F1 limits, plug grade (lead D4, preliminary) |
| 3 | 14-20 Dec | Cut the PC dome and drill its taped hole ring; Rev A puck on the PC dome with the D3 basket as drawn; the section-10 basket and nozzle cap as soon as CAD V4 releases them; wheels arrive: balance and proof spin | **T5 first** (timed dome-sweep fog test, lead 10.7: D3 as drawn, hole ring open, then the section-10 parts); T3 hot (p_dome flow meter, hot duties); T4; T10 steps 1-3 and 5 on Rev A (electric/induction); T9 baseline on the 7530 and the first Medium set-point; T3 and T9 on the printed wheel; T12 starts (one cook a day); T14-B bayonet | Filter OEM and fan OEM quotes in; T5 videos and times to the lead the same day | — |
| 4 | 21-27 Dec | Order Rev B prints after the GA rulings (head and neck can go earlier); taller caps as the fallback | T10 step 4 (gas-stove test A3 on Rev A, fire stop log-only); T12; T13; T15 on Rev A (dummy cell); T11 runtime on Rev A | — | **GA** (start of week): the basket and cap for Rev B (lead, from the section-10 CFD fix study and T5); the first Medium set-point; Rev B fan route (wheel or taller cap); gas data for the fire thresholds; CAD details of spec 6.1; go Rev B |
| 5 | 28 Dec-3 Jan | Rev B assembly with tethered electronics; cast the 12.5 in ring | T12; T13; T16 on Rev B | Glass samples may arrive | — |
| 6 | 4-10 Jan | Rev B on the PC dome | T3, T4 (all four pans), T5, and T9 with the Medium set-point step on Rev B; T7 room smoke; T17 and T18 as samples land | Pilot glass quotes before the New Year closures | Lead's ruling on the fire thresholds from the A3 data |
| 7 | 11-17 Jan | Rev B moved onto a glass sample | T10 on glass (sign-off, electric/induction); T15 with the Rev B puck on the metal dome; T18 on glass; T14 slip torque; T8 odour panel; T14-A users; T11 with the Rev B fan | Book the lab tests (4.20) | — |
| 8 | 18-24 Jan | Fixes | T12 ends (25 cooks); T6 loaded; T9 at filter due; T13 interim (50 cycles); data review | Provisional filed before any public demo | **GB**: prototype accepted; freeze for tooling quotes (spec 9.4), with the conditions in 5.3 |

### 5.2 What runs in parallel

- **Filter track** (rig, media, cartridges, loading) beside the **mule track** from week 1. One person can do both: potting lifts cure for 24-48 h at a time.
- **Rev B fan track** (wheel drawing, prints, balance, proof spin, rig curve) in weeks 0-3, so GA can choose the wheel or the taller cap.
- **Electronics and firmware** in the evenings of weeks 0-2: the first compile, then electronics A9.
- **Suppliers** (glass, filter OEM, fan OEM) in the background from week 0. They decide when Rev B moves to glass.
- **Long, low-effort tests** every day from week 3: one bacon cook (T12), which also gives one dishwasher cycle (T13).
- **People tests** (T7 room, T8 panel, T14 users) need people and rooms: weeks 6-7, when people are back.
- **The CAD release and the GA rulings** gate the Rev B prints of the cap, basket and puck shell. If they are not ready by the end of week 4, Rev B slips week for week; the head, neck and halo do not wait.

### 5.3 Decision points

| Gate | When | What you decide | On what evidence |
|---|---|---|---|
| G0 | End of week 2 | Media grade (lead D3); cartridge build recipe (donor disc or pleated strip; potting); whether the pack and path meet F1 (≤ 42 and ≤ 72 Pa at 4.0 L/s cold); plug grade and length (lead D4, preliminary) | T1, T2, T3 (cartridge box and split taps), T6 new |
| G1 | Week 2 (answers); weeks 4-7 (samples) | Ø280/Ø92 or Ø300/Ø100 (lead D2); which form (rise) | Written factory answers; T17; T18 part B |
| GA | Start of week 4 | With the lead: the basket, cap and puck for Rev B (section-10 baseline or one of its fallbacks, lead 10.4); the first Medium set-point; Rev B fan route (wheel or taller cap, lead 9.7); the gas data for the fire thresholds (lead 9.4); go Rev B | T5 on the PC dome and the CFD fix study; T3, T4, T9, T10 on Rev A; the Rev B wheel on the rig |
| GB | Week 8 | Is this the prototype you are happy with? Freeze for tooling RFQs | The list below |

**"Happy with" at GB means**, on Rev B with a glass sample:
- containment and dome pressure pass on all four pan sizes (T4);
- the dome sweep passes T5 on the built basket and cap (timed clearance within 1.15 s per litre, fresh air past r 120 before it enters the basket), backed by the CFD fix study meeting lead 10.5 (short-circuit 20 % or less, flushing 2 L/s or more, dome dew point 65 °C or lower);
- the pack and path meet F1 (T3, T6), and the cartridge losses are checked by the split taps or CFD-7;
- temperatures pass on electric/induction (T10), the gas maximum is known, and the lead has set the fire thresholds from it;
- single pass ≥ 65 % PM2.5 (T6);
- the fan-off steam path passes without a skirt (T15), and every hardware safety layer works with the microcontroller erased (T16);
- 8 of 10 users succeed (T14); no glass failure in T14 or T17; no hub slip below 3 N·m;
- the cartridge-life trend projects ≥ 25 cooks, and grease drains to the tray (T12);
- **the Medium set-point is chosen** (3.60-4.00 L/s) and measured at 45 dBA or less with the printed wheel, or a written plan if no quiet enough drive was available (T9);
- a written glass confirmation from a factory;
- **T18 holds**: 30 mm food headroom on all four seats, height ratio, the mass limit (1,100 g on D3; 1,120 g hard limit under lead 10.6); or the lead has signed off each miss.

Anything not met is listed with its fix and an owner. The lab items (4.20) are booked.

### 5.4 Budget per stage (totals only)

Line items and their tags are in the BOM (`docs/BOM_and_cost.md` section 3; `docs/bom_prototype.csv`), the cost authority (lead 9.1). The stage totals below are the BOM's "required" totals after its revision for D3. They include reusable instruments, the safety kit the BOM lists, and an unverified 30 % import duty plus $20 handling per China parcel. Very few prices are quoted.

| Stage | Total | Basis |
|---|---|---|
| Gate 0 (rig, Delta bench blower, instruments, media and honeycomb samples, donor mini-pleat panels, potting silicone, extinguisher and fire blanket) | about $660 | BOM Gate 0 total $660.39 ($348 parts, $280 reusable, $32 duty) |
| Rev A (dome, two 7530s, electronics with the 24-pixel ring and the fan-supply switch, cells and protection boards, printed parts, Ø148 basket, logger, UMIK-1, charging bag) | about $1,014 | BOM Rev A total $1,014.17 ($659 parts, $355 reusable) |
| Rev B, including two glass-sample lots, OEM flat-disc cartridge samples, the Rev B fan route and the 12.5 in ring mould | about $2,949 | BOM Rev B total $2,948.92 (glass $840, OEM cartridges $400, wheels with outrunner and ESC sets and taller caps $192 plus two fallback 7530s $46, duty $706) |
| BOM items marked optional that this plan uses | about $77-197 | Optical tachometer RB-25 ($20; the ESC profile has no tach); hardened nozzle RA-27 ($25, unless the makerspace printer has one); Nidec 24H bench motor RB-23 ($32, the quiet drive for T9); anemometer RA-45 ($120, optional: borrow one or use the bag method) |
| Not in the BOM: safety extras (glasses, cut-resistant gloves, P2 masks, CO alarm), Pico, class 2 sound meter (or borrow), clear guard box for wheel spins, knife-edge stand, MDF, plywood, tote, modelling clay, sundries | about $250-450 | [unverified] |
| Pans and a portable induction hob, if you do not own them (10, 11, 12 and 12.5 in pans, a spouted skillet, a 30 cm cast-iron pan) | about $100-250 | [unverified] |
| Test consumables (food, oil, incense, IPA, detergent, spare thermocouples, thank-you gifts for panelists) | about $200-400 | [est.] |
| **8-week total** | **about $5,250-5,900; about $6,300-7,100 with 20 % contingency** | [calc] |
| After week 8, not included | Lab flare test; sound power ($1,500-4,000); safety-lab preliminary design review ($1,500-4,000); chamber performance test ($3,000-10,000) | K11 [recalled] |

The BOM's three stages total **$4,623** (required items), $405 more than its section-8 version ($4,218): the Delta blower is required, donor panels and potting silicone replace the hand-pleating materials, the ring is the 24-pixel one, and Rev B now carries its fan. Spec D3 4.4 and `docs/design_facts.json` now quote the same $4,623 (they quoted $4,218 until the audit of 23 November; section 6 item 1). Against the spec D1 budget (about $2,100-2,400) the BOM explains the difference: import duty, a full instrument and safety kit, two glass-sample lots, two Rev B sets with their fan route, and two cell types. Borrowing instruments from the makerspace or a lab is the biggest saving you control.

### 5.5 Top-10 risks

| # | Risk | Effect | Early test that retires it | When |
|---|---|---|---|---|
| 1 | **The air-wash short-circuits into the basket band**: 100 % in the final-geometry CFD at Low and Medium; D3's entry, 5 mm lower behind the cap skirt, was not modelled but lies between cases that failed (spec Issue 1) | The dome is flushed every 28 s instead of about once a second: the dome air mostly steam (dew point about 90 °C, qualitative), glass 103/118 °C, about two thirds of the steam condensing inside the lid, a wet pack, food that steams. The main V2 risk | T5 timed fog test on the PC dome: D3 as drawn, the hole ring open, then the section-10 basket and nozzle cap; the CFD fix study (lead 10.4, 10.5); the lead's ruling at GA | Weeks 3-4 |
| 2 | Medium louder than 45 dBA even at 3.6 L/s: the estimate is 44.9 dBA at 3.65 L/s with no margin and about ±4 dB; no prototype drive is as quiet as the production one | Misses the lead's target; a lower Medium leaves the exhaust at its 75 °C limit | T9 set-point step with the printed wheel (Nidec drive if needed); the fan OEM sample | Weeks 3-6 |
| 3 | No factory confirms Ø92 in Ø280 × 3.0 mm R 172 glass, or only a lower-rise stock form is offered | Ø300/Ø100 fallback or a new form (tooling, time); a rise under 66 mm costs food headroom about mm for mm | RFQ written answers; T17; T18 part B | Weeks 0-2; 4-7 |
| 4 | Mass over the limit: CAD v3 gives 1,097.6 g against 1,100 g, 2.4 g of margin; the 1.5-2 mm gaskets add 3-7 g; a glass 0.4 % heavy uses the rest. Lead 10.6 sets a 1,100 g target and a 1,120 g hard limit once the 10 in fin is extended, and the section-10 parts add mass of their own | A hard limit broken; all-silicone rim (1,053 g) or a mass-down | T18 part E on every glass sample; CAD V4 weigh-in | Weeks 4-8 |
| 5 | The flat cartridge's turns cost more than the handbook estimate (down-gap + U-turn 12.2 Pa, chimney turn 5.4 Pa hot at Medium, no CFD), or the glass media misses 65 % discharged, or no glass media sample arrives | Higher pressure and noise; a weaker claim | T2; T3 with the split taps; T6 | Week 2 |
| 6 | Normal gas cooking runs into the provisional fire thresholds (K11 and K03 quote 117-153 °C on a high flame) | Gas rating and fire logic; no gas cooking until the thresholds are set | T10 step 0 pre-survey; the A3 gas run with the log-only fire stop | Weeks 1-4 |
| 7 | With no check-skirt, fan-off steam and heat go up the fresh-air path to the deck and head; the cell passes 60 °C; the wetted pack does not recover | Safety; certification | T15 with the dummy cell; pack Δp after drying | Week 4 |
| 8 | The exhaust is drawn back into the fresh-air inlet (reviewed CFD: 90.6 %, first reported as 72.7 %; lead 10.3 targets 10 % or less) | A hotter, wetter dome; a hotter puck, hub and head, rising with every pass round the loop | T5 step 3; TC1 on every hot run; CFD-3 | Weeks 3-6 |
| 9 | Module and dome separate: the printed bayonet creeps when hot, or the hub slips on the glass below 3 N·m | Glass dropping over a hot pan: the worst failure in this product (K14) | T14-B: 200 N at 85 °C; unintended unlock; slip torque on glass | Week 3; week 7 on glass |
| 10 | Cartridge life under 25 cooks (the mass method gives 12-25 cooks; the spec 19-37), or grease pools in the down-gap | Cost per cook; reviews | T12 trend after 5-10 cooks, with the grease photos | Weeks 3-5 |

**Watch list** (managed, not in the top ten): a printed wheel failing at speed (guard box, proof spin) or the outrunner not fitting the production puck (taller cap); containment on real pans, with the 12.5 in cast ring the least proven seat (T4); the PC dome overheating if the short circuit is real (110 °C stop); no donor mini-pleat panel with the right pleats, or only charged media (route B); the potting silicone's cure chemistry and its 140 °C rating (data sheet); bypass in hand-built cartridges (leak check on every one); the 7530 running above its 70 °C rating (consumable); the bare 30Q plus protection-board route and its holder fit; the CAD release date and the GA rulings for the Rev B prints; holiday shipping and makerspace hours; building fire alarms; disclosure before the provisional is filed.

---

## 6. Issues found in the spec and its sister documents

Listed here, not fixed there. Where the lead decisions apply, this plan follows them. The D1-era issues that lead sections 8 and 9 or spec D3 closed are not repeated (Revision notes).

0. **Lead section 10 is ahead of the spec, the CAD and the BOM.** Section 10 (binding) supersedes sections 8 and 9 for the basket, cartridge, air-wash nozzle, puck, seat plane and mass limit, but spec D3, CAD v3, the BOM (RA-30, RB-12, RB-13, RB-21) and `docs/design_facts.json` still describe the section-9 design. This plan keeps the D3 sizes and marks every step that will change [§10]; its RFQs this week already ask for the section-10 cartridge and hold the basket RFQ. It needs a further revision when spec D4 and CAD V4 are released. Two section-10 points to settle then: the height ratio with every pan at about 133 mm (133 / 332 = 0.40, over lead 8.5's 0.38) and the BOM rows for the stepped basket and the wider cartridge.
1. **The prototype budget in spec 4.4 was out of date.** Spec D3 4.4 quoted $547 / $1,011 / $2,660 = $4,218 and said the Delta blower was not in it; `docs/design_facts.json` carried the same. `docs/BOM_and_cost.md`, the cost authority, gives $660 / $1,014 / $2,949 = $4,623 for the D3 lists. This plan uses the BOM. [Fixed in the spec and in `design_facts.json` by the consistency audit of 23 November.]
2. **The PC dome and the short circuit (safety).** [Spec 4.4 now carries the 180 °C first run and the 110 °C stop, audit of 23 November.] Spec 4.4 gave only the older-geometry CFD for the PC dome: a hottest point of about 85-93 °C. The final-geometry CFD with the short circuit gives glass at 103 °C mean and 118 °C maximum inside, 115 °C outside, at Medium on a 230 °C pan. If that is what happens, a PC dome can pass the 110 °C stop. This plan starts every PC dome on a 180 °C pan with thermocouples near the hub and at mid-radius (section 1).
3. **Fuse rating.** Spec 4.4 (from K08 §8.7) said a 4 A fuse; lead 9.5, the BOM (RA-18) and electronics A7 use 5 A. The 7530 near full speed draws up to about 3.4 A. This plan uses 5 A. [Spec 4.4 now says 5 A, audit of 23 November.]
4. **Setting Medium from the 7530.** Spec 9.4 takes the first Medium value from A5 with the 7530. The 7530 is a forward-curved blower, louder than the target wheel, and cannot hold 4.0 L/s hot, so its reading is an upper bound. The hobby ESC on the printed wheel whines too (P01, K04; electronics Issue 23). Only the printed wheel on a quiet drive, or the fan OEM's sample, can settle the 45 dBA set-point (T9).
5. **The Rev B outrunner.** The 2212-class 920 KV set (P01, BOM RB-20) is larger than the production motor; whether it fits the production-height puck is unchecked (3.3 step 2). It has no tach in the firmware profile, so a jammed wheel is not detected. The in-head board (RB-04) must drive 12 V for either Rev B fan (electronics Issue 24).
6. **E2 cannot be verified on any prototype fan.** The 7530 on a 12 V boost draws far more than the design fan, and the hobby outrunner's efficiency is unknown, so "≥ 8 cooks" can only be checked with the production-type fan. T11 measures the electronics' losses and P_fan at each duty instead.
7. **Lead 9.2's "about 4 mm" slot exit.** The cap cone drawn by the lead ends 3.7 mm below the glass at r 74 (spec Issue 7). The prototypes build 3.7 mm. If the lead chooses 4.0 mm (cone end at z −17.8), reprint the caps and slot-roof rings.
8. **The prototype domes do not match the glass.** The clamp stack and the tapered slot (6.5 → 6.1 → 3.7 mm, its roof the glass underside from the nut lip at r 65.7 to the exit at r 74) are drawn for 3.0 mm glass sloping 15.5° at the hole on R 172. The basting cover (about 5 in deep, P04) and the PC dome (12013-CL, height not published, P04) differ in thickness and slope. This plan adds mule-only spacer and slot-roof rings. Air-wash and thermal results on these domes are indicative only (K10 §E4).
9. **A rise of 62-68 mm against 30 mm of headroom.** Lead 8.2 accepts a stock form with a 62-68 mm rise "if 8.1 still holds". The rim hangs from the glass edge, so a lower rise lifts the pan seats about mm for mm, and the 10 in seat has no headroom margin (30.0 mm). Below about 66 mm the rim must be made taller to hold 30 mm. T18 part B checks each sample.
10. **The mass margin and glass tolerance.** With 2.4 g of margin [CAD v3], a glass sample only about 0.4 % heavier than nominal uses it all. The RFQ should ask each factory for its mass tolerance at 3.0 mm.
11. **F1's PM1 ≥ 55 % cannot be verified with the specified sensors.** PMS5003 and SPS30 do not detect below about 0.3 µm, and their PM1 output is inferred (K03, K10). It needs an optical counter with real sub-micron channels, or a lab.
12. **F2's ethanol option cannot verify R8.** Ethanol is weakly adsorbed on activated carbon, so it cannot show the 45 % R8 requires for a well-adsorbed probe such as toluene. Toluene needs a fume hood and a PID: a lab test.
13. **F3 cites a "K03 bacon + steak protocol" that does not exist.** K03 has none; K09 §22 only lists loads. This plan defines a bacon protocol (T12).
14. **The fragmentation count for 3.0 mm glass is not specified** (spec 7.1, G1). K11 test 16 uses ≥ 40 for 4 mm glass, and K10's auditor recalls a lower EN 12150-1 count for 3 mm. The RFQ asks each factory to state its standard.
15. **A1's "every element within ±25 % of 6.1"** compares against hot values; the cold per-element values exist only in the sizing script. This plan prints them in T3 (computed with the D3 script; no project file changed).
16. **Cartridge life arithmetic** (spec 5.2). K06's 15-30 g/m² on the 0.099 m² pack is 1.5-3.0 g, which at about 120 mg per typical cook is 12-25 cooks. The spec quotes 19-37 by area-scaling K06's cook counts. R9's 25 cooks sits at the top of the mass-method range. T12 measures it.
17. **S4's glass thermal shock and G1's ΔT disagree.** S4 shocks the glass "from 180 °C into a cold rinse", which is about ΔT 160-165 K with tap water. G1 and the RFQ ask the factory for ΔT ≥ 180 K. T17 treats S4 as a proof test; the factory's 180 K claim needs its own data.
18. **Lead 8.1's 38 mm at r 100** (spec Issue 8). On R 172 glass the glass top at r 100 is 40.2 mm above the 10 in plane but the underside only 36.5 mm. The lead should say which surface is meant, since food meets the underside. T18 records it.
19. **The proportion rule on the larger pans** (spec Issue 9). The lid stands 133-134 mm above the 11-12.5 in pan rims (0.40 of the diameter). T18 records both.
20. **S2 asks for the outflow through the fresh-air inlet** but gives no method. T15 uses video, thermocouples and, if available, the anemometer.
21. **The recirculation figure in the spec.** Spec D3 (R30, Issue 2, 9.1) and `docs/design_facts.json` quoted 72.7 % of the exhaust drawn back in and 41 °C make-up air, and a 96 °C dome dew point. The reviewed CFD (`analysis/cfd/final/final_results.md`, 23 November) and lead 10.1 correct these to 90.6 %, 35.6 °C and about 90 °C (qualitative). This plan uses the corrected values. [Both now carry them, audit of 23 November.]
22. **Sister documents.** `docs/materials_cleaning_assembly.md` was revised for spec D3 (flat disc, Ø148 basket) and now carries a section-10 notice, the section-10 cartridge sizes in its RFQ and the basket RFQ held, like section 0 here (audit of 23 November); its glass RFQ in 4.5 should still be merged with 3.5 here. The stale STL files `cart_botcap.stl` and `check_skirt.stl` sit next to the D3 parts in `cad/out_v3/stl/`. The firmware log has no fan-power, dome-pressure or head-air columns that tests A1 and E2 use (this plan logs them on the rig logger).

---

## Review notes (independent review, 23 November 2026)

What the review of the section-8 version changed in this plan, and why. Kept as a record. Where lead section 9 or spec D3 has since changed a point, the note in brackets says so; the Revision notes below give the D3 changes.

1. **Lead §8 geometry applied throughout (major).** The first version followed spec D1 and ignored lead §8, which is binding. Changed: cartridge build, basket, mule and PC-dome slot-roof rings (R 172 glass), glass RFQ (R 172, rise about 66 mm, stock 62-68 mm forms accepted; rim seats for 10-12.5 in; trim-band option), T17 template and checks, pans (10, 11, 12, 12.5 in), head and neck sizes, filter-OEM RFQ size. [The radial pack, its strip-and-comb recipe and the Ø145 basket were replaced by the flat mini-pleat disc and the Ø148 basket, lead 9.2.]
2. **Food headroom (lead §8.1) was contradicted.** The old text lowered the tray below the pan rim. Replaced by a headroom check on every build, a T17 measurement and a GB criterion. [Now test T18 with go/no-go gauges. The printed-cap headroom loss of the radial version is gone: the flat cartridge keeps the tray at z −36.]
3. **Basket/cartridge interference.** With 0.76 mm sheet and 0.25 mm-wire mesh, the printed bottom cap of the radial pack could not pass through the mesh sleeve. [Obsolete: the flat cartridge has no bottom cap. The Ø148 prototype basket keeps the production inside diameter, 3.2 F.]
4. **Pressure, noise and runtime estimates re-run for the lead §8.3 cartridge.** [Replaced by the spec D3 figures: 81 / 101 / 113 / 189 Pa hot, 42.2 / 44.9 / 46.1 / 52.2 dBA, 9.7 cooks at 3.65 L/s.]
5. **Flat-sheet leak check could not detect a leak.** Moved the check to the 5 mm nozzle (0.2 Pa is about 3 %).
6. **Hole-saw set-up.** The dome now goes crown-up over a buck that supports the crown from inside.
7. **Safety additions.** Firmware test hooks may never disable the fire trip, cell stop or low-voltage cut-off; every reset starts safe; the fire latch survives a reset; button debounce; reset-state check of the boost enable line; USB inhibit; level-trip heating rate; bench supply near the hot-air gun; pack cut-off bench-tested off the cell; PC dome thermocouple and 110 °C stop; 70 °C limit at the bench blower inlet; T15 on gas with the dummy cell; handling of hot glass in T17; padded bayonet load test. [Thresholds now 150 °C and 5 K/s armed above 120 °C (lead 9.4), with the log-only exception for the gas-stove test.]
8. **Budget corrected to the BOM.** [BOM totals now $4,623 for the D3 lists.]
9. **Smaller fixes.** BOM cross-references, Walfos rim range, flow pan size, cure times, plain labels (lead §8.7), outlet-to-inlet recirculation check in T5, the Medium set-point taken to the lead. [Lead 9.3 has since made Medium a firmware set-point from 3.6 to 4.0 L/s; T9 sets it.]
10. **Section 6 items added** at the time: D1 geometry superseded, pressure thresholds for the §8.3 cartridge, gasket angles for R 172, life arithmetic, thermal-shock ΔT, the 38 mm surface. [Rewritten for D3 in section 6.]

---

## Revision notes

**23 November 2026, revision for spec D3 (lead decision sections 8 and 9), with lead section 10 flagged.** What changed:
- **Basis.** Now spec D3, the BOM revised for D3, firmware 0.3, electronics.md, CAD v3 and the final-geometry CFD. Spec references now mean D3. A summary of what D3 changes for the founder and the short-circuit finding added to the front.
- **Cartridge (lead 9.2).** 3.1 F rewritten for the flat mini-pleat disc: geometry; route A (cut a Ø132 field from a donor mini-pleat panel) and route B (pleat a 140 mm × 1.15 m strip on a simple printed comb); printed PPS-CF ring with comb bars and cap with chimney; neutral-cure silicone rated 140 °C or more (not RTV108, not polyurethane), potted in two lifts; ring-to-cap joint; honeycomb plug on a ledge at z −15.5; magnet, G4 and G5; two-part leak check (masked frame and cap, then a smoke scan of the potting line). The radial strip, comb and end-cap steps removed.
- **Basket.** Ø148 with a flat tray and 2 mm lip, plain 3 mm top band, 11.5 mm perforated band, the down-gap round the frame; prototype keeps the production inside diameter; build check of 20.5 mm from the cap top at r 58 to the tray underside. Standoff dimples and the lowered prototype tray removed.
- **Check-skirt** removed from every build step, test and gate (lead 9.2); optional experiment only in T15. The "Skirt" gate and risk deleted.
- **Rev B fan (lead 9.7).** The stretch section replaced by 3.3: printed 7-blade wheel on the 2212-class outrunner with a sensorless ESC, with fit check, static and dynamic balancing, ESC set-up, proof spin and throttle cap, and safety rules for a spinning printed wheel; the 7530 under the taller cap as the fallback.
- **Rev B.** CAD v3 file map; GA choices; tethered electronics from the Rev A box until the in-head board (3.4 J); the 12.5 in cast rim ring (3.4 I); gaskets 1.5-2 mm (lead 9.8); temperatures from spec 6.3.
- **Bench blower.** The Delta is required (lead 9.7), speed by supply voltage; the anemometer optional, the bag-in-box method now the primary calibration.
- **Tests.** 4.0 logging and hooks follow firmware 0.3, with the gas-stove log-only exception; trips 150 °C and 5 K/s armed above 120 °C; thermocouple map extended (TC10, TC11). T3 has split taps, the cold per-element D3 table, the F1 pack and path limits and the p_dome flow meter for hot duties. T4 covers four pan sizes. T5 is now the timed dome-sweep fog test (see the section-10 bullet below). T9 has an explicit Medium set-point step for 45 dBA. T10 has the gas-stove test under lead 9.4 and a soak with the run-on. T11 has the D3 E1 checks. T12 checks the up-flow grease path. T14 adds hub slip torque on glass. T15 runs without the skirt and re-measures the dried pack. T16 uses the lead 9.4 thresholds and the sensor fault. **New T18**: food headroom with go/no-go gauge blocks, height and mass. The map and lab sections renumbered 4.19 and 4.20.
- **Safety.** Cell rules of lead 9.5 (charging 5-43 °C, 55 °C abort, 65 °C stop, flat-top 30Q with a protection board of 5 A or more, 5 A fuse, at least 1 mm to any board); the gas rule of lead 9.4; PC dome start at 180 °C because of the short-circuit CFD; rotating-wheel rules.
- **Schedule, budget, risks.** Calendar with T5 first in week 3, the Rev B fan track in weeks 0-3, the A3 gas run in week 4 and T18 on glass; gates updated; budget from the BOM's D3 totals ($660 / $1,014 / $2,949, $4,623 required; about $5,250-5,900 for the 8 weeks, $6,300-7,100 with contingency); risk register rewritten (short circuit first, then Medium noise, glass, mass, cartridge losses, gas, fan-off steam, recirculation, bayonet and slip, life).
- **Lead section 10** (added to the decision record during this revision, binding): summarised at the front; every step it will change marked [§10]; the RFQs of section 0 ask for the section-10 cartridge (frame Ø146, field Ø138, nozzle lip) and hold the basket RFQ for CAD V4; T5 rewritten as the timed dome-sweep fog test of lead 10.7, with a pass derived from lead 10.5 (90 % clear within 1.15 s per litre of air under the lid), configurations D3 as drawn, the hole ring open, and the section-10 parts; the fallback ring of 12-16 holes drilled in the PC dome and taped shut (3.4 D); the 1,120 g hard limit of lead 10.6 added to T18, GB and the mass risk; GA and GB tied to the section-10 success criteria. The test shroud of the first draft of this revision was dropped in favour of the section-10 fix. The CFD figures follow the reviewed final-geometry results and lead 10.1: about 91 % of the exhaust drawn back in (first 73 %), fresh air 35.6 °C, dome dew point about 90 °C. Sizes and numbers stay at spec D3 until spec D4 and CAD V4 are released (section 6 item 0).
- **Section 6** rewritten for D3: D1-era issues closed by lead section 9 removed (controls, hot-side rating, cell limits, Rev B fan, printed-cap headroom, cell and holder, styling, halo ring, D1 geometry, gasket angles, pressure thresholds); new items on the out-of-date prototype budget in spec 4.4, the PC dome under the short circuit, the fuse, setting Medium from the 7530, the outrunner, glass rise and mass tolerance, and sister documents.

**23 November 2026, cross-document consistency and safety audit.** No test, limit or step changed. Section 6 items 1, 2, 3, 21 and 22 are marked as fixed in the sister documents: spec D3 and `docs/design_facts.json` now carry the BOM's prototype budget ($4,623), the 5 A fuse, the PC-dome 180 °C start and 110 °C stop, and the reviewed CFD figures (90.6 %, 35.6 °C, about 90 °C); `docs/materials_cleaning_assembly.md` now follows section 0's section-10 RFQs. Spec 9.3 S3, `docs/BOM_and_cost.md` 3.3 and `docs/electronics.md` A11 now agree with 4.20 here: the flare test is lab-only. The [CFD] tag now states the model's limits (steady, axisymmetric, still air, older radial cartridge in the basket); 5.4 now says the spec and `docs/design_facts.json` carry the BOM's $4,623.
