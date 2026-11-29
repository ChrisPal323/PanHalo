### 1d. The nozzle

**The gap.** Crest 2.00 below the 3.0 mm glass (vertical; 1.79 square to the glass, counted the same way in CAD V4). With the ring seated on other inner spheres: 2.000 (4.0 and 4.2 mm), 1.999 (C +2), 2.032 (C -2), 2.020 (4.2 mm and C -2). The document's 2.00 +0.08 / -0.05 is right, **provided the ribs reach the glass**.

**Where the ring stands against the cap.**

| | Mine | Document |
|---|---|---|
| Pad space at the document's nominal (ring bottom -19.2, pocket floor -21.2) | 2.0: pads squeezed 1.0 | 1.0 |
| **Locked:** the pins sit in the dip, 0.3 lower than the floor | Pads squeezed **0.7**; the ring stands 0.3 above its nominal place on the cap | not counted |
| Ring's travel upward before its snap bead meets the end of the relief | Bead top z -18.70, end of the relief z -18.30: **0.40 mm** | "1.1" (that is the length of the land above the relief, 1.115) |
| **Travel upward left when locked** | **0.10 mm** | - |
| Travel downward when locked | 1.3 mm to solid pads | 0.85 |

**The float the ring needs.**

| Contribution | Document (±) | Mine: worst | Mine: in the root-sum-square |
|---|---|---|---|
| G2 sheet and its squeeze | 0.10 | 0.10 | 0.10 |
| G2 uneven by 0.03 round the nut (seen at r 74: × 74 / 54) | - | 0.04 | 0.04 |
| Nut: seat to the three slot floors, ±0.05 each | 0.05 | **0.12** | 0.09 |
| Three pin (or ear) heights, ±0.05 each | 0.05 | **0.12** | 0.09 |
| Cap: pocket floor | 0.05 | 0.05 | 0.05 |
| Ring: bottom and bead to rib tips | 0.05 | 0.05 | 0.05 |
| Pad diameter | 0.10 | (changes the force, not the position) | |
| Dome form (C ±2) | 0.167 | 0.172 | 0.172 |
| Thickness 4.2 | 0.069 | 0.069 | 0.069 |
| Waviness of the glass | 0.15 | 0.15 | 0.15 |
| **Sideways play** of the chimney in the well (up to 0.275) and of the ring on its land (0.10): the ring must tilt 0.14° to stay on the sphere | - | **0.18** | 0.09 |
| **Total** | **0.79 / 0.29** | **1.05** | **0.31** |

Why the two pin rows are larger: the cap stands on three points at r 35.9 and the ribs are at r 74. An error of ±d on each of three supports shows as 2.4 d at the rim in the worst case and 1.8 d statistically.

**The bought sheet is wider in tolerance than the first row assumes [R9].** The 0.8 mm sheet for G2 is ±0.18 (McMaster) or 0 / +0.41 (Zoro), not ±0.08. The need then grows to 1.15 mm at the worst (0.36 statistically) or 1.36 mm (0.51). Measure the sheet before cutting: its error is one number for the whole gasket and can be taken out by choosing the sheet.

**Result (finding A-03).** Locked, the ring can rise 0.10 mm; it needs 0.31 mm statistically and 1.05 mm at the worst. In most builds the ring will hang on its snap bead and the ribs will not touch the glass. The nozzle is then wider than 2.0 mm by the shortfall, up to 1.0 mm, and unevenly round the lid. This is the gap that the air path is most sensitive to.

**The pads, from the tube's own section (3 × 2 mm between the pocket floor and the ring; six pieces of 8 mm).**

| Squeeze | Model, N per mm of tube per MPa | 50 / 60 / 70 Shore A, six pads | Document (thin ring × 1.3, E 4.5) |
|---|---|---|---|
| 0.37 (locked, low by the statistical stack) | 0.036 | 1.4 / 2.1 / 3.2 N | 3.7 N |
| **0.70 (locked, nominal)** | 0.063 | 2.5 / **3.6** / 5.6 N | 7.0 N |
| 1.00 (the document's nominal) | 0.091 | 3.6 / 5.2 / 8.0 N | 10.1 N |
| 1.30 | 0.133 flat, **0.229 in the 3.6 wide pocket** | | 13 N |
| 1.80 | 0.288 flat, **0.712 in the pocket** | 28 / 41 / 63 N in the pocket | 18 N |

- The preload is about half the document's: 3.6 N at 60 Shore A when locked instead of 10 N. Still 50 times the ring's weight (0.07 N).
- A 3 mm tube squeezed 1.3 mm is 3.8 mm wide, and 4.1 mm at 1.8: wider than the 3.6 mm pocket. From 1.2 mm of squeeze the pocket's walls pinch the pad and the force doubles to trebles. Make the pockets 4.4 wide.
- Free ends make an 8 mm piece 5 to 10 % softer than this (est.).

**Leak past the ring's bore (est.).** The slot is at about 16 Pa above the dome at Medium. The path is the gap between the bore (Ø137.8) and the land (Ø137.6), 1.1 mm long, then out under the ring.

| Ring | Gap per side | Leak | Share of the fresh air that misses the nozzle |
|---|---|---|---|
| PEEK or acetal, cold, as drawn | 0.10 | 0.03 L/s | 0.7 % |
| PEEK at 100 C (induction) | 0.23 | 0.23 L/s | 6 % |
| PEEK at 138 C (gas) | 0.29 | 0.37 L/s | 9 % |
| **Acetal at 100 C** | 0.58 | 1.0 L/s | **25 %** |
| Acetal at 61 C (the ring on induction, gas study) | 0.34 | 0.49 L/s | 13 % |
| PEEK at 160 C (the ring on a medium gas flame, gas study) | 0.33 | 0.45 L/s | 11 % |

The plastic ring grows off the aluminium land when hot: a second outlet under the lip (finding A-13). Since the draft of this check the facts have moved: JLCCNC machines no PEEK [R9], the gas study puts the ring at 61 C on induction and 160 C on a medium gas flame, and brief 10.9 replaces the six pads by one full ring of the 3 × 2 tube, which closes this gap whatever the plastic. With that seal the leak rows above no longer apply; without it even an acetal ring on induction loses 13 %.

**Can the ring cock or jam?** No. On its land it is a washer on a spigot: guided length 1.1 mm on Ø137.7 (length to diameter 0.008). Such a ring can only bind by tilting if its clearance on the diameter is under L² / 2D = 0.005 mm; it has 0.14 to 0.20. Heat only opens the fit (PEEK: 0.46 at 100 C). Cold closes it: PEEK still has 0.07 at -20 C; **acetal grips the land below about 3 C** (-0.04 at 0 C). The snap bead (0.20 of interference at 20 C) no longer holds a PEEK ring above about 82 C or an acetal ring above about 37 C: a warm ring lifts off the cap freely when the cartridge is out (harmless, but the bead is not a hot retainer).

**Sizes for an acetal ring (brief 10.9 asks for them; computed, est.).** Acetal grows off the aluminium land by 0.012 mm of diameter per kelvin (expansion 110 × 10⁻⁶ per K from memory, UNCONFIRMED for the grade JLC will use).

| | As drawn (both plastics) | Proposed for acetal |
|---|---|---|
| Bore clearance on the diameter at 20 C | 0.20 | **0.30** (bore Ø138.00 on the land Ø137.70) |
| Free on the land down to | +3 C | -5 C |
| Clearance at 61 C / 100 C | 0.69 / 1.15 | 0.79 / 1.25 (closed by the tube ring) |
| Bead interference on the diameter at 20 C | 0.20 | **0.90** (0.45 per side) |
| Bead still over the land's edge at 61 C / 80 C | no / no | 0.41 / 0.19 mm |
| Bead lets go at | 37 C | 96 C (acetal's own limit is about 100 C) |
| Strain to snap it on | 0.15 % | 0.65 % (acetal takes several per cent) |

The larger clearance does not spoil the nozzle: the ring is centred by its ribs on the sphere, not by its bore, and a ring that shifts on a sphere keeps its lip parallel to the glass.

**Thin places** in the cap and the ring: see finding A-07.
