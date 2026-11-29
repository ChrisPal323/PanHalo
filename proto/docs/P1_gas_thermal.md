# P1 on a gas hob: what the heat does to every part, and how the battery survives it

Gas study, part temperatures and battery. 28 November 2026. **Nothing here has been built, heated or measured: every number is an estimate from models and simulations.** The real check is the Rev A gas test.

- Calculation: `proto/docs/P1_gas_thermal.py` (run it with `python3`; it prints every table, writes `P1_gas_thermal.json` and fills the tables of this report between their marked comments). It reuses `P1_r2_checks.py` (power tree, hat node, head floor), `e1_rev3_calcs.py` (through it), the exterior gas study and the induction coupled runs.
- New simulations for this report: `analysis/cfd/gas/gas_head_ht.py`, cases `analysis/cfd/gas/cases/gas_hd_*` (the reviewed exterior set-up of `gas_ext.py`, unchanged, with the P1 r2 head held at two temperatures to measure how strongly the air round it heats it). Results: `analysis/cfd/gas/gas_head_ht.json`.
- Inputs: `analysis/cfd/gas/gas_exterior.md` and `gas_exterior_cases.json` (the air the lid breathes on gas), `analysis/cfd/fix/fix_final.json` (induction interior), `proto/PROTO_BRIEF.md` section 10, `proto/docs/P1_r2_lid_group.md`, `proto/docs/P1_r2_checks.py`, `docs/electronics.md` B6 and B7, research R1, R2, R4, R5, R6, R7 and R8.
- Tags: **(est.)** an estimate made here; **UNCONFIRMED** a fact nobody has checked; [R1] ... [R8] the research reports; [LG] the lower-lid definition `P1_r2_lid_group.md`.
- Frame as everywhere: r, z in mm, z = 0 at the dome's top at the hole edge. Pans in inches.
- "Medium flame" is the exterior study's 1.8 kW burner, "high flame" its 3.5 kW burner. Both are the model's worst case: still air, the flue gas rising as a closed ring round the pan and wrapping the lid. A real kitchen is probably milder, by an amount only a test can say.

---

## The answer in plain words

**1. On a gas flame the heat comes from outside, and the lid sits in it.** In the model the lid breathes air at 131 C on a medium flame and 218 C on a high flame (37 C on induction), and the air round the grip head is 130 C and 218 C. The gas passing the filter and the fan is hotter still: about 150 to 166 C and 219 to 253 C (the gas interior study's value and the lead's basis used for the part table). Every temperature limit of P1 was set for induction, where the hottest gas inside the lid is about 70 to 80 C. The lid cannot remove the flame's heat (1 to 2 kW rise round the pan; the lid moves 4 L/s); its job on gas is to survive it.

**2. What survives a medium flame as designed** (the r2 parts): the tempered glass dome (154 C against about 250 C), the machined aluminium rim, hub, nut, cartridge cap, frame and basket, the PEEK nozzle ring, the silicone gaskets, the glass-fibre filter media of R5 and the temperature probes. The pan silicone is exactly at its 230 C rating where it touches the pan.

**3. What fails on a medium flame, in the order it goes:**
- **The fan's electronics on the motor's hat** settle at about 180 to 186 C (connectors rated 105 C, chips 125 C). The firmware's hat rule therefore stops the fan about 3 to 5.5 minutes after the flame is lit.
- **The cell** in the head as designed: 55 C after about 7 minutes, 60 C after about 8.
- **The motor's magnets** (rated 150 C) would settle at about 171 to 177 C; **the printed nylon drum, drum top, neck and fan wheel** at 150 to 166 C (nylon is good for about 110 C long-term, 150 C for minutes).
- **The charged filter media** (the Amazon route) loses its charge and melts; **the DOWSIL 748 edge sealant** passes its safe rating; **the chimney's N42SH magnets** lose field; **the Hall board's connector and the ready-made sensor cables** pass their 80 to 85 C ratings; **an acetal nozzle ring** creeps.
- **A polycarbonate dome cannot be used on gas at all**, not even on a medium flame with the fan running: its flange would sit on an aluminium rim ring at 159 to 185 C (polycarbonate is rated 115 to 125 C and sags from about 137 C), and its outside meets 145 to 190 C gas. Glass is the only dome for gas, as the brief already decided.

**4. On a high flame almost everything that is not glass, aluminium or steel is past its rating within minutes**, including the pan silicone (250 C at the contact), the nylon drum and wheel (245 to 253 C; nylon melts at 187 C) and the cell (60 C in about 5 minutes). P1 must not be used on a high flame; the guide already says so.

**5. Running the fan faster does not get P1 out of it.** Hot gas is thin and needs more power: with the battery held at 2.0 A, "High" delivers about 4.4 L/s instead of 6 on a medium flame, and the air the lid breathes falls only from 131 to 127 C. The one change found that cools the inside is the visor intake of the exterior study (air in about 81 C at High), and even then the fan board on the hat settles near 131 C.

**6. The battery is kept safe by insulation, stored heat, stopping and warning; nothing can cool it.** No air cooler than the cell's limit reaches the head on gas: the lid's own intake is as hot as the air round the head or hotter, and room air at 25 C lies only beyond the exhaust ring, 50 to 70 mm outside the drum. New simulations of the head (section 3.1) show the air round it heats it **about four times more strongly than the earlier head model assumed** while the fan runs (the exhaust ring scrubs it with 0.5 to 1 m/s of hot gas), and about 1.7 times with the fan off. So inside the 17.6 mm head, insulation and stored heat buy minutes:
- head as designed: 60 C about **8 minutes** after a medium flame is lit (the fan stopped by the hat rule at 4 minutes);
- **recommended head** (foil shields, an aerogel pocket, paraffin sachets in the D-spaces, the 60 C Jauch pack in an aluminium tray with paraffin round it; about $45, no extra height, about 7 g more): **60 C after about 13 minutes, 70 C after about 26**;
- with the visor intake as well: 60 C after about 23 minutes;
- on a high flame: about 5 minutes (as designed) and 7 minutes (recommended).
These are the model's worst case. If the founder's thermometer test (brief 10.5 item 11) reads 70 to 80 C above the knob of a plain lid instead of the model's 129 C, the recommended head lasts about 30 to 40 minutes with the fan running at High (section 3.7). Brief 10.8 keeps the paraffin and the tray out of the first build until the gas measurement; that build's head (as designed plus foil) reaches 60 C about 8 minutes after a medium flame is lit, so its first gas tests run with a dummy cell.

**7. After the fan stops the cell keeps warming,** because a lid with its fan off still sits in the flame's plume; it warms more slowly than with the fan running, because the exhaust ring no longer blows hot gas across the head. **The firmware cannot save the cell on gas; only lifting the lid off the flame can.** The ring warns early (amber flashing at 45 C, red flashing at 50 C, fan off at 58 C) and a small buzzer is recommended (issue for the lead).

**8. What the firmware does on gas** (section 4): it recognises gas from the intake probe (55 C or more), goes to High and shows amber; it stops the fan and shows red on the hat (105 C), the exhaust (110 C for a minute, 125 C at once), the head board (85 C) or the cell (58 C with the 60 C pack), whichever comes first; it never restarts by itself and never charges while the lid is hot.

**9. Steam on gas.** The air the lid breathes on gas is dry (dew point 27 to 32 C), so while the fan runs it does not steam the meat (the gas interior study: dome dew point about 60 C, relative humidity over the food about 4 %, glass clear). Once P1 has protected itself by stopping, it is a plain lid on the pan and traps steam like one. So "not steaming the meat on gas" needs the fan to keep running, which needs the changes of item 10.

**10. The decision for the lead.** In the model's worst case P1 can survive a medium gas flame, protect itself within minutes and measure what happens; it cannot work as a fume lid there for a whole cook. Making it work needs, together: the visor intake (or another intake that breathes cooler air), the fan electronics off the hat, metal or high-temperature parts in the drum and wheel, and a battery that is not in the hot head (or a much taller head). First gas tests run in bench mode (no lithium cell in the head), as the brief rules, and the founder's thermometer test says how much of this the real stove needs.

---

## 1. Every part against its rating

How the temperatures were found (details in section 6):
- glass, rim and the air the lid breathes: the exterior gas study (still air, 25 C room);
- parts in the air path: the air the lid breathes plus the inside heat pick-up of the lead's basis (about 35 K at Medium, 24 K at High, 45 K at Low), each part keeping the offset it had from that air in the induction coupled runs. The interior part of the gas study refines these: it finished while this report was being written and puts them about 16 K (medium flame) and 34 K (high flame) lower (section 1.1). The exterior study's own estimate of the exhaust is 6 to 11 K higher than the lead's basis;
- the rim ring: a heat balance of the aluminium ring (section 1.2);
- motor and fan board: the r2 power tree and hat node with the duty on hot gas (section 1.3);
- head shell, head board and cell: the head model of section 3, as designed, settled with the fan running (the steady value; the cell reaches it only if nothing stops the fan).

"Gas medium" and "gas high" are at Medium fan, as in the exterior study; the last temperature column is the medium flame with the fan at High held at 2.0 A, which is what the gas rule asks for. Margins are against the continuous rating.

<!-- T:parts -->
*G4. Every part of P1 against its rating (fan at Medium unless stated; still air; est.)*

| Part | Induction (C) | Gas medium (C) | Gas high (C) | Gas medium, fan at High (C) | Rating | Margin, medium (K) | Margin, high (K) | Verdict | What goes first, and how |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M-D01 dome, tempered soda-lime glass 3.0-4.2 mm | 87 | 154 | 215 | 144 | tempered glass about 250 C continuous; thermal shock 180-200 K [R4] | +96 | +35 | survives both flames | nothing at these temperatures; cold water on the hot dome is the risk (shock) |
| M-D01 alternative: machined polycarbonate dome (first architecture; withdrawn by brief 10.5) | 108 | 168 | 215 | 161 | PC 115-125 C continuous dry, heat deflection 137-142 C [R1/K09] | -48 | -95 | medium: FAILS; high: FAILS | softens and sags at the flange on the hot rim ring and in the hot layer on its outside; crazes with oil |
| M-D02 seat ring + M-D05 top ring, 6061-T6 clear anodised | 111 | 171 | 214 | 164 | 6061-T6: over-ages slowly above about 175 C; after 100 h at 205 C its yield is still over twice the 57 MPa lift stress (rec.) | +34 | -9 | medium: OK; high: over its continuous rating (minutes only) | nothing structural in prototype hours; anodising crazes (cosmetic) |
| S1 pan silicone, 2 mm sheet (RS PRO class), at the pan contact | 154 | 230 | 250 | 230 | silicone sheet 230 C maximum [R2]; 250 C intermittent (one maker) | +0 | -20 | medium: OK; high: over its continuous rating (minutes only) | hardens, darkens and cracks along the pan contact line; smells |
| RTV108 bond of S1 to the ring | 111 | 171 | 214 | 164 | 204 C continuous, 260 C short [R2] | +33 | -10 | medium: OK; high: over its continuous rating (minutes only) | bond weakens; S1 lifts at the outer edge |
| S2 seat gasket and S3 edge tube (silicone) | 111 | 171 | 214 | 164 | tube rated 200 C or more (UNCONFIRMED listing) [LG] | +29 | -14 | medium: OK; high: over its continuous rating (minutes only) | takes a compression set: the glass loses its hold-down |
| M-H01 hub, M-H02 nut, 6061 black anodised (fresh-air side) | 36 | 138 | 223 | 145 | aluminium (structure no limit here); black dye fades above about 200 C (rec.) | +112 | +27 | survives both flames | colour only (cosmetic) |
| G1, G2, G6 silicone gaskets and band at the hole | 36 | 138 | 223 | 145 | silicone sheet 230 C (BP-08), 0.8 mm sheet rating UNCONFIRMED | +62 | -23 | medium: OK; high: over its continuous rating (minutes only) | compression set |
| M-C02 nozzle ring: PEEK (r2 first choice; JLCCNC offers no PEEK, brief 10.8) | 61 | 160 | 247 | 162 | PEEK 250 C continuous, glass transition 143 C [LG] (rec.) | +90 | +3 | survives both flames | nothing; but it cannot be ordered at JLCCNC |
| M-C02 nozzle ring: machined brass (proposed for gas; JLCCNC brass UNCONFIRMED) | 61 | 160 | 247 | 162 | brass: no limit here; softer than glass, so its ribs cannot scratch it (rec.) | +140 | +53 | survives both flames | nothing |
| M-C02 nozzle ring: acetal POM-C (second choice) | 61 | 160 | 247 | 162 | POM 100-110 C continuous, 140 C for minutes, melts about 165 C [LG] (rec.) | -55 | -142 | medium: FAILS; high: FAILS | ribs creep, the 2.0 mm nozzle closes; melts on a high flame |
| M-C01 cap with chimney, 6061 black anodised | 86 | 183 | 271 | 178 | aluminium (structure no limit here); black dye fades above about 200 C | +67 | -21 | medium: OK; high: FAILS | colour only (cosmetic) |
| M-C04 filter frame, 6061 | 77 | 174 | 262 | 167 | aluminium | +76 | -12 | medium: OK; high: FAILS | nothing |
| BP-05 pleat media, charged polypropylene (Amazon route) | 77 | 174 | 262 | 167 | charge stable under 70 C, drains 90-110 C; PP melts 160-165 C [R5] | -104 | -192 | medium: FAILS; high: FAILS; over its rating on induction too | loses its charge (filtering falls to about half) from 90 C; melts and shrinks out of the frame near 160 C |
| BP-05 pleat media, glass-fibre F7-F8, 300 C grade (RT-HGF07/08 class) | 77 | 174 | 262 | 167 | 300 C continuous, 350 C peak (maker listing) [R5] | +126 | +38 | survives both flames | nothing; its binder is the limit |
| BP-20 pack edge sealant DOWSIL 748 | 77 | 174 | 262 | 167 | 149 C (one distributor; R5 safe figure) / 177 C (Dow); 204 C short [R5] | -25 | -113 | medium: over its continuous rating (minutes only); high: FAILS | hardens and lets go of the pleat ends: air bypasses the pack |
| BP-06 carbon honeycomb 20 mm | 68 | 166 | 253 | 160 | mineral-bonded: 300-400 C (binder UNCONFIRMED) [R5]; keep a greasy bed under 120 C (K06, low confidence) | -46 | -133 | medium: over its continuous rating (minutes only); high: over its continuous rating (minutes only) | holds no smell above about 125 C and gives back what it held; grease-loaded carbon can smoulder at 200-300 C |
| BP-11 magnets N42SH in the chimney rim | 68 | 166 | 253 | 160 | 150 C [R2] | -16 | -103 | medium: FAILS; high: FAILS | lose field for good (a few % per excursion); the Hall switch then reads "no cartridge" and holds the fan off |
| BP-49 retaining compound (Loctite 648 class) on pins and magnets | 68 | 166 | 253 | 160 | 180 C [LG] | +14 | -73 | medium: OK; high: FAILS | lets go (the pins are trapped anyway) |
| M-K01 basket dish (6061) and the oil in it | 100 | 197 | 250 | 186 | aluminium; cooking oils smoke at 190-230 C, flash at about 300 C (rec.) | -7 | -60 | medium: over its continuous rating (minutes only); high: over its continuous rating (minutes only) | oil in the dish smokes at the high flame (the 40-mesh sleeve is the flame trap) |
| S4 pads, S5 cord, G7 band, G8 carbon wrap (silicone) | 68 | 166 | 253 | 160 | silicone 200 C or more [LG] | +34 | -53 | medium: OK; high: FAILS | compression set |
| M-F01 lower drum and collector, MJF PA12 | 68 | 166 | 253 | 160 | PA12: about 100-110 C long-term, 150 C for minutes, melts 187 C [R1] | -56 | -143 | medium: FAILS; high: FAILS | creeps and softens (seam lip, hooks and screw bosses under load); melts above 187 C |
| M-T01 drum top and neck, MJF PA12 (one part) | 63 | 157 | 245 | 150 | as PA12 above [R1] | -47 | -135 | medium: FAILS; high: FAILS | creeps where the whole lower lid hangs from it |
| M-FW02 printed fan wheel, MJF PA12, 5,000-7,000 rpm | 68 | 166 | 253 | 160 | as PA12 above [R1] | -56 | -143 | medium: FAILS; high: FAILS | creeps under spin load: the wheel goes out of balance and the blades open; melts above 187 C |
| BP-01 bought blower CBM-7530BF (Module B; withdrawn by brief 10.2, for comparison) | 68 | 166 | 253 | 160 | -10 to +70 C (all blowers found, R2, R5) | -96 | -183 | medium: FAILS; high: FAILS | bearing grease life halves every 10-15 K (R5: 200-1,400 h at 125 C); its hub electronics are not rated there at all |
| Motor FlyFishRC Flash 2004 (magnets N52SH) | 75 | 177 | 267 | 171 | magnets 150 C [R6]; bearing grease and winding grade UNCONFIRMED | -27 | -117 | medium: FAILS; high: FAILS | magnets lose strength for good (the fan gets weaker); bearing grease bleeds and dries |
| M-E02 fan board on the hat: WAGO 2060 and PicoBlade 105 C, ICs 125 C ambient [R8, brief 10.7] | 80 | 186 | 276 | 180 | connectors 105 C; ICs 125 C ambient, 150 C junction | -81 | -171 | medium: FAILS; high: FAILS | connector housings soften first; then the ICs go out of their rating (shutdown, drift) |
| Fire thermostat on the hat, 130 C normally closed (KSD9700 class, plastic body) | 80 | 186 | 276 | 180 | opens at 130 C by design; plastic body rating UNCONFIRMED | -56 | -146 | medium: FAILS; high: FAILS | it opens and stops the fan (that is its job); a plastic body near 200 C deforms |
| M-E03 Hall board on the deck (TMAG5231 125 C, JST connector 85 C) [hall DESIGN] | 68 | 166 | 253 | 160 | connector 85 C; switch 125 C | -81 | -168 | medium: FAILS; high: FAILS | the connector housing first, then the Hall switch out of its rating |
| Exhaust and intake probes, 100 k glass bead, PTFE leads | 68 | 166 | 253 | 160 | -40 to +200 C (listing) [R2] | +34 | -53 | medium: OK; high: over its continuous rating (minutes only) | nothing on a medium flame |
| Ready-made JST SH (Qwiic) cables in the drum and neck | 68 | 166 | 253 | 160 | PVC insulation, about 80 C (rec., UNCONFIRMED) | -86 | -173 | medium: FAILS; high: FAILS | insulation softens and can short |
| M-G01 head shell, top ring, button cap, MJF PA12 | 52 | 124 | 204 | 118 | as PA12 above [R1] | -14 | -94 | medium: over its continuous rating (minutes only); high: FAILS | creeps at the screw bosses; softens on a high flame |
| Light ring, frosted polycarbonate arcs | 48 | 116 | 195 | 109 | PC 115-125 C continuous [R1, R8] | +4 | -75 | medium: OK; high: FAILS | softens and yellows |
| M-E01 head board (charger, LED driver, accelerometer, JST, USB-C 85 C; ESP32-C3 105 C) [R8] | 53 | 127 | 207 | 121 | 85 C parts; ESP32-C3 105 C | -42 | -122 | medium: FAILS; high: FAILS | the 85 C parts go out of their rating (they survive storage to about 125-150 C, rec.) |
| Battery pack USE-104060 (55 C) or Jauch LP103450 (60 C) [R7] | 53 | 127 | 207 | 121 | discharge to 55 / 60 C; charge 0-45 C (firmware 5-43 C) | -67 | -147 | medium: FAILS; high: FAILS | ages fast over 60 C; a charged pouch cell can start to heat itself at about 80-120 C (rec.): the real danger |
| BP-31 aluminium foil tape under the head and in the neck | 52 | 124 | 204 | 118 | acrylic adhesive about 120 C (rec.); silicone-adhesive tape 260 C | -4 | -84 | medium: over its continuous rating (minutes only); high: FAILS | adhesive lets go; the bright face no longer shields |
<!-- /T:parts -->

**What fails first, in order, on a medium flame (fan at High as the gas rule asks):**
1. The fan board on the hat: its connectors (105 C) about 2.5 to 5 minutes after the flame is lit; the firmware's hat rule stops the fan there (section 4).
2. The cell: 55 C at about 7 minutes in the head as designed, even after the fan has stopped (section 3).
3. The motor's magnets and the nylon drum and wheel: they would pass 150 C within about 5 to 10 minutes if the fan were kept running, and they soak at about that temperature while the lid stays on the flame with its fan off.
4. Charged filter media, edge sealant, chimney magnets, the drum's 85 C connector and cables: within the same minutes.
On a high flame the same order, about twice as fast.

### 1.1 The thermal environments

<!-- T:env -->
*G1. Thermal environments (exterior study, still air, 25 C room; estimates)*

| Code | Hob | Fan | Air into the lid (C) | Pick-up inside (K) | Exhaust, lead basis (C) | Exhaust, exterior estimate (C) | Air round the head (C) | Outer glass max (C) | Silicone brim max (C) | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IND-L | induction | Low | 41.0 | 36 | 76.5 | 76.5 | 54.6 | 89 | - | fix_cpl_Q3 |
| IND-M | induction | Medium | 36.8 | 32 | 68.3 | 70.6 | 47.0 | 87 | 169 | gas_ind_Q4 |
| IND-H | induction | High | 32.5 | 27 | 59.9 | 59.9 | 39.0 | 77 | - | fix_cpl_Q6 |
| GM-L | medium flame 1.8 kW | Low | 138.4 | 45 | 183.4 | 190.2 | 160.6 | 159 | 244 | gas_M_Q3 |
| GM-M | medium flame 1.8 kW | Medium | 130.5 | 35 | 165.5 | 171.9 | 130.3 | 154 | 244 | gas_M_Q4 |
| GM-H | medium flame 1.8 kW | High | 113.9 | 24 | 137.9 | 145.3 | 84.2 | 144 | 244 | gas_M_Q6 |
| GH-M | high flame 3.5 kW | Medium | 218.3 | 35 | 253.3 | 262.6 | 218.2 | 215 | 352 | gas_H_Q4 |
| GMV-M | medium flame 1.8 kW, visor intake (d2b) | Medium | 90.0 | 35 | 125.0 | 132.2 | 127.8 | 127 | 246 | gas_M_visor2 |
| GMV-H | medium flame 1.8 kW, visor intake (d2b) | High | 70.3 | 24 | 94.3 | 105.1 | 90.0 | 115 | 246 | gas_M_visor2_Q6 |
| GHV-M | high flame 3.5 kW, visor intake (d2b) | Medium | 179.2 | 35 | 214.2 | 221.4 | 215.2 | 180 | 354 | gas_H_visor2 |
<!-- /T:env -->

- The pocket of air round the head is mostly the lid's own exhaust (about 60 %, CFD) plus flame gas, held in by the exhaust ring that closes over the head. It follows the exhaust: Low 161 C, Medium 130 C, High 84 C on a medium flame.
- The visor rows are the exterior study's option d2b, which P1 does not have (brief 10.5 set it aside; brief 10.8 allows it as an optional clip-on test part). They are here because they are the only way found to cool the inside of the lid.

**The gas interior study finished while this report was being written** (`analysis/cfd/gas/gas_interior.md`). It finds less heat picked up inside on gas than the lead's basis used here (79 W on a medium flame against about 150 W on induction: the air comes in hot, so the pan warms it less), so the gas reaching the filter and the fan is about 16 K cooler on a medium flame and about 34 K cooler on a high flame than the part table shows. The pan silicone, on the other hand, meets hotter gas seeping in at the seat (287 C on a high flame).

<!-- T:interior -->
*G1. The air path: the lead's pick-up basis used here against the gas interior study (gas_interior.json; est.)*

| Hob | Where | This report, lead's basis (C) | Gas interior study (C) | Difference (K) |
| --- | --- | --- | --- | --- |
| medium flame, Medium | exhaust (gas to the fan) | 166 | 152 | -14 |
| medium flame, Medium | gas entering the pleat pack, mean | 165 | 151 | -14 |
| medium flame, Medium | gas entering the pleat pack, hottest | 174 | 157 | -18 |
| medium flame, Medium | drip dish, hottest | 197 | 170 | -27 |
| medium flame, Medium | glass, hottest | 154 | 163 | +9 |
| medium flame, Medium | pan silicone at the pan, hottest | 230 | 234 | +4 |
| high flame, Medium | exhaust (gas to the fan) | 253 | 222 | -31 |
| high flame, Medium | gas entering the pleat pack, mean | 253 | 222 | -30 |
| high flame, Medium | gas entering the pleat pack, hottest | 262 | 224 | -38 |
| high flame, Medium | drip dish, hottest | 250 | 229 | -21 |
| high flame, Medium | glass, hottest | 215 | 217 | +2 |
| high flame, Medium | pan silicone at the pan, hottest | 250 | 288 | +38 |
<!-- /T:interior -->

What that changes in the verdicts on a medium flame: the drip dish (168 C) stays under the oils' smoke point; the chimney magnets reach their 150 C rating instead of passing it; the nylon drum and wheel sit at their 150 C short-term limit (still 40 K over the long-term one); the motor (about 160 to 168 C), the fan board on the hat (about 170 C), the charged media, the edge sealant (155 C) and the carbon stay over their ratings. Nothing that fails in the table survives on a high flame. The battery times change by about a minute (section 3.5).

### 1.2 The rim, and why a polycarbonate dome cannot be used on gas

The rim is one machined 6061 seat ring with a top ring [LG]. Its 1.0 mm web spreads heat so well (fin efficiency 0.96) that the ring is nearly one temperature. It takes heat from the pan rim through the 2 mm silicone and from the flue gas under the brim, and loses it to the gas above the rim, by radiation to the room and into the glass edge.

<!-- T:rim -->
*G2. The rim on gas: ring-node heat balance (12 in pan; est.)*

| Case | Seat and top ring (C) | Range (C) | S1 at the pan contact (C) | S1 outer edge, hottest (C) | RTV bond S1 to ring (C) | A polycarbonate flange bolted on it (C) | Web fin efficiency | Ring conductance (W/K) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IND-M | 111 | 102-122 | 180 | 118 | 111 | 108 | 0.96 | 1.91 |
| GM-M | 171 | 159-185 | 230 | 187 | 171 | 168 | 0.96 | 1.92 |
| GM-H | 164 | 151-178 | 230 | 180 | 164 | 161 | 0.96 | 1.92 |
| GH-M | 214 | 199-227 | 250 | 245 | 214 | 211 | 0.96 | 1.93 |
<!-- /T:rim -->

<!-- T:rim_paths -->
*G2. Where the ring gets its heat (medium flame)*

| Path (medium flame, Medium fan) | W/K | Far-side temperature (C) | Heat into the ring (W) |
| --- | --- | --- | --- |
| pan rim contact through S1 | 0.490 | 230 | +28.7 |
| S1 underside outside the pan: flue gas | 0.185 | 206 | +6.4 |
| S1 underside outside the pan: pan wall radiation | 0.081 | 230 | +4.8 |
| S1 underside inside the pan: dome air | 0.121 | 184 | +1.6 |
| web top inside the glass edge: dome air | 0.074 | 184 | +0.9 |
| outside faces: gas above the rim | 0.287 | 128 | -12.4 |
| outside faces: radiation to the room | 0.126 | 25 | -18.4 |
| glass edge through S2 and the tube | 0.559 | 151 | -11.6 |
<!-- /T:rim_paths -->

- On a medium flame the ring settles at about 171 C (159 to 185 C over the uncertain contact and coefficients); on a high flame about 214 C; on induction about 111 C (R1 estimated 80 to 115 C).
- The ring feeds about 12 W into the glass edge on a medium flame (the ring is 20 K hotter than the edge there): the glass edge may run 10 to 30 K hotter than the exterior study shows, because that study gave the rim no conduction (est.). On a high flame ring and edge are within 5 K. Tempered glass keeps a margin of more than 30 K in every case.
- **Polycarbonate:** a flange bolted on this ring through a gasket sits at about 168 C on a medium flame, 30 K above polycarbonate's heat-deflection temperature and 45 K above its continuous rating; the dome's outside meets 145 to 190 C gas in the layer that climbs it. On induction the same flange would be at about 108 C, already at the low end of its rating. **A polycarbonate dome cannot be used on gas at all.**
- **Metal dome:** a bought stainless pan lid with a 92 mm hole cut by a metal shop would take any of these temperatures and is a cheap stand-in for heat tests (about $35 to $70), but it is opaque (no fog or smoke test) and it changes the heat balance of the inside. It is not the P1 dome.

### 1.3 The fan on gas

<!-- T:fan_high -->
*G3. "High" on gas with the battery held at 2.0 A (first-choice motor, clean filter; est.)*

| Hob | Cell V (open) | Speed reached (% of High) | Flow (L/s, room equiv.) | Air into the lid (C) | Gas at the fan (C) | Air round the head (C) | rpm | Battery A | Motor loss (W) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| medium flame | 3.9 | 76 | 4.6 | 126 | 158 | 117 | 6799 | 2.00 | 1.85 |
| medium flame | 3.7 | 74 | 4.4 | 127 | 160 | 120 | 6638 | 2.00 | 1.76 |
| medium flame | 3.3 | 69 | 4.2 | 129 | 163 | 126 | 6304 | 2.00 | 1.59 |
| medium flame, visor intake | 3.9 | 85 | 5.1 | 79 | 108 | 107 | 6614 | 2.00 | 1.70 |
| medium flame, visor intake | 3.7 | 82 | 4.9 | 81 | 111 | 110 | 6462 | 2.00 | 1.62 |
| medium flame, visor intake | 3.3 | 77 | 4.6 | 84 | 115 | 116 | 6146 | 2.00 | 1.47 |
| high flame | 3.9 | 62 | 3.7 | 223 | 261 | 230 | 7068 | 2.00 | 2.20 |
| high flame | 3.7 | 60 | 3.6 | 224 | 263 | 235 | 6898 | 2.00 | 2.09 |
| high flame | 3.3 | 56 | 3.4 | 228 | 269 | 245 | 6545 | 2.00 | 1.88 |
<!-- /T:fan_high -->

<!-- T:fan_medium -->
*G3. Medium on gas (est.)*

| Case | Cell V | Speed reached (% of Medium) | Gas at the fan (C) | Battery A | W at 9 V |
| --- | --- | --- | --- | --- | --- |
| GM-M | 3.7 | 99 | 166 | 2.00 | 5.84 |
| GM-M | 3.3 | 94 | 166 | 2.00 | 5.07 |
| GH-M | 3.7 | 83 | 253 | 2.00 | 5.84 |
| GH-M | 3.3 | 79 | 253 | 2.00 | 5.07 |
| GMV-M | 3.7 | 100 | 125 | 1.55 | 4.66 |
| GMV-M | 3.3 | 100 | 125 | 1.82 | 4.66 |
<!-- /T:fan_medium -->

<!-- T:motor_hat -->
*G3. Motor and fan board with the fan running: central (pessimistic); est.*

| Case | Gas at the fan (C) | Motor loss (W) | Fan-board loss (W) | Motor, magnets (C) | Hat and fan board (C) |
| --- | --- | --- | --- | --- | --- |
| IND-M | 68 | 0.99 | 0.69 | 75 (78) | 80 (84) |
| IND-H | 60 | 1.48 | 1.23 | 70 (75) | 79 (86) |
| GM-M | 166 | 1.79 | 1.25 | 177 (183) | 186 (194) |
| GM-High@2A | 160 | 1.76 | 1.25 | 171 (177) | 180 (188) |
| GMV-High@2A | 111 | 1.62 | 1.24 | 121 (127) | 131 (138) |
| GH-M | 253 | 2.07 | 1.28 | 267 (274) | 276 (284) |
| GH-High@2A | 263 | 2.09 | 1.29 | 277 (284) | 286 (295) |
<!-- /T:motor_hat -->

- Hot gas is thin: the same mass of air takes more volume and more pressure, so the fan needs about 80 % more power at 166 C than at 72 C for the same mass of air. Held at the plug's 2.0 A, even Medium is at the limit on a medium flame, and High gives 74 % of its speed (4.4 L/s instead of 6). On a high flame High gives 60 % (3.6 L/s): less than Medium on induction.
- The fan board on the hat runs about 20 K above the gas at the fan: 180 to 186 C on a medium flame; 131 C with the visor intake.
- The motor runs 10 to 18 K above the gas (R6's 0.10 to 0.20 W/K): 171 to 177 C on a medium flame, 121 C with the visor intake. Its N52SH magnets are rated 150 C.

---

## 2. What makes each failing part survive

<!-- T:fixes -->
*G5. What makes each failing part survive (estimates; prices before shipping)*

| Part | Why it fails on gas | The change | Cost (2-piece order, est.) | Mass per lid | Assembly effort |
| --- | --- | --- | --- | --- | --- |
| Dome | polycarbonate fails at a medium flame (its flange sits on a 159-185 C ring) | Tempered glass dome from a pan-lid factory (already the brief 10.5 choice; R4, P1_glass_dome_RFQ.md). A bought stainless pan lid with a 92 mm hole cut by a shop is a cheap opaque stand-in for heat tests only | no change against the r2 plan (glass quoted separately); stand-in lid about $15-30 + $20-40 hole | +254 g against polycarbonate (529 against 275 g) | none |
| S1 pan silicone | at its 230 C rating on a medium flame, over it on a high flame (pan contact 250 C) | Keep the RS PRO 230 C sheet as a consumable for gas tests (replace when it hardens; one sheet makes six rings) and buy one 260 C-class sheet to try (UNCONFIRMED listing) | $20-40 for a 260 C sheet | 0 | same cutting; S1 is re-glued with the RTV below |
| RTV bond of S1 | over its 204 C rating on a high flame | A 260 C silicone (DOWSIL 736 or Momentive RTV106 class, acetoxy: cure 48 h and bake 2 h at 150 C before use) | $15-25 | 0 | same |
| Nozzle ring | acetal fails at a medium flame (about 160 C); PEEK cannot be had at JLCCNC (brief 10.8) | Machined brass ring, same drawing: brass is softer than glass (its ribs cannot scratch the tempered dome) and has no limit here. Acetal stays the induction ring. UNCONFIRMED: brass at JLCCNC (check the material list); fall-back Bakelite (phenolic, about 150 C: marginal) | $30-80 for two (est.) | +39 g (about 46 g against 7 g; the six pads carry 0.4 N more) | same |
| Pleat media | charged polypropylene loses its charge on induction already and melts on gas | Glass-fibre F7-F8 of the 300 C grade (RT Air Filtech RT-HGF07 or -08, sample request of R5 section 6.3): one cartridge for both hobs | samples free to about $50 | 0 | fold once firmly on the press; gloves and mask when cutting |
| Pack edge sealant | DOWSIL 748 over its safe 149 C at a medium flame (174 C) | The same 260 C silicone as the S1 bond, cured and baked before the pack goes near the boards (no food listing is needed: food cooked under P1 is not eaten, ruling 8.12) | $0 (same tube) | 0 | same; one more day of curing |
| Carbon | holds almost no smell above 125 C; a greasy bed must not reach 200-300 C | No material fix (physics, R5 4.2). Keep the gas at the carbon at or below about 125 C by the firmware, ask KLC to confirm a mineral binder, and fit a fresh block after every gas session with heavy frying | $0 (one spare block per gas session, about $8) | 0 | none |
| Chimney magnets | N42SH over 150 C at a medium flame (166 C) | Samarium-cobalt discs Sm2Co17 about 3 x 1.5 mm (300-350 C; about 80 % of the field of N42SH; UNCONFIRMED listing), or keep N42SH and the firmware exhaust stop below 130 C | $10-30 for ten | 0 | same press-in with the 180 C compound |
| Drum, drum top with neck, printed wheel (PA12) | gas at 150-166 C against 110 C long-term, 150 C for minutes; melt at 187 C on a high flame | Option A (first order): keep PA12 and hold the gas at the fan under 110 C by the firmware (that needs the visor intake and High; otherwise P1 stops). Option B (brief 10.6 reserve): drum top, lower drum and wheel machined in 6061 (wheel as an open wheel with a separate shroud ring) | A: $0. B: about $250-600 for one set (drum top $80-200, lower drum $120-300, wheel $50-120; est.) | B: about +90 to +140 g | B: same screws into tapped aluminium; wheel balanced again |
| Motor (N52SH magnets) | magnets at 171-177 C on a medium flame (150 C rating) | No flat motor with 180 C magnets fits (R6). Keep the gas at the fan at or under about 125-130 C: visor intake and High, and the firmware stop; the hat thermostat (130 C) is the magnets' backup | $0 | 0 | none |
| Fan board on the hat (M-E02) | hat at 180-186 C on a medium flame against 105 C connectors and 125 C parts | P1 as designed cannot run it on a medium flame in this worst case: the hat rule stops the fan within minutes (section 4). Option FB: the power stage back on the head board's top face under a black anodised aluminium top cap that radiates to the room (the layout of brief 10.2 / 10.3); it then runs at the top cap's temperature (section 3) | FB: aluminium top cap about $20-40 for two; one board fewer (about -$30); the head board grows by the power stage | FB: about +10 g | FB: simpler (one board, no fan-board cable) |
| Fire thermostat | plastic body in a 180-280 C soak | Metal-can KSD9700 at 130 C (the same series in a metal body) | $5-10 for five | 0 | same |
| Hall board connector and the drum cables | 85 C connector and PVC cables at 160-166 C | Molex PicoBlade (105 C) on the Hall board and silicone- or PTFE-insulated ready-made leads (UNCONFIRMED listing); on a medium flame still over 105 C: induction, the visor at High, or the stop | $10-20 | 0 | same plugs |
| Head shell, top ring, light ring | shell near the pocket air (about 118-124 C settled on a medium flame); light ring PC 120 C | Metal spacers under the loaded screws (brief 10.5 item 4), black finish kept (it radiates to the room); light ring in white MJF PA12 or PC kept with the visor at High | $2-5 | +2 g | same |
| Head board and cell | head interior over 60 C within minutes on a medium flame | Section 3: insulated pocket, phase-change pack, shields; the firmware rules of section 4; bench mode (no live cell) for the first gas tests | section 3 | section 3 | section 3 |
| Visor intake (d2b) as a clip-on test part | not a fix for one part: it lowers the air the lid breathes on a medium flame from 131 to 90 C at Medium, 70 C at 6 L/s (about 81 C at High held at 2 A) | Twin-skin aluminium disc r 85-125 (250 mm across), intake on its top face r 105-125, 23.5 mm chimney gap, drum foot closed; held by 3 to 6 ribs (brief 10.6 reserve) | about $60-150 (two laser-cut 1.0 mm 5052 skins, spacers and ribs; est.) | +80 to +100 g | one more part to clip on; a foot ring closes the shadow gap |
<!-- /T:fixes -->

The parts the task names, in plain words:
- **Dome.** Glass only (above). Polycarbonate is out for gas, at any flame.
- **Cartridge cap and frame.** Already machined 6061 in r2: they survive (up to about 183 C on a medium flame); only the black dye may fade on a high flame. Keep them.
- **Filter media.** The charged polypropylene media is out on gas and is already past its charge rating on induction (77 C at the pack's hottest point). Use the glass-fibre F7-F8 media of the 300 C grade for both hobs, with a 260 C silicone at its edge.
- **Fan.** The bought blower (rated 70 C) is withdrawn already. The printed wheel on the flat motor is the fan, but on a medium gas flame with the V2 intake the motor's magnets, the printed wheel and the fan board on the hat are all past their ratings. Nothing that fits the 27 mm drum is rated higher (R6). The fan can only survive gas if the gas at the fan stays under about 110 to 125 C, which needs the visor intake and High, and then the fan board must leave the hat (it would still settle near 131 C there).
- **Drum and neck.** Printed nylon is past its long-term rating on a medium flame by about 50 K and melts on a high flame. Either hold the gas at the fan under 110 C (firmware plus the visor intake), or machine the drum set and wheel in aluminium (brief 10.6 reserve; about $250 to $600, about +90 to +140 g).
- **Silicone rim.** At its 230 C rating where it touches the pan on a medium flame, over it on a high flame. It is cheap and replaceable: treat it as a consumable in gas tests and try a 260 C-class sheet.

---

## 3. The battery

### 3.1 How strongly the air round the head heats it (new simulations)

The earlier head model (electronics.md B7, P1_r2_checks) took the air round the head from exterior runs in which the head was an adiabatic wall, and assumed 6 W/m2K on its top and side and 3 W/m2K under it. For this report the exterior set-up was run again with the P1 r2 head (dia 80, 17.6 mm, neck dia 56) held at two temperatures and the drum top at its estimated temperature on gas (exhaust less a quarter of its difference to the pocket air), so that the heat flowing into each face gives its heat-transfer coefficient h and the air temperature it sees, T_ref (the method the exterior study used for the glass).

<!-- T:hd -->
*G6. How strongly the air round the head heats it (head-transfer CFD, P1 r2 head; convection only; est.)*

| Operating point | Drum top held at (C) | Top: h (W/m2K) / T_ref (C) | Side: h / T_ref | Underside: h / T_ref | Convective conductance of the head (W/K) | Heat into a head held at 60 C (W) | Air into the lid (C) | Source case |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| induction, Medium | 65 | 24.7 / 47 | 10.6 / 54 | 9.6 / 63 | 0.196 | -1.8 | 36.8 | gas_ind_Q4 |
| gas medium flame, Medium | 162 | 31.3 / 127 | 13.2 / 146 | 13.8 / 153 | 0.251 | 18.8 | 130.6 | gas_M_Q4 |
| gas medium flame, High 6 L/s | 130 | 35.2 / 82 | 14.4 / 101 | 12.6 / 120 | 0.273 | 8.4 | 114.0 | gas_M_Q6 |
| gas high flame, Medium | 252 | 33.9 / 212 | 14.8 / 235 | 15.5 / 243 | 0.276 | 44.6 | 218.4 | gas_H_Q4 |
| gas high flame, High 6 L/s | not run |  |  |  |  |  |  |  |
| gas medium flame, fan stopped (plain lid) | adiabatic | 7.1 / 129 | 16.0 / 127 | 1.1 / 127 | 0.109 | 7.4 | - | gas_M_plain |
| gas high flame, fan stopped (plain lid) | adiabatic | 8.1 / 206 | 18.4 / 202 | 1.2 / 201 | 0.125 | 17.9 | - | gas_H_plain |
<!-- /T:hd -->

- With the fan running, the exhaust ring that closes over the head drives 0.5 to 1 m/s of hot gas across it: **h is 31 to 35 W/m2K on the top and 13 to 16 W/m2K on the side and underside on gas**. Over the whole head that is 0.25 to 0.28 W/K of convection, about four times the 0.064 W/K of the earlier assumption (6 W/m2K top and side, 3 under).
- The side and underside see air hotter than the pocket's average (146 and 153 C at Medium on a medium flame), because the hot drum top and neck heat the air that rises past them.
- A head held at 60 C on a medium flame would take in about 19 W by convection alone at Medium, 8 W at High. Its own electronics release under 1 W.
- With the fan stopped (plain lid), the head sits in the slower plume: 0.11 W/K, 7 W into a head at 60 C. **On gas the head warms about twice as slowly with the fan off as with it on**, although the air round it is about as hot.
- Radiation (not in these runs) is added in the head model: the black top and side radiate to the room (25 C), which cools them; the drum top radiates onto the side and, through the bright foil, hardly onto the underside.
- On induction (Medium) the same runs give 25 / 11 / 10 W/m2K with the air at 47 / 54 / 63 C: three times the convective conductance of the earlier model, but in air near the head's own temperature, so the settled induction cell hardly moves (section 6).

### 3.2 The head's heat balance on gas

Five nodes: top ring and cap, side wall and floor, head board, cell pack, phase-change pack. Paths:
- outside: the convection of 3.1 (interpolated between the 4 and 6 L/s runs for the capped High), radiation to the room and the drum top, the neck wall from the drum top;
- inside: cell to floor (the r2 spreader plate on 0.5 mm silicone: 0.31 W/K), cell to board across the 1.4 mm swell room (0.072 W/K), board to top ring (four steel screws, air and radiation: 0.153 W/K), the neck bore from the fan board on the hat (0.019 W/K, P1_r2_checks), the wires;
- heat made in the head: 0.89 W at High held at 2.0 A, of which 0.24 W in the cell itself;
- the gas round the lid builds up over about 3 minutes after the flame is lit (est.; 2 and 5 minutes are checked in 3.5).

**Check:** set up with P1_r2_checks' coefficients, the model gives that script's induction result to within 0.2 K.

<!-- T:verify -->
*G6. Check: this model set up as P1_r2_checks reproduces its head temperatures*

| Induction, r2 baseline B, r2 coefficients | This model (C) | P1_r2_checks (C) | Difference (K) |
| --- | --- | --- | --- |
| steady, Medium, central | 54.0 | 53.9 | +0.12 |
| after 20 min | 45.8 | 45.5 | +0.22 |
| after 60 min | 53.4 | 53.2 | +0.18 |
<!-- /T:verify -->

Where the cell's heat comes from on a medium flame (as designed, and with the recommended head of 3.9):

<!-- T:paths -->
*G6. Where the cell's heat comes from when it passes 45 C (medium flame, High at 2 A; est.)*

| Head | Minute | Shell (C) | Head board (C) | Top (C) | Hat (C) | From the shell (W) | Up the neck bore (W) | From the board (W) | Own current (W) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r2 as designed | 6 | 62 | 63 | 70 | 142 | 3.4 | 1.7 | 0.8 | 0.24 |
| S+I+P+J | 7 | 73 | 67 | 76 | 145 | 1.7 | 1.9 | 1.2 | 0.24 |
<!-- /T:paths -->

The aluminium spreader plate that cools the cell on induction (it carries the bore's heat to the cooler shell) heats it on gas: the shell is now the hot side. The neck bore, fed by the fan board on a hat already at about 145 C, is the other main path.

### 3.3 The options, alone and combined

| Code | Option | Material, thickness, where it comes from | Height | Cost (est.) |
|---|---|---|---|---|
| S | Reflective shields | Aluminium foil tape with silicone adhesive (260 C class) on the drum top round and under the head, and under the top cap. The head's underside is bright already (r2). Keep the head's top and side black: on gas they radiate to the room and that cools them | 0 | $5 |
| I | Insulated pocket | 1.0 mm aerogel under the whole pack in place of the 0.5 mm silicone pad and 0.5 mm aluminium spreader plate (same height); 0.5 mm aerogel strips on the four sides; aluminised polyimide tape on the pack's top face. The 1.4 mm swell room stays air (nothing may press on the pouch, R7). Material: silica aerogel blanket, 0.017-0.023 W/mK at room temperature (taken as 0.025 hot), sold in 3, 5, 6 and 10 mm (HT650-class blankets, McMaster "aerogel", Armacell ArmaGel HT, Aspen Pyrogel); a 1 mm aerogel paper (battery-pack grade) is made but no small listing was found: UNCONFIRMED. Fall-back: split a 3 mm blanket in two (it is a fibre batt) or compress it to 1.5 mm and accept 0.030 W/mK (checked in 3.5). Wrap every piece in polyimide tape (it sheds silica dust) | 0 | $20 |
| N | PEEK screws | The four M3 screws that clamp the top ring and the board into the board posts in PEEK (250 C) instead of A2 steel: the steel screws are the board's main path to the hot top ring | 0 | $6 |
| M | Thermal mass | A 2.0 mm aluminium plate (20 g) under the pack | +1.5 mm | $10 |
| P | Phase-change pack | 8 g of paraffin melting at about 50 C in two sealed aluminium sachets in the D-spaces beside the pack, bonded to the pocket's side ribs. Paraffin: a refined 50-52 C grade (Rubitherm RT50 class, about 160-180 J/g) or a bio-based PureTemp grade (about 200 J/g, samples from 4 lb at $12-24 per lb through OctoChem; a 48-53 C grade exists among its 200-plus temperatures but was not confirmed): UNCONFIRMED. Leave 15 % air room for the expansion on melting | 0 | $12 |
| B3 | More aerogel over the neck bore | 3.0 mm instead of 1.0 mm (P1_r2_checks variant D) | +2.0 mm | $3 |
| FB | Fan electronics off the hat | The power stage on the head board's top face, bonded by a thermal pad to a black anodised aluminium top cap (brief 10.2 / 10.3); the hat keeps only the motor and the thermostat | 0 | $25 |
| J | The 60 C pack in a paraffin tray | Jauch LP103450 (1,920 mAh, 35 g, 50 x 34 mm, rated 60 C) in a machined aluminium tray filling the 63.0 x 41.5 mm pocket, 7 g of paraffin round the pack in the tray (sealed lid, silicone gasket) | 0 | $8 |
| - | Trickle of cooler intake air | **Not available on gas.** The lid's intake air is as hot as the air round the head at Medium (131 against 130 C) and hotter at High (127 against 120 C). Room air at 25 C exists only beyond the exhaust ring, at r 110 mm or more at the head's height (exterior fields); a duct to it would have to cross the 30-degree exhaust jet. Not designed | - | - |
| - | Moving the cell | Off the lid: bench mode, power from a supply on the counter (brief 10.7). It is the only arrangement that is safe for a session of any length. Inside the lid there is no cooler place: the drum, neck and rim are all hotter than the head | - | - |

<!-- T:bat_M -->
*G6. Cell temperature (C) on gas, medium flame 1.8 kW, fan at High held at 2.0 A, lid and cell at 25 C when the flame is lit, still air (est.)*

| Options | 10 min | 20 min | 40 min | 60 min | Minutes to 55 C | Minutes to 60 C | Head board reaches 85 C (min) | Induction Medium, steady (C) | Head height (mm) | Mass (g) | Cost ($) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r2 as designed | 75.3 | 107.7 | 119.7 | 120.5 | 7 | 7 | 10 | 52.8 | 0 | +0 | 0 |
| S | 73.8 | 106.0 | 118.5 | 119.5 | 7 | 8 | 11 | 52.6 | 0 | +2 | 5 |
| I | 63.6 | 99.7 | 122.1 | 125.7 | 8 | 9 | 10 | 55.2 | 0 | -2 | 20 |
| N | 74.7 | 107.7 | 120.6 | 121.6 | 7 | 7 | 11 | 53.2 | 0 | -1 | 6 |
| M | 68.9 | 102.3 | 118.5 | 120.4 | 7 | 8 | 11 | 52.8 | +1.5 | +20 | 10 |
| P | 71.4 | 96.5 | 116.0 | 119.9 | 7 | 8 | 11 | 52.8 | 0 | +11 | 12 |
| B3 | 73.2 | 105.5 | 117.9 | 118.8 | 7 | 8 | 10 | 51.9 | +2.0 | +0 | 3 |
| FB | 72.3 | 105.3 | 118.3 | 119.3 | 7 | 8 | 10 | 52.8 | 0 | +10 | 25 |
| J | 69.1 | 102.5 | 119.1 | 120.5 | 7 | 7 | 11 | 52.8 | 0 | -4 | 8 |
| S+I | 62.7 | 98.4 | 121.2 | 125.2 | 8 | 9 | 11 | 55.2 | 0 | +0 | 25 |
| S+I+P | 59.0 | 86.1 | 110.7 | 121.7 | 9 | 10 | 11 | 55.2 | 0 | +11 | 37 |
| S+I+J | 60.6 | 87.2 | 118.6 | 124.6 | 8 | 10 | 11 | 55.2 | 0 | -4 | 33 |
| S+I+P+J | 57.8 | 67.7 | 109.1 | 121.3 | 9 | 11 | 12 | 55.2 | 0 | +7 | 45 |
| S+I+N+P+J | 56.9 | 67.1 | 109.0 | 123.0 | 10 | 11 | 14 | 56.5 | 0 | +6 | 51 |
| S+I+P+B3+J | 55.1 | 66.0 | 104.2 | 117.5 | 10 | 12 | 12 | 53.7 | +2.0 | +8 | 48 |
| S+I+M+P+B3+J | 50.4 | 65.2 | 98.2 | 114.1 | 11 | 14 | 13 | 53.7 | +3.5 | +28 | 58 |
| FB+S+I | 58.8 | 93.7 | 116.8 | 120.9 | 9 | 10 | 10 | 53.9 | 0 | +10 | 50 |
| FB+S+I+P+J | 54.7 | 66.3 | 104.5 | 116.9 | 10 | 12 | 10 | 53.9 | 0 | +17 | 70 |
<!-- /T:bat_M -->

<!-- T:bat_H -->
*G6. Cell temperature (C) on gas, high flame 3.5 kW, fan at High held at 2.0 A, lid and cell at 25 C when the flame is lit, still air (est.)*

| Options | 10 min | 20 min | 40 min | 60 min | Minutes to 55 C | Minutes to 60 C | Head board reaches 85 C (min) | Induction Medium, steady (C) | Head height (mm) | Mass (g) | Cost ($) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r2 as designed | 125.6 | 185.5 | 202.7 | 203.5 | 4 | 5 | 5 | 52.8 | 0 | +0 | 0 |
| S | 121.6 | 180.8 | 199.3 | 200.3 | 4 | 5 | 5 | 52.6 | 0 | +2 | 5 |
| I | 98.2 | 165.9 | 204.5 | 210.1 | 6 | 6 | 5 | 55.2 | 0 | -2 | 20 |
| N | 124.0 | 184.9 | 203.7 | 204.6 | 4 | 5 | 5 | 53.2 | 0 | -1 | 6 |
| M | 113.0 | 176.2 | 201.4 | 203.3 | 5 | 5 | 5 | 52.8 | +1.5 | +20 | 10 |
| P | 116.2 | 169.5 | 199.4 | 203.0 | 4 | 5 | 5 | 52.8 | 0 | +11 | 12 |
| B3 | 122.4 | 182.5 | 200.6 | 201.4 | 4 | 5 | 5 | 51.9 | +2.0 | +0 | 3 |
| FB | 120.6 | 182.0 | 200.6 | 201.4 | 5 | 5 | 5 | 52.8 | 0 | +10 | 25 |
| J | 114.2 | 181.3 | 202.3 | 203.4 | 4 | 5 | 5 | 52.8 | 0 | -4 | 8 |
| S+I | 95.9 | 162.4 | 201.9 | 207.9 | 6 | 6 | 5 | 55.2 | 0 | +0 | 25 |
| S+I+P | 88.6 | 138.0 | 189.5 | 203.8 | 6 | 7 | 5 | 55.2 | 0 | +11 | 37 |
| S+I+J | 81.7 | 152.9 | 199.4 | 207.4 | 6 | 6 | 5 | 55.2 | 0 | -4 | 33 |
| S+I+P+J | 77.3 | 128.3 | 188.0 | 203.6 | 6 | 7 | 5 | 55.2 | 0 | +7 | 45 |
| S+I+N+P+J | 75.4 | 123.6 | 186.7 | 205.2 | 6 | 7 | 6 | 56.5 | 0 | +6 | 51 |
| S+I+P+B3+J | 74.6 | 120.8 | 181.7 | 198.6 | 6 | 7 | 5 | 53.7 | +2.0 | +8 | 48 |
| S+I+M+P+B3+J | 70.0 | 109.0 | 172.0 | 193.7 | 7 | 8 | 5 | 53.7 | +3.5 | +28 | 58 |
| FB+S+I | 90.1 | 156.2 | 195.9 | 201.9 | 6 | 7 | 5 | 53.9 | 0 | +10 | 50 |
| FB+S+I+P+J | 74.6 | 122.4 | 182.3 | 197.7 | 6 | 7 | 5 | 53.9 | 0 | +17 | 70 |
<!-- /T:bat_H -->

How to read the tables (fan at High throughout, as if nothing stopped it):
- Insulation alone (I) helps for the first minutes and then makes it worse: it cuts the cell off from the shell, but the heat from the hat still comes up the bore and can no longer leave. Insulation needs stored heat (P, J) beside it.
- The paraffin holds the cell near 50 C while it melts: about 1,400 J for 8 g, 2,700 J with the tray's 7 g. That is about 5 to 10 minutes of the 5 W that reaches the cell on a medium flame.
- No option or combination inside the 17.6 mm head keeps the cell under 60 C for more than about 11 minutes on a medium flame with the fan running at High; 3.5 mm more height (B3 + M) makes it about 14.
- PEEK screws (N) gain almost nothing on gas and cost 0.4 to 1.3 K on induction: they are not in the recommendation.
- The induction column (settled, Medium, with the induction head run's coefficients): the insulated pocket costs about 2.4 K on induction, because the fan board's heat from the bore can no longer reach the cooler shell. With the 60 C Jauch pack that leaves about 5 K of margin at Medium in still air.
- The head board passes 85 C (its parts' rating) a minute or so after the cell's limit.

### 3.4 After the stop: the time the cook has to lift the lid

![Cell temperature after a medium gas flame is lit](fig/P1_gas_cell_vs_time.svg)

*Figure: cell temperature after a medium flame is lit (model worst case), fan at High until the cell's stop (dot), then off with the lid left on the flame. Made by `P1_gas_thermal.py` (`fig/P1_gas_cell_vs_time.svg` and `.png`); the numbers are in the tables of this section.*

**P1 as it would really run.** With the fan board on the hat, the hat rule (section 4) stops the fan before the cell's own stop. The lid then sits on the flame with its fan off, and the cell's clock runs on:

<!-- T:p1_timeline -->
*G6. P1 as it would run: the hat rule stops the fan, the lid stays on the flame (cold start; est.)*

| Hob | Head | Fan stopped by the hat rule at (min) | Cell at 10 min | Cell at 20 min | Minutes to 43 C | to 50 C | to 55 C | to 60 C | to 70 C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| medium flame | r2 as designed | 4.0 | 69.8 | 94.0 | 4.7 | 5.8 | 6.7 | 7.7 | 10.1 |
| medium flame | S | 4.0 | 67.7 | 90.9 | 4.8 | 6.0 | 7.0 | 8.1 | 10.7 |
| medium flame | S+I+P+J | 4.0 | 54.8 | 62.7 | 6.5 | 8.5 | 10.1 | 13.4 | 26.5 |
| medium flame, visor intake | r2 as designed | 6.1 | 64.4 | 84.5 | 5.2 | 6.5 | 7.5 | 8.8 | 11.9 |
| medium flame, visor intake | S | 6.1 | 63.5 | 83.4 | 5.3 | 6.6 | 7.7 | 9.0 | 12.3 |
| medium flame, visor intake | S+I+P+J | 6.1 | 50.4 | 59.5 | 7.4 | 9.9 | 12.0 | 23.0 | 33.6 |
| high flame | r2 as designed | 2.8 | 109.7 | 150.1 | 3.2 | 3.8 | 4.2 | 4.6 | 5.5 |
| high flame | S | 2.8 | 103.6 | 142.1 | 3.3 | 3.9 | 4.3 | 4.8 | 5.7 |
| high flame | S+I+P+J | 2.8 | 70.9 | 102.0 | 4.2 | 5.2 | 6.0 | 6.8 | 9.5 |
<!-- /T:p1_timeline -->

**If the fan could keep running until the cell's own stop** (fan electronics off the hat, option FB, or a milder kitchen), the cell reaches its stop sooner, and the time left after it is:

<!-- T:bat_stop -->
*G6. The fan stops at the cell limit; the lid stays on the flame (plain-lid plume; est.)*

| Options | Pack | Hob | Cell stop (C) | Minutes of fan at High before the stop | Then minutes to 70 C | Then minutes to 80 C |
| --- | --- | --- | --- | --- | --- | --- |
| r2 as designed | USE 55 C | medium flame | 53 | 6.3 | 3.3 | 6.2 |
| r2 as designed | USE 55 C | medium flame, visor intake | 53 | 7.0 | 4.5 | 9.3 |
| r2 as designed | USE 55 C | high flame | 53 | 4.2 | 1.3 | 2.2 |
| S+I+P | USE 55 C | medium flame | 53 | 8.6 | 5.5 | 13.7 |
| S+I+P | USE 55 C | medium flame, visor intake | 53 | 9.9 | 9.0 | 27.8 |
| S+I+P | USE 55 C | high flame | 53 | 5.7 | 2.1 | 3.6 |
| S+I+P+J | Jauch 60 C | medium flame | 58 | 10.1 | 14.6 | 19.5 |
| S+I+P+J | Jauch 60 C | medium flame, visor intake | 58 | 11.9 | 19.4 | 27.7 |
| S+I+P+J | Jauch 60 C | high flame | 58 | 6.4 | 2.0 | 8.1 |
| S+I+P+B3+J | Jauch 60 C | medium flame | 58 | 10.9 | 16.8 | 22.8 |
| S+I+P+B3+J | Jauch 60 C | medium flame, visor intake | 58 | 12.7 | 21.2 | 30.7 |
| S+I+P+B3+J | Jauch 60 C | high flame | 58 | 6.8 | 2.6 | 9.3 |
| FB+S+I+P+J | Jauch 60 C | medium flame | 58 | 11.0 | 17.2 | 23.9 |
| FB+S+I+P+J | Jauch 60 C | medium flame, visor intake | 58 | 12.6 | 21.0 | 31.0 |
| FB+S+I+P+J | Jauch 60 C | high flame | 58 | 6.9 | 2.8 | 9.6 |
<!-- /T:bat_stop -->

### 3.5 How sure

<!-- T:bat_sens -->
*G6. How sure: the recommended head under other assumptions (est.)*

| Recommended head, medium flame, High at 2 A | 10 min | 20 min | 40 min | 60 min | Minutes to 55 C | Minutes to 60 C | Head board peak (C) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| recommended head, central | 57.8 | 67.7 | 109.1 | 121.3 | 9.3 | 10.8 | 116 |
| convection as r2 assumed (h 8 / 6 / 3 W/m2K) | 48.4 | 61.5 | 88.5 | 104.9 | 12.4 | 16.8 | 100 |
| convection 30 % higher than the CFD | 59.8 | 71.0 | 113.0 | 124.3 | 8.7 | 10.1 | 119 |
| convection 30 % lower than the CFD | 54.7 | 65.7 | 103.3 | 116.8 | 10.1 | 12.1 | 112 |
| warm range hood above: the top sees 45 C, not 25 C | 58.6 | 68.9 | 111.3 | 123.6 | 9.1 | 10.5 | 119 |
| paraffin 160 J/g (low end) | 57.8 | 69.6 | 110.1 | 121.6 | 9.3 | 10.8 | 116 |
| paraffin 210 J/g (high end) | 57.8 | 67.3 | 107.6 | 120.9 | 9.3 | 10.8 | 116 |
| paraffin melting at 46 C | 56.5 | 67.5 | 109.5 | 121.4 | 9.4 | 12.1 | 116 |
| paraffin melting at 54 C | 58.0 | 70.4 | 108.6 | 121.2 | 9.3 | 10.5 | 116 |
| aerogel 0.030 W/mK (compressed or hot) | 58.7 | 69.2 | 110.2 | 121.2 | 9.0 | 10.5 | 116 |
| cell already at 40 C at the start (second cook) | 61.2 | 71.8 | 110.8 | 121.8 | 7.3 | 9.3 | 116 |
| gas at full temperature from the first second (no build-up) | 63.9 | 75.9 | 112.0 | 122.1 | 6.6 | 7.9 | 116 |
| fast build-up (2 min) | 60.4 | 69.9 | 110.2 | 121.6 | 8.4 | 9.9 | 116 |
| slow build-up (5 min) | 52.3 | 66.3 | 106.6 | 120.6 | 10.8 | 12.7 | 116 |
| visor intake (d2b) fitted | 52.7 | 63.6 | 94.1 | 106.0 | 10.7 | 13.3 | 105 |
| gas at the fan 14 K cooler, as the interior study finds (air round the head 8 K cooler) | 55.5 | 65.6 | 101.8 | 113.8 | 9.9 | 11.8 | 109 |
| Medium instead of High (no gas step-up) | 59.4 | 71.2 | 115.2 | 127.7 | 8.9 | 10.2 | 123 |
<!-- /T:bat_sens -->

- The largest uncertainty is the convection itself: with the earlier, weaker coefficients the recommended head would last about 17 minutes instead of 11 (fan at High). The CFD's coefficients are used as the central case because they come from the actual flow round this head; a test with a heated dummy head would settle it.
- A cell that starts warm (a second cook) loses about 1.5 minutes; a quick build-up of the flame's heat loses 1 to 3; a range hood above makes almost no difference.
- The paraffin's grade matters little; a lower melting point (46 C) gains about a minute. The interior study's cooler gas at the fan (16 K) also gains about a minute.

### 3.6 With the visor intake

With the visor intake (exterior option d2b) the air round the head at the capped High is about 110 C instead of 120 C, the fan board on the hat settles at 131 C instead of 180 C, and the hat rule stops the fan after about 6 minutes instead of 4. The recommended head then reaches 60 C after about 23 minutes (P1 as it would run) or 13 minutes with the fan kept at High. It helps, but the head is still in air far above 60 C.

### 3.7 What the founder's thermometer test will mean

The founder's test of brief 10.5 item 11 (a meat thermometer 2 to 3 cm above the knob of a plain glass lid on their own stove at their searing flame) reads, in effect, the air round the head. The model predicts 129 C for a medium flame. The table keeps the model's flow and coefficients and scales every gas temperature to the reading.

<!-- T:thermometer -->
*G6. Session length against the air round the head (medium-flame flow pattern, fan at High; gas temperatures scaled; est.)*

| Air round the head (C) | Gas at the fan (C) | r2 head: cell at 20 min | r2: min to 55 C | r2: min to 60 C | Recommended head: cell at 20 min | Recommended: min to 55 C | Recommended: min to 60 C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60 | 74 | 59.0 | 16 | 22 | 52.7 | 52 | 61 |
| 70 | 88 | 67.2 | 12 | 14 | 55.5 | 18 | 42 |
| 80 | 103 | 75.3 | 10 | 12 | 57.9 | 14 | 32 |
| 90 | 117 | 83.4 | 9 | 10 | 60.3 | 12 | 19 |
| 100 | 131 | 91.4 | 8 | 9 | 62.7 | 11 | 14 |
| 110 | 145 | 99.4 | 7 | 8 | 65.1 | 10 | 12 |
| 120 | 160 | 107.7 | 7 | 7 | 67.7 | 9 | 11 |
<!-- /T:thermometer -->

- Read it with the founder's reading: about 70 C, the recommended head carries a 40-minute session at High; 80 C, about 30 minutes; 90 C, about 19; 100 C or more, 11 to 14.
- The head as designed reaches 60 C within 12 to 14 minutes even at 70 to 80 C, because its spreader plate couples the cell to the hot shell and the fan board on the hat sits about 20 K above the gas.
- The fan is assumed to keep running here; with the fan board on the hat, the hat rule would stop it once the gas at the fan passes about 85 C (air round the head above about 70 C).

### 3.8 Bench mode on gas

<!-- T:bench -->
*G6. Bench mode on gas: the dummy cell and the head board (fan at High until the hat rule stops it, then off, lid left on; est.)*

| Head | Flame | Dummy 10 min | 20 min | 40 min | 60 min | Head board peak (C) | Head board reaches 85 C (min) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r2 as designed | medium | 69.1 | 93.7 | 106.4 | 108.2 | 102 | 16.7 |
| r2 as designed | high | 109.3 | 149.9 | 166.4 | 167.8 | 155 | 6.7 |
| S+I+P+J | medium | 54.0 | 62.7 | 91.4 | 104.2 | 98 | 33.1 |
| S+I+P+J | high | 70.8 | 101.6 | 149.5 | 163.6 | 149 | 7.5 |
<!-- /T:bench -->

- In bench mode the cell is a dummy and only the electronics need protecting. The head board's 85 C parts are passed after about 17 minutes (as designed) or 33 minutes (recommended head) on a medium flame with the lid left on, and after about 7 to 8 minutes on a high flame: the board-temperature rule of section 4 is needed in bench mode too.

### 3.9 Recommendation for the battery

1. **First gas tests in bench mode** (brief 10.7): a dummy cell with a temperature sensor in the pocket, power from a supply on the counter through a long silicone-insulated lead, and the firmware rules of section 4. The head board's own sensor stops the test at 85 C.
2. **The head for gas, recommended (S+I+P+J):** foil shields, aerogel pocket, paraffin sachets in the D-spaces, the Jauch 60 C pack in an aluminium tray with 7 g of paraffin round it. About $45, no extra height, about 7 g more. It is the simplest arrangement that adds most of the minutes available: every piece is cut, filled or dropped in, and nothing presses on the pouch. It costs about 2.4 K on induction (55.2 against 52.8 C settled at Medium, still air; section 6), which the 60 C pack carries.
3. **What brief 10.8 decided** (written after a draft of this report): the paraffin sachets and the tray are **not in the first build** (loose parts and wax beside a lithium pack; reconsidered after the gas measurement); the foil and the aerogel floor of the r2 definition stay; a buzzer goes on the head board; the 55 C pack is for induction only. The first build's head is therefore the "S" row: on a medium flame in the worst case its cell would reach 55 C about 7 minutes and 60 C about 8 minutes after lighting, which is why its gas tests run without a live cell.
4. **The USE 3,000 mAh pack (55 C) is for induction only.** On gas its 53 C stop comes a minute or two earlier and it leaves less time after the stop.
5. **A live cell goes over a gas flame only after** the bench-mode test has shown the pocket temperature on the founder's stove, and the thermometer test has been read against 3.7.
6. **Session it allows on gas, cold start, model worst case:** with P1 as it would run (the hat rule stops the fan after about 4 minutes on a medium flame), the recommended head reaches 55 C after about 10 minutes, 60 C after about 13 and 70 C after about 26; on a high flame, 60 C after about 7 minutes. With the fan kept running at High (fan electronics off the hat), the 58 C stop comes after about 10 minutes on a medium flame, and about 15 minutes more pass before 70 C if the lid is left on. In a kitchen where the plain-lid thermometer reads 70 to 80 C, 30 to 40 minutes.
7. **What the firmware does on the way:** gas detected → High, amber; cell 45 C → amber flashing and the buzzer ("lift the lid off the flame soon"); 50 C → red flashing; 58 C (53 C with the 55 C pack) → fan off, red steady, latched; no restart until the lid is cool; no charging until the cell is under 43 C and the intake under 40 C. Section 4.

---

## 4. The firmware's temperature rules on gas

<!-- T:fw_rules -->
*G7. The firmware temperature rules for gas (first values; the bench and gas tests adjust them)*

| Rule | Trigger | Action | Margin and basis | Protects |
| --- | --- | --- | --- | --- |
| Gas detected | intake probe 55 C or more for 20 s | switch to gas mode: fan to High (the coolest air round the head), ring amber | induction never reaches it (warmest intake 47 C) | every part: High gives the coolest pocket and exhaust on gas |
| Exhaust step-up | exhaust 100 C or more | High (if not already), amber | induction exhaust 60-77 C (89 C on a 260 C pan at Low) | PA12 drum and wheel (110 C long-term) |
| Exhaust stop | exhaust 110 C for 60 s, or 125 C at once | fan off, ring red ("lift the lid off the flame"), latched until a press | PA12 110 C long-term / 150 C for minutes; motor magnets 150 C less 15-25 K of motor rise; carbon 125 C | drum, wheel, motor, carbon |
| Hat step-up | hat sensor 100 C or more | High, amber |  | fan board |
| Hat stop | hat 105 C for 30 s, or 110 C at once | fan off, red, latched | connectors 105 C, ICs 125 C ambient; magnets about 9 K under the hat | fan board, motor magnets |
| Fire backup (hardware) | thermostat on the hat opens at 130 C | fan supply cut | 25 K over the connectors' rating: a backup, not the rule | everything |
| Intake stop | intake 120 C or more | fan off, red, latched | kept from brief 10.5 as a backup | - |
| Cell, gas mode (60 C pack) | cell 45 C: amber flashing and the buzzer; 50 C: red flashing; 58 C: fan off, red steady | lift the lid off the flame: the cell keeps warming after the stop | stop 2 K under the 60 C rating (Jauch); USE pack 40 / 45 / 53 C | cell |
| Cell, induction | as r2: step Low up to Medium at the pack setting (55 / 50 C); stop at 60 / 55 C | unchanged | R7, brief 10.7 | cell |
| Head board | board sensor 80 C: red; 85 C: fan off, ring to a slow red blink | protects the 85 C parts (charger, LED driver, accelerometer) | ESP32-C3 105 C keeps logging | head board |
| Charging | only with the cell at 5-43 C and the intake under 40 C | "waiting to charge" otherwise | unchanged window; the intake condition is new | cell |
| Restart after a gas stop | only after a press, with the intake under 50 C and the cell under 45 C | no automatic restart | a hot soak must not be blown through the board | fan board |
<!-- /T:fw_rules -->

<!-- T:fw_times -->
*G7. How soon the rules act after a gas flame is lit (fan at High; est.)*

| Hob and intake | Gas at the fan, settled (C) | Hat, settled (C) | Exhaust reaches 100 C (min) | Exhaust reaches 110 C (min) | Hat reaches 105 C (min) | Hat reaches 115 C (min) |
| --- | --- | --- | --- | --- | --- | --- |
| medium flame, V2 exterior, High at 2 A | 160 | 180 | 2.0-4.4 | 2.3-5.3 | 2.4-5.2 | 2.8-6.0 |
| medium flame, visor intake, High at 2 A | 111 | 131 | 4.5-10.7 | 10.0-24.5 | 3.9-8.5 | 4.9-10.9 |
| high flame, V2 exterior, High at 2 A | 263 | 284 | 1.1-2.2 | 1.2-2.5 | 1.6-3.4 | 1.8-3.7 |
<!-- /T:fw_times -->

- With the fan board on the hat, the hat rule acts first on every gas flame: on a medium flame the fan runs about 2.5 to 5 minutes; with the visor intake about 4 to 8.5 minutes; on a high flame under 2 to 3.5 minutes.
- The exhaust values are set by the printed nylon drum and wheel (110 C long-term) and the motor's magnets (150 C, less the motor's rise). If the drum set and wheel are made in aluminium and the fan electronics leave the hat, the exhaust stop may rise to 125 C sustained; the magnets then set it.
- On gas the fan's speed hardly helps the cell: High lowers the air round the head (120 against 130 C) but scrubs the head harder; stopping the fan slows the head's warming by about half. The gas mode chooses High for the fan's own parts (cooler gas at the fan), not for the cell.
- The cell's gas warnings start 13 K below its stop, because on gas the cell keeps warming after the stop (section 3.4).
- These are first values. The bench-mode gas test (dummy cell) and the founder's thermometer test set the real ones.

---

## 5. Issues for the lead

1. **P1 cannot work as a fume lid on a medium gas flame in the model's worst case.** It survives, protects itself within minutes and measures. Making it work needs, together: the visor intake (or another intake that breathes cooler air), the fan electronics off the hat, metal or 200 C-class parts in the drum and wheel, and a battery outside the hot head. Decision: P1's first order as "survive and measure" on gas (recommended), or the full gas package.
2. **The founder's thermometer test decides how much of this applies.** The model predicts 129 C above the knob of a plain lid on a medium flame. Section 3.7 turns the reading into session minutes. Ask for it now, before anything is ordered (brief 10.5 item 11).
3. **The earlier head model under-estimates the outside heat transfer** about four-fold with the fan running (new CFD, section 3.1). On gas it shortens every battery time. On induction it barely moves the settled cell (52.8 against 53.2 C for the head as designed at Medium) but the head warms faster (49 instead of 45.5 C after 20 minutes). P1_r2_checks and electronics.md B7 should take the CFD coefficients (brief 10.8 already asks for it).
4. **The fan board on the hat** is the first part to fail on gas (180 to 186 C) and still settles near 131 C with the visor intake. Brief 10.7 put it there for the induction head-heat budget. Option FB (the power stage back on the head board under a black aluminium cap that radiates to the room) keeps it cooler on gas and is neutral for the cell on induction in this model (52.8 C), but it puts the head board's 85 C parts at the cap's temperature on gas (85 C after about 10 minutes). It is a production question more than a P1 one.
5. **High is weak on gas at the 2.0 A cap:** 4.4 L/s instead of 6 on a medium flame; 3.6 L/s on a high flame, less than Medium. Even Medium is at the cap on a medium flame.
6. **Charged filter media** is already past its stable-charge limit on induction (77 C at the pack's hottest point against 70 C). Use the glass-fibre media on both hobs.
7. **A buzzer** on the head board: on gas the only protection left after the stop is the cook lifting the lid, and a light ring under steam and smoke may not be seen. (Decided in brief 10.8.)
8. **The USE 55 C pack** is induction-only (decided in brief 10.8); gas work with a live cell uses the Jauch 60 C pack, with the paraffin tray once brief 10.8's re-consideration after the gas measurement allows it.
9. **The visor intake as a clip-on test part** (optional in brief 10.8): it is the only change found that cools the inside of the lid on gas (air in 81 C at High instead of 127 C; the hat rule acts at about 6 instead of 4 minutes; the recommended head's cell reaches 60 C at about 23 instead of 13 minutes).
10. **Steam after a protective stop:** once P1 stops on gas it is a plain lid and traps steam. The guide should say: when the ring turns red on gas, lift the lid off.
11. **The interior gas study (now finished)** puts the gas at the filter and the fan about 16 K (medium flame) and 34 K (high flame) below the lead's pick-up basis that the part table uses, as the task asked. Section 1.1 lists the verdicts that change; none of the failures on a medium flame goes away except the drip dish. Setting `PICKUP` in `P1_gas_thermal.py` from the interior study re-states every air-path row.
12. **No PEEK at JLCCNC** (brief 10.8): the gas nozzle ring proposed here is machined brass (softer than glass, no temperature limit here; about 46 g instead of 7 g). Confirm brass on JLCCNC's material list; acetal stays the induction ring.

---

## 6. How the numbers were made, the checks, and the limits

**Method.**
- Air the lid breathes, the air round the head, glass and rim temperatures: the exterior gas study (axisymmetric steady RANS of still room air, 25 C room).
- Parts in the air path: the air the lid breathes plus the lead's inside pick-up (45 / 35 / 24 K at Low / Medium / High); each interior part keeps the offset from its reference air (fresh air for the hub side, the exhaust for the filter side) that it had in the induction coupled runs; the basket dish is capped at the pan floor. The exterior study's own exhaust estimate is 6 to 11 K higher.
- Rim: one heat-balance node for the aluminium ring, with ranges over the pan contact and the coefficients.
- Fan: the r2 power tree with R3's hot-gas duty, held at 2.0 A; the flow, the air the lid breathes and the gas at the fan solved together; motor and hat from R6 and the r2 hat node.
- Head: five lumped nodes with the CFD convection of section 3.1 (interpolated between the 4 and 6 L/s runs; one run and the exterior pocket's change with flow where only one exists), nonlinear radiation, the r2 bore and floor paths; the gas round the lid builds up with a 3-minute time constant after lighting; after a stop, the plain-lid coefficients, with the drum and hat soaking at the last gas temperature at the fan.
- How soon the rules act: the gas at the fan rising with a 3-minute time constant (2 to 5), the hat following it with 1.6 minutes (1.2 to 2.1, electronics.md B6).

**Checks** (all pass; the script lists them): the rim ring's heat balance closes; the aluminium web is a near-isothermal fin (0.96); High is capped on gas; the head model, set up as P1_r2_checks, gives that script's induction result within 0.2 K; the head-transfer CFD closes its energy balance (within about 1 W in every case, `metrics.json` of each case) and its air into the lid reproduces the exterior study (130.6 against 130.5 C at Medium on a medium flame, 114.0 against 113.9 C at High).

<!-- T:ind_check -->
*Induction, Medium, still air: the cell with the earlier and the new outside coefficients (est.)*

| Head | Outside coefficients | Cell after 20 min (C) | after 60 min (C) | steady (C) |
| --- | --- | --- | --- | --- |
| P1_r2_checks (its own model, baseline B) | r2 h: 6 / 6 / 3 W/m2K, air from electronics.md B7 | 45.5 | 53.2 | 53.9 |
| r2 as designed | r2 coefficients (h 6 / 6 / 3, B7 air) | 45.5 | 52.7 | 53.2 |
| r2 as designed | head-transfer CFD (induction run) | 49.1 | 52.7 | 52.8 |
| S+I+P+J | r2 coefficients (h 6 / 6 / 3, B7 air) | 42.5 | 50.5 | 55.6 |
| S+I+P+J | head-transfer CFD (induction run) | 45.4 | 50.7 | 55.2 |
<!-- /T:ind_check -->

**Limits.**
- Everything rests on the exterior study's worst case: still air, a closed ring of flue gas. A real kitchen is probably milder; the thermometer test of 3.7 says by how much.
- The interior on gas is not simulated yet: the air-path temperatures carry the lead's pick-up basis. The CFD head runs used the exterior study's exhaust estimate (6 to 7 K hotter than the lead's basis), so the air round the head may be about 4 K cooler than taken (est.).
- The head is five lumps. Its internal paths are estimates (the screw path, the air gaps, the bore, the two paraffin packs lumped as one). The CFD coefficients are for a head at one uniform temperature, a smooth body of revolution, convection only.
- The capped High (4.4 L/s on a medium flame, 3.6 L/s on a high flame) lies off the run points: its air and coefficients are interpolated or shifted. High at 6 L/s on a high flame was run by neither study (cases `gas_hd_H6_*` are defined in `gas_head_ht.py` but were not needed): its air into the lid is scaled from the medium flame.
- The paraffin, the aerogel paper and the samarium-cobalt magnets are not confirmed products; their figures are typical values. The motor's bearing grease and winding grade and the thermostat's plastic body are not known.
- Nothing is measured.

---

## 7. Files and re-run

```bash
cd /home/user/panhalo/analysis/cfd/gas
nice python3 gas_head_ht.py queue        # head-transfer cases gas_hd_* (at most 2 solvers; restart-safe)
python3 gas_head_ht.py post               # heat flux into the head of every finished case, and the h / T_ref fit
cd /home/user/panhalo/proto/docs
python3 P1_gas_thermal.py                 # every table; writes P1_gas_thermal.json and fills this report
```

- `proto/docs/P1_gas_thermal.py`, `P1_gas_thermal.json`, this report.
- `analysis/cfd/gas/gas_head_ht.py`, `gas_head_ht.json`, cases `analysis/cfd/gas/cases/gas_hd_*` (each with `head_ht.json`, `metrics.json` and its logs; `gas_head_ht.py` also defines `gas_hd_H6_*`, not run).
- Figure: `proto/docs/fig/P1_gas_cell_vs_time.svg` and `.png`.
- Work log: `proto/docs/P1_gas_thermal_WORKLOG.md`.
