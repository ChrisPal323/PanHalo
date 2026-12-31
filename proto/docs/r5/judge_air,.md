# Judge's report: air, heat and safety

STATUS: complete.

**Lens:** does the air still do its job, does anything get too hot, and are the five safety points really solved?
**Checked by:** reading all five concepts and drawings, recomputing the areas from the drawing coordinates, one battery-heat model for all, one fire-stop model for all, and **new airflow simulations of the slots of A, B, C and D exactly as drawn**.
**Marks:** calc = my own calculation, sim = airflow simulation, est. = estimate, UNCONFIRMED = nobody has checked it. Nothing here is a measurement. Sizes in mm. "r" is the distance from the middle, "z" the height above the glass at the edge of its hole.

## 1. Result

| Rank | Concept | Score (0 to 10) | In one line |
|---|---|---|---|
| 1 | **D** | **8** | Coolest battery, vent right, fire stop without software, and the only lock that cannot be left half closed. Rests on two small cells in series and on a new filter material |
| 2 | **B** | **7** | Air nearly identical to r4, best vent, foil heat shield. Its swelling room is smaller than stated, and a cap that did not click falls out with the filter |
| 3 | **C** | **6.5** | Safest air (keeps r4's proven filter) and the best fire stop. But its battery is too warm: at Low it sits right at the 58 C where the fan stops itself |
| 4 | **A** | **5** | Air-wash works. The fire stop is too slow, the vent's upper lip is too short, and the battery is at the 58 C stop |
| 5 | **E** | **3** | The flat dome makes the air 14 K hotter, with a 123 C spot on a filter that softens at about 100 C. Vent aims at 15 degrees, where the outside study saw it flip into re-breathing |

**Which would work first time?** D is the most likely, B is close behind. No concept is ready as it stands: D needs section 6 built in first.

**The good news for every concept:** all four round-dome concepts throw away r4's metal nut, which also guided the air. All of them said "this needs a new flow run". I ran it. **The air-wash works without the nut** (section 2). That was the biggest open question of this redesign.

## 2. Airflow

### 2.1 New simulations: the slot without the nut

Same tool, mesh rules and conditions as r4's final runs (Medium, 4 L/s, 230 C pan, 12 in), started from still air. Only the ring and the slot were changed to each concept's drawing. E's column is E's own run, which I checked in its raw files.

| Medium, sim | limit | r4 | A | B | C | D | E |
|---|---|---|---|---|---|---|---|
| Fresh-air jet stays on the glass to r | 115 or more | 118 | 119 | 119 | 118 | 119 | 118 |
| Smoke at the glass (1 = exhaust), mean | 0.1 | 0.021 | 0.040 | 0.020 | 0.028 | 0.026 | 0.008 |
| Fresh air drawn straight into the filter, % | near 0 | 0.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.5 |
| Dew point under the glass, C | 60 | 57.9 | 56.4 | 57.7 | 57.4 | 57.4 | 45.1 |
| Glass, hottest, C | - | 86.5 | 85.7 | 86.2 | 85.9 | 85.9 | 93.6 |
| **Exhaust, C** | - | 68.4 | 70.6 | 68.4 | 69.0 | 68.9 | **82.5** |
| **Air into the filter, hottest spot, C** | about 100 (cloth softens) | 77 | 78 | 77 | 77 | 77 | **123** |
| Filter cap, hottest, C | - | 85.5 | 79.6 | 77.9 | 77.4 | 77.4 | **99.2** |
| Suction in the dome, mean, Pa | - | 24 | 32 | 24 | 28 | 27 | 24 |
| Weakest suction at any wall, Pa (it is in the slot) | 5 | 12.7 | 8.0 | 13.1 | 13.3 | 13.9 | 13.4 |
| Fan must pull, room to filter core, Pa | - | 89 | 98 | 85 | 93 | 92 | 109 |

The weakest speed is Low (3 L/s), so I ran that too, continuing from the Medium result as r4's study did:

| Low, sim | limit | r4 | A | B | C | D |
|---|---|---|---|---|---|---|
| Jet stays on the glass to r | 115 or more | 119 | 119 | 119 | 119 | 119 |
| Smoke at the glass, mean | 0.1 | 0.018 | 0.038 | 0.019 | 0.026 | 0.022 |
| Dew point under the glass, C | 65 at Low | 62.1 | 62.0 | 63.2 | 63.0 | 63.1 |
| Exhaust, C | - | 76.6 | 77.7 | 75.8 | 76.3 | 76.0 |
| Suction in the dome, mean, Pa | - | 14 | 18 | 14 | 16 | 15 |
| Weakest suction at any wall, Pa | 5 | 7.2 | **4.5** | 7.5 | 7.5 | 7.9 |

E did not run Low, High, a hotter pan or a leaky rim.

What this shows:
- **A to D: the nut is not needed**, at Medium and at Low. The jet reaches the same place and the glass stays far cleaner than the limit. The exhaust moves by at most about 2 K.
- **A is 9 Pa harder on the fan** and carries twice the smoke at the glass (still far below the limit). Most likely reason: its nozzle is drawn 1.79 wide, not 2.0. The 2.0 was measured straight up instead of square to the glass. Easy to correct. At Low its weakest suction is 4.5 Pa, just under the 5 Pa limit. That spot is on solid glass inside the fresh-air slot, not at the rim, so no smoke can escape there.
- **E really is hotter.** The flat dome presses the jet close to the food, so the lid takes 221 W out of the pan instead of 153. E found and reported this honestly. The dome air is drier, but everything behind it pays.
- **Not covered:** the ribs (the runs are round, without ribs), the outside air, High, the 260 C pan, the 10 in pan, and a leaky rim. In r4 a leaky rim (0.75 gap all round) killed the wash. The same must be expected here.

### 2.2 Areas measured on the drawings

Smallest opening square to the flow, ribs taken off (calc, `judge_air_checks.py`). cm2.

| Passage | keep (audit) | r4, same method | A | B | C | D | E |
|---|---|---|---|---|---|---|---|
| Drum foot | 19.5 | 18.5 | 18.5 | 17.5 | 18.5 | 18.1 | 18.9 |
| Under the drum floor | 17.7 | - | 22.8 | 25.3 | 17.5 | 21.7 | 17.6 |
| Ring down through the glass | 12.4 | 12.8 | 17.2 | 12.7 | 13.1 | **12.4** | 14.2 |
| Slot before the nozzle | 16.8 | 18.9 | 23.8 | 17.9 | 23.8 | 24.9 | 14.2 |
| Nozzle | 9.1 | 9.2 | **8.2** | 9.2 | 9.2 | 9.7 | 9.1 |
| Clean air over the filter, at the chimney | 14.4 | 13.6 | 11.9 | 21.7 | 12.3 | 12.7 | **9.1** |
| Exhaust vent | 13.0 | 14.0 | 13.8 | 14.2 | 14.0 | 12.7 | 17.0 |

- My method reads about 5 % low at the foot (18.5 where the audit says 19.5), so compare with the r4 column. By that measure nobody chokes the foot.
- **D has no reserve in the ring and 9 % less vent than r4.** It works, but nothing more may be put in there. Vent 24 to 20 vanes, or 4.2 instead of 3.9 wide, brings it back.
- A, C and D are 6 to 12 % tighter than r4 over the filter: 1 Pa or less extra (calc). E's narrow chimney (21 cm2 against 34) is part of its higher fan load.

### 2.3 Exhaust vent

The outside study asks for: aim 30 degrees up, 27 to 33 allowed, lips at least 6 long, sharp lower lip. At 15 degrees the air pattern can flip, and at 10 degrees the lid breathed in 84 % of its own exhaust.

| | lower lip | upper lip | length of upper lip | verdict |
|---|---|---|---|---|
| r4 | 30 | 30 | 6.5 | - |
| A | 30 | 30 | **2.9** | **fails: too short to aim the air.** Lips face each other over 0.6 (r4 4.1) |
| B | 30 | 30 | 6.4 | good; 36 vanes also look the finest |
| C | 30 | 30 | 6.5 | good, same as r4 |
| D | 30 | 30 | 6.5 | good. The 20 degree twist of its vanes was never simulated |
| E | 31 | **0 (flat)** | 5.5 | **fails: average aim about 15 degrees**, although the text says 30 |

Both faults can be corrected on the drawing.

## 3. Heat

### 3.1 Battery

One simple balance for all, tuned so that r4 comes out at the project's own 56 / 53 / 53 C. The fan stops itself at 58 C, the cells may be used up to 60 C. Good to about 2 to 3 K (est.).

| C, Low / Medium / High | normal | worn filter: electronics +30 %, exhaust +5 K, shield dirty |
|---|---|---|
| r4 | 56 / 53 / 53 | (57 / 55 / 53, project) |
| A, one cell, step-up on board (A's own figure: 57 / 55 / 57) | **58.5** / 56.5 / **58.1** | 62.7 / 60.9 / 63.1 |
| B, two cells, foil pad | 57.0 / 53.8 / 53.2 | 61.3 / 58.2 / 57.9 |
| C, one cell, step-up, metal top | **58.0** / 55.8 / **57.3** | 62.1 / 60.1 / 62.2 |
| **D, two cells, wide head on a slim neck** | **55.7 / 53.2 / 53.2** | **58.6 / 56.2 / 56.6** |
| E, cooling holes open (77 C exhaust at Medium) | 60.7 / 56.9 / 56.5 | - |
| E, cooling holes blocked | 63.4 / 59.4 / 58.3 | 66.7 / 62.8 / 62.0 |

- **Low speed is the hard case for all**, because less room air is mixed in. The rule "go one speed up when the battery passes 52 to 55 C" must stay in the software.
- **D wins for three reasons:** no step-up converter (0.55 W instead of about 1 W), a wide head that sheds heat, and a slim neck that brings little heat up. If D also takes B's foil pad, it gains a little more.
- **A and C keep the step-up converter in the head and end at the stop limit.** Both name the way out themselves: C two cells in series, A a motor that runs straight from the battery.

### 3.2 The two flat cells of B and D

From the maker's sheet ([Jauch LP523450JU](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5702/LP523450JU%20251555.pdf)):
- **5.4 thick when new, 5.8 at most after use.** B counted 5.2. So B's room to swell is 0.9 when new and 0.5 when old, not 1.1. D counted correctly.
- **Maximum current 1.0 A, also for short peaks.** High takes about 1.0 A, more when the battery is nearly empty (calc: 7.2 W / 6.4 V = 1.1 A). High therefore overloads this cell. **Choose a cell rated for 2 A.** E's ready-made pack is of that kind (size UNCONFIRMED).
- **In series only as matched cells from one batch, less than 5 K apart, with balancing.** Two loose cells, each with its own protection board, is not what the maker describes. **Buy one ready-made two-cell pack.**

### 3.3 Plastic near heat

- **A to D:** the printed cap that now holds everything runs at 78 to 80 C (102 C in r4's hottest pan case). Nylon carries that, but it slowly sags under load. On a 1.6 thick cap the outer edge can drop about 0.3 to 1 over time from the basket and filter alone (3 N, calc, skirt not counted, so pessimistic).
- In **B, C and D** the glass rests on the nozzle ribs. If the cap sags, the clamp gets loose but the nozzle stays 2.0. In **A and E** the clamp sits near the hole. That keeps the clamp tight, but a sagging edge opens the nozzle. Both ways are workable. A thicker cap (2.0 to 2.4) or short ribs under it solves it.
- **E:** cap 99 C, dish 134 C, filter spot 123 C, all in normal use. A polyester filter does not survive that. This is a killer unless a heat-proof filter is found.
- **In a fire, all five lose the cap.** Nylon melts at about 180 C, and then filter and basket fall into the pan. r4 had aluminium there. The product's cap needs a self-extinguishing, food-safe plastic without glass fibre (PPSU). A, B and E say so; C and D still allow PBT. This makes a fast fan stop even more important.

## 4. The five safety points: solved or only named?

| | A | B | C | D | E |
|---|---|---|---|---|---|
| **1. Fast fan stop in a fire** | **named** | solved | **solved best** | solved | solved, doubled |
| **2. Handle** (gap / overhang) | 12 / 19 | 13 / 14 | 12 / 14 | 12.6, scoops 19.6 / 25 | 13.2 / 13.5 |
| **3. Twisting a stuck lid** | solved | solved, but no warning if not clicked | solved | **solved best** | solved |
| **4. Room to swell** | 1.6 (15 %) | 0.9, later 0.5 | 1.3 (15 %) | 1.2, later 0.8 | 1.7 (16 %), pack size UNCONFIRMED |
| **5. Sliding off** | soft fins | steps of 2 | ridges of 2 | slanted steps of 1.2 | steps of 2 |

**Point 1, seconds until the fan is off** (calc; the filter itself delays the hot gas by about 9 s, concept A's estimate):

| gas in the exhaust | A: bimetal switch | B, C: glass bead, 110 C | D: bead, 120 C | E: bead; second stop |
|---|---|---|---|---|
| 160 C | 31 | 9 | 11 | 9; 35 |
| 200 C | 22 | 6 to 7 | 8 | 6; 24 |
| 300 C | 14 | 4 | 5 | 4; 15 |

- With the fan on at Medium, a pan fire gets air for about 14 kW. With the fan off it gets about 0.7 kW [audit]. So these seconds count.
- **The 3 s goal is not met by anyone** when the filter's delay is counted. A bead **before** the filter would be faster but sits in grease. Software that reacts to a fast rise (B, D, E) gains some seconds.
- **A** trusts a slow switch and a watch on the motor current that nobody has tested. A bead costs about USD 0.30 (est.) and fixes it.
- **C** has the cleanest circuit: the bead feeds a separate small chip, it stays off after a trip, and a broken wire counts as a fire.
- **D must set its trip at 110 C, not "110 to 130".** The worst normal exhaust is 84 C, so there is room.
- **All need the founder's yes:** temperature sensing was struck on 28 November. One bead has to come back.
- **One flame screen instead of two:** A and E rely on a single layer of 1.0 holes. B, C and D keep a mesh behind the plate. Keep the mesh.

**Point 3:** in all five the lock can only be reached from inside, with basket and filter out. **Only D checks itself:** the filter will not go in unless the cap is fully home. In B a cap that did not click falls out later, and with it the glass comes loose.

**Point 5, the hidden risk.** A step that stops sliding also lifts the lid when it lands on the pan's edge. One side then opens by up to 2.0 (B, C, E) or 1.2 (D), on average about half of that. That is as bad as the leaky rim that kills the air-wash in r4 (0.75 all round). A's thin fins fold away and avoid this. Before it touches a step, the lid can shift by (calc, pan edge 3 wide):

| | 10 in | 11 in | 12 in | 12.5 in |
|---|---|---|---|---|
| B | 2.0 | 2.0 | 2.0 | 1.5 |
| C | 0.5 | 0.5 | 0.5 | 0 |
| D | 0.5 | 3.0 | 3.0 | 2.2 |
| E | 3.5 | 3.0 | 3.0 | 2.5 |

Real pans differ by a few mm, so **every concept needs the same test: four real pans, a smoke source, lid pushed off centre.** The rim decides whether the lid works on every pan, and no supplier has confirmed a one-piece rim.

## 5. Concept by concept

**A, score 5.** *For it:* the tube goes through the glass and the cap is the nut, which is the simplest joint of all. Widest ring. Folding fins are the kindest to the seal. Known one-cell pack. *Against it:* slow fire stop, short vent lip, nozzle 1.79, only one flame screen, bare floor over the hot neck, battery at the stop limit. *Killer:* none by itself. The fire stop would be one if it stayed as it is.

**B, score 7.** *For it:* the simulated air is the closest to r4 in every number. Best vent. Foil pad shields the battery and holds it. *Against it:* swelling room overstated, High overloads the cells, no warning when the cap is not locked. 41 % of the air must turn through a narrow place under the filter (7.2 cm2, calc), which nobody has simulated. *Killer:* none, but the unlocked cap must be solved.

**C, score 6.5.** *For it:* keeps the 878 cm2 filter and carbon that all r4 simulations used, so the pressure numbers are the most trustworthy. Best fire circuit. Drawing and numbers come from one file. *Against it:* battery at the stop limit at Low. It would switch itself off on a warm day. *Killer:* the battery heat, until it gets two cells in series.

**D, score 8.** *For it:* coolest battery, best handle, filter posts that check the lock, hardware fire stop, correct swelling numbers. *Against it:* zero reserve in the ring, vent 9 % small, High overloads the chosen cell, filter pressure only from a maker's sheet, charged filter cloth loses effect with cooking oil. *Killer:* none found.

**E, score 3.** *For it:* the only concept that ran real simulations and reported bad news openly. Two independent fire stops. Driest glass. *Against it:* 82.5 C exhaust, 123 C filter spot, battery only acceptable while 28 small holes stay open, vent aim wrong, only 6 of room above the food in a full pan. The nearby 48.5 high dome fails and one run at 52 high fails, so a dome bought from a catalogue is a gamble. *Killer:* filter temperature.

## 6. What I would build: D, with these changes

1. **Battery:** one ready-made two-cell pack rated 2 A (from E), on a foil-faced soft pad (from B).
2. **Fire stop:** C's circuit (separate chip, stays off, broken wire = fire), trip at 110 C, plus the fast-rise rule in software.
3. **Vent:** D's lips, 4.2 wide, straight vanes like B's. No untested 20 degree twist.
4. **Filter:** design the frame so that r4's pleats (C) also fit. The space is nearly the same: 9.7 high and r 67 in D, 9.8 high and r 68.9 in C. Then a poor new filter does not stop the project.
5. **Rim:** test D's 1.2 slanted steps against A's folding fins on four pans before paying for a mould.
6. **Cap:** 2.0 or thicker, PPSU in the product.
7. **Keep** the flame mesh and the rule that Low steps up when the battery gets warm.

## 7. What was checked, and what stays open

- **Checked:** areas, vent angles, battery heat, fire delay and rim shift (`judge_air_checks.py`); slots of A to D in the airflow tool (geometry changes in `judge_air_slots.diff`, results in `judge_air_flow_results.json`); E's raw run files; the cell maker's sheet.
- **The outside air was not simulated.** B, C and D keep r4's vent and foot, so its result should carry over (est.). B's wider neck (66 instead of 56) and D's twisted vanes are new.
- **UNCONFIRMED for all:** the one-piece rim, the filter pressure of the new materials (A 38, B 22, D 33 Pa, against 59 in r4), the bead's real speed, the sag of the cap, a real pan fire.
- **Order of tests:** (1) rim on four pans, (2) dummy battery and heaters in the printed head for 90 minutes at Low, (3) hair-dryer test of the fire stop, (4) filter pressure, (5) smoke test of the glass wash.
