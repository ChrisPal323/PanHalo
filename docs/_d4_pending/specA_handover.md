# specA hand-over to specB: `docs/V2_design_spec.md`, revision D4

From specA, 23 November 2026. specA has finished its half: the title block, sections 0 to 3, 4.1 and 4.2, section 9 and "Issues found in the spec". The file is consistent at the seams: every specA section is D4; every specB section (4.3, 4.4, 5, 6, 7, 8, 10, 11, the appendices and the revision notes) is still the D3 text, untouched. The D3 file is archived at `docs/archive/V2_design_spec_D3.md`.

Tools you can reuse:
- `analysis/spec_v2/v4_spec_sizing.py` (results in `v4_spec_results.json`): every CAD V4 area, height, food room, pan fit and mass, the speeds at 3 / 3.65 / 4 / 6 L/s, and the CFD fix numbers copied from the case metrics, `interior_results.json` and `exterior_results.json`. It does not compute pressure, noise, power, runtime or temperatures.
- `python3 v4_spec_sizing.py --check` fails on any disagreement with CAD V4 and on any D3 leftover in specA's sections; it also lists the D3 leftovers it finds in **your** sections (53 at hand-over). It reads the headings, so it keeps working after you edit.
- My register of pending markers: `docs/_d4_pending/specA_register.md` (37 value markers plus the 2 marker definitions in the Tags list).

## 1. What I changed, section by section

| Section | What D4 now says |
|---|---|
| Title block | Revision D4, 23 Nov 2026. "What this document is" and a new **"What D4 changes, in plain words"** replace the D3 "Lead section 10 came after this revision" notice. Basis re-ordered by authority (decision record 1-12, CAD V4, fix study, electronics rev 3, sizing script, 1-D model pending, cost authority). Tags: [CAD V4], [CFD fix], [CFD old], `[pending D4 model]`, `[pending D4 cost]` (the old [CFD] and [CAD v3] tags are gone). |
| 0 Summary | **Renumbered.** 0.1 "The lid in plain words: your questions answered" (air source, the two gaps, suction, why food is not steamed with the simulated numbers, food room, three cleaning groups, battery and its heat protection, what fits, hob types). 0.2 "What is decided (engineering summary)", including the six moves of the airflow fix and what the simulation found. 0.3 "Headline numbers". 0.4 "What to do this week" (RFQs: glass, stamping house for the stepped basket and trim band, filter OEM with a spare 1.5 mm-nozzle cap, fan OEM provisional, 125 °C deck-board parts; order lists; filter rig; Rev A prep; firmware compile; no gas). |
| 1.1 | Parts table reorganised into the founder's three cleaning groups (power puck wipe-clean; cartridge replaced; dome assembly and basket in the dishwasher). "Simulated for induction, ceramic and electric hobs only". |
| 1.2 | Hot flows and the 3.65 L/s set-point marked pending; cell step-up added to the protection note; lead 11.5 (exhaust limit wins). |
| 1.3 | Every requirement re-stated with a **Status** column. R3, R17, R19, R20, R29 restated by the rulings; R13 from `_d4_notes_electronics.md` item 1; R14 from its B-list; R17 from item 14a and lead 12.1 item 5 (d); R23 with the battery-rail switch. **New R31** (head heat ≤ 0.3 W Medium / 0.6 W High) and **R32** (hob types). |
| 1.4 | V1 vs V2 updated (drum, deck board, 0.108 m², nozzle). |
| 2.1 | Source table updated (stepped basket, inboard cone, 30° seam, deck board, one seat plane, 5 mm trim). No hole ring in production; no check-skirt. |
| 2.2 | New half-section of CAD V4 (schematic; points to `cad/renders/v4_section.png`). |
| 2.3 | Rewritten as **"The parts along the air path"**: 19 numbered parts from the inlet gap to the outlet seam, each with what it does and why it is shaped so. Fan-off and fire-mode paragraphs kept and updated. |
| 2.4 | External form as built (three bands, 30° seam, 20 mm hole frit, 5 mm trim band at r 157.4 to 162.4). |
| 2.5 | **New:** where the battery and electronics sit (head / neck flex / deck board) and why. |
| 3 | All CAD V4 as built: glass table (adds r 61.5, 76, 118); a 40-row stack-up table; fit checks; a per-pan food-room table; fresh-air and fume path area and speed tables at 3 / 3.65 / 4 / 6 L/s (room-air basis). |
| 4.1 | Part list with CAD V4 masses; new part 19 (deck board). Cost columns untouched (there are none in 4.1; 4.3 and 4.4 are yours). |
| 4.2 | Mass budget from CAD V4: 1,079.3 g; 1,069.4 g all-silicone; about 1,090 g with the deck board and thicker gaskets; 3.2 mm glass about 1,115 g. |
| 9.1 | Rewritten: (a) older CFD, what it still supports; (b) the failed D3-shape CFD, for the record; (c) the fix study, exterior (angle table, make-up air, head pocket) and interior (variant table, finer mesh, Low, hysteresis, criteria table), with the limits (axisymmetric, steady, still air, passive steam, low-Re jet in RANS, 25 °C make-up air, as modelled vs as built, coverage). |
| 9.2 | CFD table with present status (CFD-1 coupled runs running; CFD-2 met as ruled; CFD-3 met axisymmetric; CFD-7 covered by the interior model). |
| 9.3 | Tests split into Gate 0 / Rev A / Rev B and later, each with what is done, measured, the pass number and what follows a fail. **New: A6** fume on the glass, **A7** seam smoke test with a thermocouple in the inlet gap (switch-on, hot, after a hand or card), **A8** 15° and 30° seam inserts, **A9** 20-minute sear log, **A10** gas-hob test, **A11** hole-ring experiment, **A12** spare 1.5 mm-nozzle cap, **S5** taped seam sectors. S1 restated (`_d4_notes_electronics.md` item 16). A2 pass now 90 % clear within 1.28 s per litre (flushing ≥ 1.8 L/s, well-mixed). |
| 9.4 | Schedule re-done around the new tests; freeze criteria updated. |
| Issues | Open table (31, 39, 38, 30, 32, 3, 40, 37, 43, 11, 41, 33, 42, 12, 13, 34, 35, 44, 14 to 22, 24 to 27, 45, 36) and a closed table (1, 2, 4 to 10, 23, 28, 29 with how each closed). **New issues 30 to 45.** |

## 2. Part-number map, D3 → D4 (section 4.1)

Every D3 number survives and still names the same part; none is withdrawn or reused. Please carry this table into Appendix C (Changes from D3 to D4).

| No. | D3 | D4 | Change |
|---|---|---|---|
| 1 | Dome glass with frit | same | frit band at the hole 20 mm (r 46 to 66); 542 g |
| 2 | Stepped rim, 4 seats | same | one seat plane (10 in fin extended about 7 mm); 108 g |
| 2a | Trim band 0.3 × 18-20 mm, 45 g | Trim band 0.3 × 5 mm, 12 g | width per CAD V4 (Issue 35) |
| 3 | Hub | same | flange r 54, R3 rounds; 31 g |
| 4 | Clamp nut + posts + tab | same | 24 g |
| 5 | Glass gaskets G1, G2 | same | 9 g at 1.2 mm drawn (+2 to 6 g at 1.5 to 2 mm) |
| 6 | Basket cup Ø148 with band and tray | **Stepped basket**: drum, flange, perforated cone, drip dish, welded ledge ring | 61 g |
| 7 | Flame-trap sleeve in the band | Flame-trap sleeve **on the cone** | 5 g |
| 8 | Cartridge (Ø132 field, Ø140 frame) | Cartridge to CAD V4 (Ø138 / Ø146, nozzle lip + 12 ribs, flared mouth) | 84 g |
| 9 | Puck deck + skirt + bellmouth + hooks | **Lower drum**: deck, skirt to the bottom edge, bellmouth, seam lower lip + hooks | 38 g |
| 10 | Upper shell (skin, boss, struts, drop lip, reveal liners) | **Cap band**: top skin, R4 edge, seam upper lip, boss + 4 struts + seam liners (no drop lip) | 31 g |
| 11 | Head shell, neck, service top cap | same | 19 g |
| 12 | Halo light guide + floating cap | same | 4 g |
| 13 | Inlet guard + felt liners | same (felt 2.5 mm) | 10 g |
| 14 | Fan wheel + motor | same | 32 g |
| 15 | Cell pack | same | 50 g |
| 16 | PCBA (head) with "load switch in the fan supply" | **Head board PCBA** with the battery-rail switch and the fold-back ISET resistor | 9 g |
| 17 | Harness / FPC, NTC, thermostat, Hall, ... | Harness and **flex with the switched battery rail** (3 mm traces, soldered at the deck end), NTC, thermostat, magnet, ... | 11 g (Hall switch now on part 19) |
| 18 | Packaging | same | not in the lid |
| **19** | (none) | **Deck board PCBA (new)**: boost, inductor, driver, shunt + amplifier, Hall switch, 125 °C parts | not in CAD; about 3 to 5 g (est.) |

## 3. Terms I settled (please use the same words)

- **Fresh-air inlet** = the lower gap = the shadow gap at the drum foot. **Fresh air** = the room air coming in. "Make-up air" is used only where the decision record uses it, mostly for its temperature ("make-up air temperature", 0.1 defines it once).
- **Clean-air outlet** = the upper **seam** (not "reveal"). The air leaving it is the **exhaust**.
- **Air-wash nozzle** (the 2.0 mm gap at the cap lip, r 76) and **air-wash** (the wall jet on the glass). The slot upstream of it is the **air-wash slot**.
- **Drum** = the puck's Ø123 body; **power puck** = drum + neck + grip head (the part that twists off). Within the drum: **lower drum** (deck, skirt, bellmouth, seam lower lip) and **cap band** (top skin, R4 edge, seam upper lip). Write **basket drum** for the basket's Ø148 wall, never just "drum".
- **Deck board** (in the drum) and **head board** (in the grip head); **battery-rail switch** (not "load switch in the fan supply"); **flex** for the FPC through the neck.
- Basket parts: **flange** (solid, r 50 to 74), **perforated cone** (r 50 to 41, the only fume entry), **drip dish** (Ø82), **ledge ring**, **flame-trap sleeve**. No "band", "tray", "down-gap" or "U-turn" any more.
- Cartridge parts: **cap**, **nozzle lip** and **ribs**, **frame**, **pleat pack**, **flared chimney mouth**, **carbon honeycomb**; **dirty plenum** (under the pack) and **clean plenum** (over it).
- **Food room** (not "headroom"); **seat plane**.
- **Fume at the glass** = fume concentration at the glass as a fraction of the exhaust level. **Effective dome flushing** (L/s) and **effective replacement time** (s).
- **Escaped / captured pattern** for the two exterior flow states.
- **Comparison runs** = the fix-study interior runs on 25 °C make-up air; **coupled runs** = the final CFD on about 37 °C make-up air (`fix_final.md`, pending).
- Tags: [CAD V4], [CFD fix], [CFD old]; markers `[pending D4 model]` and `[pending D4 cost]`, each directly after a D3 value. For a generic mention I wrote "marked as pending" so the literal marker only ever follows a value.

## 4. Numbering you must reference

- **Section 0 renumbered:** D3 0.1 (what to do now) → **D4 0.4**; D3 0.2 (plain words) → **0.1**; D3 0.3 (what is decided) → **0.2**; D3 0.4 (headline estimates) → **0.3**. New **2.5**. 2.3 is now "The parts along the air path".
- **Tests:** existing IDs kept; new **A6 to A12** and **S5** (9.3).
- **Requirements:** new **R31** (head heat) and **R32** (hob types).
- **Issues:** closed 1, 2, 4 to 10, 23, 28, 29; new 30 to 45. Most relevant to you: 31 (pending numbers), 32 (flushing on the finer mesh), 34 ("room to fan inlet" wording), 35 (trim band 5 mm), 36 (CAD labels), 37 (guard to carbon 1.25 mm and the NTC bead), 39 (warm make-up air), 40 (125 °C deck-board parts), 42 (as modelled vs as built), 43 (pack feed), 44 (charge time), 45 (fresh-air-side drips into the pan).

## 5. Stale places in your sections (heading, quoted phrase, what it should become)

**4.3 Cost and price.** "That document now prices the D3 parts with their CAD v3 masses ... the load switch ... The section-10 basket, cartridge, nozzle and puck are not yet costed (Issue 28)." → D4 cost (or D3 cost with `[pending D4 cost]`); Issue 28 is closed; "load switch" → battery-rail switch plus the deck board.

**4.4 Prototype parts.**
- "SendCutSend 0.76 mm 304 Ø148 tray disc and an 11.5 mm perforated band under a plain 3 mm band" → a prototype of the stepped basket (drum, flange, cone, dish, ledge) to CAD V4.
- "cut Ø132 discs ... Pot each disc into a printed Ø140 ring" → Ø138 discs in a printed Ø146 ring (the "section-10 disc" sentence becomes the only one).
- "Never charge a cell that is below 2.5 V, above 43 °C, dented, …" → electronics notes item 2.
- "If the Pololu boost passes the cell voltage through when disabled ..." → still true for the prototype; check against `electronics.md` A9 / B2.4.
- Rev B SAFETY "the final-geometry CFD, where it short-circuits, puts the glass at 103 °C mean and 118 °C maximum inside" → fix-study glass 52 / 82.5 °C with 25 °C make-up air (coupled values pending); keep the 180 °C first run and 110 °C stop.
- "(3.2 mm only for comparison: with the trim band it breaks the mass limit)" → about 1,115 g: over the 1,100 g target, inside the 1,120 g limit (Issue 4 closing note).
- Add: the S1 heater (82 Ω 2 W), seam inserts, inlet-gap thermocouple, hole-ring drilling and tape, spare 1.5 mm cap.

**5.1 Fan.** "eye Ø52 with a stationary bellmouth (R6 lip, 2.5 mm overlap)" → R5 lip (CAD V4); "With 8 struts the spinning modes are ..." → 4 struts (recompute or state the D3 basis); "At 1,098 g this would break the 1,100 g limit" → 1,079 g against target 1,100 / limit 1,120; the operating-point table and the RFQ points are D3 values → `[pending D4 model]`.

**5.2 Filter cartridge.** "Side-entry perforated band, 11.5 mm tall (z −22.5 to −34) ... A plain 3 mm band above it and the cap skirt keep it away from the slot exit"; "**The U-turn.** The gas goes down the 3.6 mm gap round the frame"; "The flat tray with its 2 mm lip"; "Pleat field Ø132 in a Ø140 frame ... 0.110 m² gross, **0.099 m² net** ... CAD v3 models 990 cm²"; "× 0.099 m² = 1.5 to 3.0 g"; "G5 ... separates dome air from the down-gap" → the perforated cone, flange and dish (2.3 items 8 to 12); 0.121 m² gross / 0.108 m² net, CAD 1,082 cm²; life and media numbers pending.

**5.3.1 to 5.3.4 (electronics).** Apply `_d4_notes_electronics.md` items 3, 3a, 3b, 3c, 4, 5, 6, 7, 8, 9, 10, 10a, 11, 12, 13, 14 and the B-list Cell row ("Stays in the coolest place, the grip head (K09: never above 46 °C on electric)"). Also: "One Ø66 4-layer board in the grip head (in two halves beside the cell in CAD v3); an FPC through the neck to the puck (3 motor phases, Hall, exhaust NTC, thermostat loop)"; "then a **load switch** driven by the hardware interlock chain"; "8. Hall cartridge interlock on the same load switch"; precedence "(the load switch with its VBUS and Hall interlocks)"; "(firmware 0.3; Issue 29)" → 0.3 and 0.4, Issue 29 closed by lead 11.2. Lead's second-pass rulings: Issue 34 (switch at the head end) is **accepted**, so no "proposed".

**6. Budgets (all pending).** "All budgets come from `analysis/spec_v2/v3_spec_sizing.py`"; the 6.1 rows "Basket band (perforated, 40 %)", "Down-gap + U-turn into the dirty plenum", "Collector + clean-air outlet (K 1.2, 5 mm reveal)", the sensitivity rows "Dirty plenum 4.65 mm, as CAD v3 draws it", "Exhaust reveal 4.0 mm, as CAD v3 draws it (decision record: 5 mm)", "Slot exit 4.0 mm ... instead of 3.7 mm"; "(Issue 6)". My suggestion: keep the D3 table whole as "D3 budget" with the marker and say which elements D4 changes (nozzle added, about 9 Pa by lead 10.2 item 4, about 11 Pa in the fix study; down-gap and U-turn gone; cone, mesh and real holes new), instead of editing element values. 6.2 "8 leaning, unevenly spaced struts" → 4. 6.3: the "Final-geometry CFD, Medium 4 L/s" table, "Issue 1", "Issue 2", "35.6 °C: 90.6 % of the exhaust is drawn back in" → replace with the fix-study results (my 9.1) and keep the D3 design-intent table with markers; "The tray under the glass ... 177 °C in the short-circuited final-geometry CFD" → flange and dish 60 / 84 °C mean with 25 °C make-up air (coupled pending); gas paragraph → R32 / A10 wording. 6.4 "Charge | About 3.3 h at 1.0 A" → item 14a wording and lead 12.1 item 5 (d); runtime pending.

**7.1 to 7.7.** 7.3 "The basket's top band hooks onto the cap skirt (0.25 mm radial clearance [CAD v3])" → skirt r 73.2, basket drum inside r 73.65, G5 bead; add that the frame's lower edge seals on the ledge ring. 7.4 G5 row "Dome ↔ down-gap | Bypasses the band and flame trap" → G5 now closes the gap behind the frame above the ledge; suggest a new seal ID (G10, not G6, which D3 retired) for the frame-to-ledge seal: if both it and G5 leak, dome air bypasses the cone and mesh, not the filter. 7.5 drip path: "run down the outside of the basket's plain top band into the perforated band and drain inside the basket to the tray", "thrown out at the U-turn", "drips to the tray", "**Never into the pan.**" → Issue 45 (fresh-air-side drips leave the cap lip at r 76 outside the basket drum). 7.6 "[CAD v3]" ×3 → [CAD V4] (values unchanged: 1.15 mm, 17.4 / 19.3, USB-C at the back of the neck); add electronics notes 3c and 14. 7.7: fine.

**8. Cleaning and user flow.** "the glass can reach about 100 to 115 °C over a searing pan [CFD]" → keep a conservative "about 100 °C" as D3 value with the marker (115 °C was the failed geometry); "basket, tray and cartridge" → basket, flange and dish; **Charging** paragraph → items 14a (second part) and 15 ("about 3.5 h, longer straight after cooking"; waiting to charge); add the gas sentence (R32) to "Do not".

**10. Rejected alternatives.** "at 1,098 g it breaks the mass limit" (97 × 33 blower row) → 1,079 g + about 95 g = about 1,174 g, over the 1,120 g limit; "3.2 mm glass with the trim band | 1,134 g, over the 1,100 g limit" → about 1,115 g with the 5 mm band: inside the limit, over the target (keep it rejected on lead 9.8, but correct the reason); "the load switch used instead" → battery-rail switch. Consider adding rows: seam aimed 10 to 20° (captured pattern), outboard cone r 64 to 60 (glass not washed), 1.5 mm nozzle as baseline, hole ring in the glass, 4 mm-wide inboard cone (+11 Pa), flange 2 mm lower.

**11. Closed decisions.** Styling row "Renders against the 0.38 proportion rule" → 0.40 accepted (lead 11.1); Geometry row "rim r 126 to 165" → r about 124 to 166, one seat plane; Cartridge row "field Ø132 in a Ø140 frame ... about 0.10 m²" → Ø138 / Ø146, 0.108 m²; Mass row "4.2: 1,098 g [CAD v3] | CAD weigh-in; Issue 4" → 1,079 g [CAD V4]; Electronics row "load switch in the fan supply" → battery-rail switch, deck board; Temperatures row → electronics note 17 (cell step-up); "Airflow fix (lead 10 ...) | Header; 0.1; 9.2 to 9.4 ... Issue 28" → add lead 11 and 12, point to 0.2, 2.3, 9.1, Issues 32 and 39. "Still open" list: "Air-wash short circuit", "Exhaust drawn back into the fresh-air gap (about 91 %)", "Mass margin: 2 g", "Exhaust reveal 5 mm or 4 mm" are all closed; add Issues 30, 31, 32, 38, 39, 40, 41. 11.1 "CAD v3 still draws 1.2 mm; the thicker gaskets add 3 to 7 g (Issue 4)" → CAD V4 1.2 mm, +2 to 6 g; "1.09 mm nominal in CAD v3" → CAD V4; "3.2 mm with the trim band is 1,134 g" → about 1,115 g. Add the 12.2 item 9 tracked items (guard to carbon 1.25 mm; cone open area 12.67 cm²; seam 4.55 mm / 13.48 cm²) and 12.1 item 5 (c) (125 °C parts).

**Appendix A.** Rows on Issue 6 / 7 / "0.099 m² net" are D3 history; leave or move as you see fit.

**Appendix B.** "Inputs read for D3", "Sizing script: `v3_spec_sizing.py`", the method bullets (down-gap, dirty plenum 4.0 mm, 0.099 m², 5 mm reveal) and the "CAD update list (D3)" table (Ø140 / Ø132, 5 mm reveal, band, tray) → D4 inputs (my Basis list), `v4_spec_sizing.py` for geometry and masses and `v3_spec_sizing.py` kept only as the source of the pending D3 budgets, and a CAD V4 tracked-items list (gaskets 1.2 vs 1.5-2 mm, locking tab not drawn, guard to carbon 1.25 vs 3 mm, guard to blades 3.8 vs 4.5 mm, finger clearance 10.1-10.2 mm, the stale labels of Issue 36).

**Appendix C.** Write "Changes from D3 to D4" (the brief puts history there): what moved and why, the part map of section 2 above, and the key-numbers table D3 → D4. History I deliberately kept out of the body: the D3 band beside the slot, the 100 % short-circuit and 91 % recirculation (now only in 9.1 (b) and the closed issues), 1,098 g, 126 mm and the 0.38 rule, the 5 mm / 4 mm reveal, the Ø132 / Ø140 disc.

**Revision notes.** Add a D4 entry (date 23 Nov 2026).

## 6. Not finished, or for later

- **Pending numbers.** Neither `analysis/model/results/v2_fix.md` nor `analysis/cfd/fix/fix_final.md` existed when I finished. All pressure, noise, power, runtime, life, set-point and interior-temperature values in my sections are D3 values with markers (register). `interior_results.md` landed while I worked and is used (finer-mesh flushing, warm make-up estimate of 68 to 71 °C exhaust, nozzle cost about 11 Pa, cone at High 26 to 29 Pa est.).
- **Electronics estimates without markers.** R13, R14, R17, R31 and 0.1 quote `docs/electronics.md` B7 (head temperatures, head heat, charge times). They rest on the D3 power budget; `electronics.md` Issue 28 asks for B7 to be re-run from D4. I did not mark them (not in the brief's list); flag them in your last read if the model lands.
- **Section 4.4** (prototype parts with prices): I treated it as yours with 4.3. It has no masses.
- **Cross-document:** the build plan's T5 still uses the 2 L/s criterion (1.15 s per litre) and the D3 basket configurations; D4 9.3 uses 1.8 L/s (1.28 s per litre). That is the plan agent's file; I reported it to the lead.
