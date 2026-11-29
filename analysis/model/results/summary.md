### Headline numbers (generated)

1. **Brief default cartridge is the bottleneck.** The system needs 199 / 320 / 486 Pa at 3 / 5 / 7.5 L/s (clean, cooking state); the cartridge (E11 media + pleat channels + in-media carbon) is 282 Pa of the 320 Pa at 5 L/s (88 %). With a loaded filter (media dP x 2) the 5 L/s point needs about 197 Pa more.
2. **No selectable fan (catalog part or design target) reaches the normal mode on the brief default without stalling.** Selected fan: the 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00) (envelope 97 x 94 x 33 mm) gives 5.0 L/s at 4485 rpm, 10.6 W, 65 dBA at 1 m (bare), left of its stall knee. It is also the best off-the-shelf part.
3. **Variant B (larger cartridge, low-loss passages) needs 88 / 154 / 256 Pa.** With the custom 80 mm backward-curved wheel (K04 design target): low 3.0 L/s at 3731 rpm, 1.4 W, 42 dBA; normal 5.0 L/s at 5024 rpm, 3.4 W, 49 dBA (band 39-57); boost 7.0 L/s (max, target 7.5) at 6300 rpm, 6.9 W, 54 dBA. All dBA are bare-fan levels at 1 m; an installed, treated unit is estimated about 6 dB lower (K04), i.e. about 43 dBA at normal.
4. **Off-the-shelf blowers on Variant B:** the 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00) reaches 5.0 L/s at normal with 4.6 W and 53 dBA (wire-to-air efficiency 19 %; operating left of its stall knee: no).
5. **Dome under-pressure and make-up split (scheme T):** 3.5 / 9.4 / 20.7 Pa at 3 / 5 / 7.5 L/s with 68 % of the make-up air through the air-wash slot (slot exit 2.1 m/s at 5 L/s). Stack head to overcome: 0.08-0.22 Pa. Scheme R needs 15.4 Pa at 5 L/s.
6. **Temperatures over an empty 230 C pan (electric/induction):** gas at the filter 75 / 61 / 53 C, mean glass 93 / 86 / 80 C at 3 / 5 / 7.5 L/s (rim-only make-up: 98 C glass at 5 L/s). Fan off: dome gas 148 C, tray 155 C. With 90 C make-up air (gas hob) the filter sees about 107 C.
7. **Moisture at 0.3 g/s evaporation:** dew point 53 / 45 / 39 C and RH at the filter 38 / 45 / 49 % at 3 / 5 / 7.5 L/s - no steady-state condensation in the filter; at 1 g/s the filter reaches 94 % RH at 7.5 L/s and the exhaust fogs.
8. **Runtime, one 18650 3000 mAh, Variant B:** 320 / 134 / 67 min = 27 / 11 / 6 twelve-minute cooks in low / normal / boost (fresh cell).
9. **V1 (assumed losses, bench):** 2.3-3.3 L/s at 87-98 Pa, i.e. 72-81 % of the blower's shut-off pressure at full speed, with 5-10 m/s jets in the 16 make-up holes.

Fan data are recalled catalog ratings (research/K04), partly corrected to web-checked datasheet values (research/P01), and a design target; filter-media data are representative values; none of the numbers above is a measurement.

### Brief default - operating points

Cartridge: E11 (>=95 % MPPS) glass, 92 mm disc, 20 x 3.0 mm pleats, media area 699 cm2, carbon mode `combi` (14 g carbon).  

**Selected fan: 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00)** (`delta_bfb1012vh`; Datasheet values via research/P01 [WEB: DigiKey BFB1012VH-AF00, manualsonline]: 4,500 rpm, 37.97 CFM, 1.952 inH2O (49.58 mmH2O = 486 Pa), 1.50 A at 12 V (18 W), 60 dBA. Replaces K04's fan-law extrapolation (4,200 rpm, 257 Pa, 17 W, 54.5 dBA). Curve = K04 forward-curved shape on these end points.). Reaches the normal mode: **NO**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 3541 | 199 | 4.8 | 15 % | 75 | 93 | 53 | 38 % | 60 (50-69) | 66 (56-75) | 53 | 97 | 8.1 |
| normal | 5.0 | 5.0 | 5.8 | 4485 | 320 | 10.6 | 17 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 44 | 3.7 |
| boost | 7.5 | 5.0 (max) | 5.8 | 4500 | 322 | 10.7 | 18 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 43 | 3.6 |

**Best off-the-shelf fan: 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00)** (`delta_bfb1012vh`; Datasheet values via research/P01 [WEB: DigiKey BFB1012VH-AF00, manualsonline]: 4,500 rpm, 37.97 CFM, 1.952 inH2O (49.58 mmH2O = 486 Pa), 1.50 A at 12 V (18 W), 60 dBA. Replaces K04's fan-law extrapolation (4,200 rpm, 257 Pa, 17 W, 54.5 dBA). Curve = K04 forward-curved shape on these end points.). Reaches the normal mode: **NO**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 3541 | 199 | 4.8 | 15 % | 75 | 93 | 53 | 38 % | 60 (50-69) | 66 (56-75) | 53 | 97 | 8.1 |
| normal | 5.0 | 5.0 | 5.8 | 4485 | 320 | 10.6 | 17 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 44 | 3.7 |
| boost | 7.5 | 5.0 (max) | 5.8 | 4500 | 322 | 10.7 | 18 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 43 | 3.6 |

### Variant B - operating points

Cartridge: E11 (>=95 % MPPS) glass, 110 mm disc, 30 x 2.5 mm pleats, media area 1836 cm2, carbon mode `bed` (33 g carbon).  

**Selected fan: Custom 80 mm backward-curved wheel (K04 design target)** (`custom_bc80_target`; K04 row 12: DESIGN TARGET, NOT DATA. P_rated back-calculated so that the model gives K04's 2.9 W at 5 L/s / 150 Pa; noise = middle of K04's 45-48 dBA bare estimate at 4500 rpm). Reaches the normal mode: **yes**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 3731 | 88 | 1.4 | 24 % | 75 | 93 | 53 | 38 % | 42 (33-51) | 48 (39-57) | 46 | 320 | 26.7 |
| normal | 5.0 | 5.0 | 5.8 | 5024 | 154 | 3.4 | 26 % | 61 | 86 | 45 | 45 % | 49 (39-57) | 55 (45-63) | 52 | 134 | 11.2 |
| boost | 7.5 | 7.0 (max) | 7.8 | 6300 | 234 | 6.9 | 26 % | 54 | 81 | 40 | 49 % | 54 (43-63) | 60 (49-69) | 57 | 67 | 5.6 |

**Best off-the-shelf fan: 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00)** (`delta_bfb1012vh`; Datasheet values via research/P01 [WEB: DigiKey BFB1012VH-AF00, manualsonline]: 4,500 rpm, 37.97 CFM, 1.952 inH2O (49.58 mmH2O = 486 Pa), 1.50 A at 12 V (18 W), 60 dBA. Replaces K04's fan-law extrapolation (4,200 rpm, 257 Pa, 17 W, 54.5 dBA). Curve = K04 forward-curved shape on these end points.). Reaches the normal mode: **yes**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 2480 | 88 | 1.9 | 17 % | 75 | 93 | 53 | 38 % | 47 (35-58) | 53 (41-64) | 46 | 239 | 19.9 |
| normal | 5.0 | 5.0 | 5.8 | 3300 | 153 | 4.6 | 19 % | 61 | 86 | 45 | 45 % | 53 (43-63) | 59 (49-69) | 52 | 100 | 8.4 |
| boost | 7.5 | 7.5 | 8.4 | 4313 | 252 | 10.8 | 20 % | 53 | 80 | 39 | 49 % | 59 (50-67) | 65 (56-73) | 58 | 43 | 3.6 |

### All fan candidates (clean filter, cooking state)

Flow reached at each mode (L/s), speed, electrical power and bare-fan noise at 1 m. `max` = fan at its maximum speed; `st` = operating left of the stall knee.

| fan | Brief default: low / normal / boost | Variant B: low / normal / boost |
|---|---|---|
| V1 blower (founder): 12 V 0.25 A, 3300 rpm | 0.7 max @ 3300 rpm, 1.2 W, 53 dBA st<br>0.7 max @ 3300 rpm, 1.2 W, 53 dBA st<br>0.7 max @ 3300 rpm, 1.2 W, 53 dBA st | 2.4 max @ 3300 rpm, 1.7 W, 48 dBA<br>2.4 max @ 3300 rpm, 1.7 W, 48 dBA<br>2.4 max @ 3300 rpm, 1.7 W, 48 dBA |
| 50 x 15 mm scroll blower (Delta BFB0512HH class) | 0.8 max @ 6000 rpm, 1.9 W, 45 dBA<br>0.8 max @ 6000 rpm, 1.9 W, 45 dBA<br>0.8 max @ 6000 rpm, 1.9 W, 45 dBA | 1.3 max @ 6000 rpm, 2.4 W, 45 dBA<br>1.3 max @ 6000 rpm, 2.4 W, 45 dBA<br>1.3 max @ 6000 rpm, 2.4 W, 45 dBA |
| 60 x 25/28 mm scroll blower (class-typical) | 1.0 max @ 4800 rpm, 1.5 W, 44 dBA<br>1.0 max @ 4800 rpm, 1.5 W, 44 dBA<br>1.0 max @ 4800 rpm, 1.5 W, 44 dBA | 2.0 max @ 4800 rpm, 1.9 W, 44 dBA<br>2.0 max @ 4800 rpm, 1.9 W, 44 dBA<br>2.0 max @ 4800 rpm, 1.9 W, 44 dBA |
| 75 x 30 mm scroll blower, H grade (Delta BFB0712H) | 1.0 max @ 3400 rpm, 2.0 W, 49 dBA st<br>1.0 max @ 3400 rpm, 2.0 W, 49 dBA st<br>1.0 max @ 3400 rpm, 2.0 W, 49 dBA st | 2.4 max @ 3400 rpm, 2.7 W, 44 dBA<br>2.4 max @ 3400 rpm, 2.7 W, 44 dBA<br>2.4 max @ 3400 rpm, 2.7 W, 44 dBA |
| 75 x 30 mm scroll blower, HH grade (Delta BFB0712HH-AF00) | 1.9 max @ 4400 rpm, 4.5 W, 51 dBA<br>1.9 max @ 4400 rpm, 4.5 W, 51 dBA<br>1.9 max @ 4400 rpm, 4.5 W, 51 dBA | 3.0 @ 3967 rpm, 4.0 W, 49 dBA<br>3.6 max @ 4400 rpm, 5.6 W, 51 dBA<br>3.6 max @ 4400 rpm, 5.6 W, 51 dBA |
| 75 x 30 mm scroll blower, Same Sky CBM-7530BF-160-540-22 (PWM) | 3.0 @ 5648 rpm, 5.8 W, 57 dBA<br>3.4 max @ 6000 rpm, 7.1 W, 58 dBA<br>3.4 max @ 6000 rpm, 7.1 W, 58 dBA | 3.0 @ 4190 rpm, 2.7 W, 50 dBA<br>5.0 @ 5812 rpm, 7.5 W, 57 dBA<br>5.2 max @ 6000 rpm, 8.3 W, 58 dBA |
| 97 x 33 mm scroll blower, H grade (Delta BFB1012H) | 1.7 max @ 3600 rpm, 5.0 W, 56 dBA st<br>1.7 max @ 3600 rpm, 5.0 W, 56 dBA st<br>1.7 max @ 3600 rpm, 5.0 W, 56 dBA st | 3.0 @ 3053 rpm, 3.7 W, 52 dBA st<br>4.1 max @ 3600 rpm, 6.3 W, 56 dBA st<br>4.1 max @ 3600 rpm, 6.3 W, 56 dBA st |
| 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00) | 3.0 @ 3541 rpm, 4.8 W, 60 dBA st<br>5.0 @ 4485 rpm, 10.6 W, 65 dBA st<br>5.0 max @ 4500 rpm, 10.7 W, 65 dBA st | 3.0 @ 2480 rpm, 1.9 W, 47 dBA<br>5.0 @ 3300 rpm, 4.6 W, 53 dBA<br>7.5 @ 4313 rpm, 10.8 W, 59 dBA |
| 97 x 33 mm scroll blower, K04 'EH' extrapolation (not a confirmed part) | 3.0 @ 4437 rpm, 10.2 W, 61 dBA st<br>4.1 max @ 5100 rpm, 16.4 W, 64 dBA st<br>4.1 max @ 5100 rpm, 16.4 W, 64 dBA st | 3.0 @ 3053 rpm, 3.6 W, 52 dBA st<br>5.0 @ 4019 rpm, 8.9 W, 58 dBA st<br>7.3 max @ 5100 rpm, 19.1 W, 59 dBA |
| 120 x 32 mm scroll blower (Delta BFB1212H class) | 2.8 max @ 2900 rpm, 6.9 W, 57 dBA st<br>2.8 max @ 2900 rpm, 6.9 W, 57 dBA st<br>2.8 max @ 2900 rpm, 6.9 W, 57 dBA st | 3.0 @ 2048 rpm, 2.7 W, 49 dBA st<br>5.0 @ 2673 rpm, 6.4 W, 55 dBA st<br>5.8 max @ 2900 rpm, 8.3 W, 57 dBA st |
| 100 x 25 mm backward-curved plug fan (off-the-shelf class) | 1.4 max @ 3000 rpm, 2.1 W, 51 dBA st<br>1.4 max @ 3000 rpm, 2.1 W, 51 dBA st<br>1.4 max @ 3000 rpm, 2.1 W, 51 dBA st | 3.0 @ 2601 rpm, 1.9 W, 47 dBA st<br>4.0 max @ 3000 rpm, 3.0 W, 51 dBA st<br>4.0 max @ 3000 rpm, 3.0 W, 51 dBA st |
| Custom 80 mm backward-curved wheel (K04 design target) | 3.0 @ 5302 rpm, 3.3 W, 50 dBA<br>4.4 max @ 6300 rpm, 5.9 W, 54 dBA<br>4.4 max @ 6300 rpm, 5.9 W, 54 dBA | 3.0 @ 3731 rpm, 1.4 W, 42 dBA<br>5.0 @ 5024 rpm, 3.4 W, 49 dBA<br>7.0 max @ 6300 rpm, 6.9 W, 54 dBA |
| Custom 80 mm backward-curved wheel (V2 spec target curve) | 3.0 @ 5452 rpm, 3.2 W, 50 dBA<br>5.0 @ 6932 rpm, 7.2 W, 55 dBA<br>5.6 max @ 7400 rpm, 8.9 W, 57 dBA | 3.0 @ 3859 rpm, 1.3 W, 42 dBA<br>5.0 @ 5216 rpm, 3.4 W, 49 dBA<br>7.5 @ 6881 rpm, 8.1 W, 55 dBA |
| 75 x 30 mm scroll blower, Same Sky CBM-7530BF-150-493-22 (PWM) | 2.2 max @ 5000 rpm, 4.4 W, 59 dBA st<br>2.2 max @ 5000 rpm, 4.4 W, 59 dBA st<br>2.2 max @ 5000 rpm, 4.4 W, 59 dBA st | 3.0 @ 4213 rpm, 3.2 W, 50 dBA<br>4.0 max @ 5000 rpm, 5.5 W, 54 dBA<br>4.0 max @ 5000 rpm, 5.5 W, 54 dBA |
| 97 x 33 mm scroll blower, Delta BFB1012L | 0.8 max @ 2700 rpm, 1.5 W, 50 dBA st<br>0.8 max @ 2700 rpm, 1.5 W, 50 dBA st<br>0.8 max @ 2700 rpm, 1.5 W, 50 dBA st | 2.5 max @ 2700 rpm, 2.2 W, 45 dBA<br>2.5 max @ 2700 rpm, 2.2 W, 45 dBA<br>2.5 max @ 2700 rpm, 2.2 W, 45 dBA |
| 97 x 33 mm scroll blower, Delta BFB1012M | 1.6 max @ 3200 rpm, 3.2 W, 54 dBA st<br>1.6 max @ 3200 rpm, 3.2 W, 54 dBA st<br>1.6 max @ 3200 rpm, 3.2 W, 54 dBA st | 3.0 @ 2869 rpm, 2.9 W, 47 dBA<br>3.7 max @ 3200 rpm, 4.2 W, 49 dBA<br>3.7 max @ 3200 rpm, 4.2 W, 49 dBA |

### Noise cross-checks at the Variant B operating points (dBA at 1 m)

| mode | duty (hot gas) | bare fan, fan-law scaling of the K04 target | band used in this model | duty law of K04 (catalog scroll blowers, bare) | ASHRAE Kw method (large-fan data: lower bound) | installed estimate = bare - 6 dB (K04 10.4: contained inlet + lined exhaust) |
|---|---|---|---|---|---|---|
| low | 3.7 L/s, 88 Pa | 42 | 33-51 | 46 | 34 | 36 |
| normal | 5.8 L/s, 154 Pa | 49 | 39-57 | 52 | 40 | 43 |
| boost | 7.8 L/s, 234 Pa | 54 | 43-63 | 57 | 45 | 48 |

All columns are bare-fan levels in the catalog convention: free field (spherical spreading), 1 m from the fan in free air (the duty law is K04's fit to free-field catalog ratings; the ASHRAE column sums inlet and outlet and converts with L_p = L_W - 11 dB). Over a table add about 3 dB; a hard-surfaced kitchen reads a further 2-4 dB higher (K04 10.3-10.4). None of these is a measurement.

### Pressure-loss breakdown (Pa, clean filter, cooking state, selected fan's inlet diameter)

**Brief default** - media velocity at 5 L/s 8.3 cm/s, pleat-channel factor 1.32, MPPS efficiency at that velocity 92.3 %, mesh face velocity at 7.5 L/s 48 % of the flooding velocity.

| element | 3 L/s | 5 L/s | 7.5 L/s | share at 5 L/s |
|---|---|---|---|---|
| Make-up inlet | 2.9 | 8.4 | 19.3 | 3 % |
| Intake band + turn | 3.3 | 8.7 | 18.9 | 3 % |
| Grease mesh | 1.7 | 3.0 | 5.3 | 1 % |
| Particulate media | 129.1 | 196.6 | 279.0 | 61 % |
| Pleat channels | 45.9 | 71.6 | 104.9 | 22 % |
| Carbon | 9.0 | 13.7 | 19.4 | 4 % |
| Fan inlet | 2.2 | 5.8 | 12.7 | 2 % |
| Exhaust slot | 4.7 | 12.3 | 26.6 | 4 % |
| **Total** | **199** | **320** | **486** | 100 % |
| Total, loaded filter (media dP x 2) | 328 | 517 | 765 |  |
| Total, cold bench (25 C, no pan heat) | 147 | 259 | 416 |  |

**Variant B** - media velocity at 5 L/s 3.1 cm/s, pleat-channel factor 1.17, MPPS efficiency at that velocity 97.3 %, mesh face velocity at 7.5 L/s 48 % of the flooding velocity.

| element | 3 L/s | 5 L/s | 7.5 L/s | share at 5 L/s |
|---|---|---|---|---|
| Make-up inlet | 2.9 | 8.4 | 19.3 | 5 % |
| Intake band + turn | 0.7 | 1.7 | 3.8 | 1 % |
| Grease mesh | 1.7 | 3.0 | 5.3 | 2 % |
| Particulate media | 49.1 | 74.8 | 106.2 | 48 % |
| Pleat channels | 8.4 | 12.9 | 18.5 | 8 % |
| Carbon | 22.4 | 45.6 | 85.3 | 30 % |
| Fan inlet | 1.5 | 4.0 | 8.7 | 3 % |
| Exhaust slot | 1.5 | 3.9 | 8.4 | 3 % |
| **Total** | **88** | **154** | **256** | 100 % |
| Total, loaded filter (media dP x 2) | 137 | 229 | 362 |  |
| Total, cold bench (25 C, no pan heat) | 67 | 128 | 224 |  |

### Make-up air split and dome under-pressure (cold inflow, dome gas 60 C, make-up air = the whole exhaust flow, no vapour source)

The operating-point tables above subtract the 0.3 g/s of vapour from the make-up air and use the computed dome-gas temperature, so their dome under-pressure is lower (8.4 Pa at 5 L/s on the brief default).

| case | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| Scheme T, brief default (rim leak = Cd 0.61 orifice, 6.6 cm2) | 3.5 Pa, 67 % air-wash, slot 1.3 m/s, rim 1.5 m/s | 9.4 Pa, 68 % air-wash, slot 2.1 m/s, rim 2.4 m/s | 20.7 Pa, 68 % air-wash, slot 3.2 m/s, rim 3.6 m/s |
| Scheme T, rim leak 2 cm2 (K03 nominal) | 5.7 Pa, 87 % air-wash, slot 1.6 m/s, rim 1.9 m/s | 15.3 Pa, 88 % air-wash, slot 2.7 m/s, rim 3.1 m/s | 34.1 Pa, 88 % air-wash, slot 4.1 m/s, rim 4.6 m/s |
| Scheme T, CFD-like geometry (slot rim leak 0.75 x 4 mm, no entry losses) | 3.2 Pa, 74 % air-wash, slot 1.4 m/s, rim 1.2 m/s | 7.7 Pa, 71 % air-wash, slot 2.2 m/s, rim 2.2 m/s | 16.2 Pa, 69 % air-wash, slot 3.2 m/s, rim 3.5 m/s |
| Scheme T, air-wash slot 6 mm | 2.4 Pa, 73 % air-wash, slot 0.9 m/s, rim 1.2 m/s | 6.3 Pa, 74 % air-wash, slot 1.5 m/s, rim 2.0 m/s | 14.1 Pa, 74 % air-wash, slot 2.3 m/s, rim 3.0 m/s |
| Scheme R (no air-wash, 16 cm2 rim gap) | 5.6 Pa, 0 % air-wash, slot 0.0 m/s, rim 1.9 m/s | 15.4 Pa, 0 % air-wash, slot 0.0 m/s, rim 3.1 m/s | 34.7 Pa, 0 % air-wash, slot 0.0 m/s, rim 4.7 m/s |

Air-wash path loss parts at 5 L/s (brief default), Pa: entry gap 0.71, turn into annulus 1.49, annulus friction 0.10, turn on flange 3.97, slot friction 0.39, slot exit 2.62.

Containment: stack head of the 65 mm dome 0.08 Pa (gas 60 C) to 0.22 Pa (150 C); the inflow velocity whose dynamic head equals it is 0.37-0.61 m/s; the under-pressure at the air-wash slot stays positive for any exhaust flow above 0.15 L/s (60 C) / 0.24 L/s (150 C).

### Temperatures (steady, empty pan, 0.3 g/s vapour, electric/induction hob)

| case (temperatures in C) | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| pan floor 180 C (wall 141 C) | gas 63, glass 69, tray 75 | gas 52, glass 64, tray 66 | gas 46, glass 61, tray 60 |
| pan floor 230 C (wall 180 C) | gas 75, glass 93, tray 96 | gas 61, glass 86, tray 84 | gas 53, glass 80, tray 77 |
| pan floor 260 C (wall 203 C) | gas 83, glass 110, tray 111 | gas 67, glass 102, tray 97 | gas 57, glass 95, tray 89 |
| pan 230 C, make-up air 90 C (gas hob sensitivity) | gas 114, glass 109, tray 128 | gas 107, glass 107, tray 123 | gas 103, glass 106, tray 120 |
| pan 230 C, 60 % of the floor covered by wet food at 100 C | gas 65, glass 73, tray 79 | gas 54, glass 68, tray 69 | gas 47, glass 64, tray 63 |

Glass (mean inner surface) with air-wash vs rim-only make-up: 3.0 L/s: 93 C vs 102 C; 5.0 L/s: 86 C vs 98 C; 7.5 L/s: 80 C vs 96 C. Fan off over a 230 C pan: chimney flow 0.19 L/s, dome gas 148 C, glass 122 C, tray 155 C.

Heat balance at 5 L/s, 230 C pan (W): floor convection 77, wall convection 62, radiation from the pan 98 (to glass 90, to tray/basket 8), vapour sensible 22; carried away by the exhaust 205, lost through the glass 54. Closure error 5.8e-13 W.

### Moisture (room 25 C / 50 % RH, pan 230 C)

| evaporation | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| 0.1 g/s | dew 36 C, RH 18 %, gas 71 C | dew 30 C, RH 23 %, gas 58 C | dew 26 C, RH 27 %, gas 50 C |
| 0.3 g/s | dew 53 C, RH 38 %, gas 75 C | dew 45 C, RH 45 %, gas 61 C | dew 39 C, RH 49 %, gas 53 C |
| 0.6 g/s | dew 66 C, RH 55 %, gas 80 C, exhaust fogs | dew 56 C, RH 67 %, gas 65 C, exhaust fogs | dew 49 C, RH 74 %, gas 56 C |
| 1.0 g/s | dew 76 C, RH 66 %, gas 86 C, exhaust fogs | dew 66 C, RH 83 %, gas 70 C, exhaust fogs | dew 58 C, RH 94 %, gas 60 C, exhaust fogs |

Steam-burst capacity (evaporation rate at which the steam volume equals the exhaust flow): 2.1 g/s at 3.0 L/s, 3.3 g/s at 5.0 L/s, 4.8 g/s at 7.5 L/s.

### Battery runtime - Variant B with Custom 80 mm backward-curved wheel (K04 design target)

| cell | Wh nominal | low (3.0 L/s, 1.5 W load) | normal (5.0 L/s, 3.6 W load) | boost (7.0 L/s, 7.1 W load) |
|---|---|---|---|---|
| 1x 18650 Li-ion 3000 mAh (Samsung 30Q class) | 10.8 | 320 min / 26.7 cooks (0.16 C) | 134 min / 11.2 cooks (0.38 C) | 67 min / 5.6 cooks (0.75 C) |
| 1x 18650 Li-ion 3500 mAh (Samsung 35E class; 3.4 Ah used) | 12.2 | 362 min / 30.2 cooks (0.14 C) | 152 min / 12.7 cooks (0.33 C) | 76 min / 6.3 cooks (0.66 C) |
| 1x 21700 Li-ion 5000 mAh | 17.6 | 523 min / 43.6 cooks (0.10 C) | 220 min / 18.3 cooks (0.23 C) | 110 min / 9.2 cooks (0.46 C) |
| 1x 18650 LiFePO4 1500 mAh | 4.8 | 142 min / 11.8 cooks (0.36 C) | 59 min / 5.0 cooks (0.85 C) | 30 min / 2.5 cooks (1.68 C) |
| 1x 26650 LiFePO4 3300 mAh | 10.6 | 313 min / 26.1 cooks (0.16 C) | 132 min / 11.0 cooks (0.38 C) | 66 min / 5.5 cooks (0.76 C) |
| 2S 18650 Li-ion 3000 mAh (7.2 V) | 21.6 | 642 min / 53.5 cooks (0.08 C) | 270 min / 22.5 cooks (0.19 C) | 136 min / 11.3 cooks (0.37 C) |

Fresh cell, 85 % usable capacity, 88 % converter efficiency, 12-minute cooks, no run-on. End of life (80 % capacity): multiply by 0.8.

### Filter loading and carbon life (placeholder constants - order of magnitude only)

| configuration | fine smoke on media g/m2 per cook | cooks until media dP doubles | carbon g | carbon initial single-pass (upper bound) | empty-bed contact ms | cooks to carbon capacity |
|---|---|---|---|---|---|---|
| Brief default | 1.63 | 6 | 14 | 89 % | 5.8 | 22 |
| Variant B | 0.62 | 16 | 33 | 78 % | 11.8 | 58 |

Assumes 10 mg/min fine smoke (K03), dP doubling at 10 g/m2 (placeholder), 6 mg/min adsorbable vapour (K03), 10 % carbon working capacity (placeholder), 12-minute cooks. Coarse grease reaching the mesh: 0.12 g per cook (K03, 10 mg/min).

### Cartridge options (system pressure in Pa at 3 / 5 / 7.5 L/s, clean, cooking state)

| cartridge | media cm2 | MPPS eff. at 5 L/s | brief passages | low-loss passages (Variant B) |
|---|---|---|---|---|
| E11 glass combi, 92 mm, 20 x 3.0 (brief default) | 699 | 92.3 % | 200 / 323 / 493 | 192 / 301 / 445 |
| MERV 15 combi, 92 mm, 20 x 3.0 (brief alternative) | 699 | 64.3 % | 116 / 196 / 311 | 108 / 174 / 263 |
| E11 glass combi, 92 mm, 20 x 3.5 | 600 | 91.2 % | 196 / 316 / 481 | 187 / 294 / 433 |
| E11 glass plain, 92 mm, 20 x 2.5, no carbon | 838 | 93.5 % | 132 / 219 / 342 | 124 / 197 / 294 |
| E11 glass plain, 92 mm, 40 x 2.5, no carbon | 1674 | 96.9 % | 86 / 148 / 241 | 77 / 126 / 193 |
| E11 glass plain, 110 mm, 30 x 2.5, no carbon | 1836 | 97.3 % | 74 / 129 / 215 | 65 / 107 / 167 |
| E10 glass plain, 110 mm, 30 x 2.5, no carbon | 1836 | 89.7 % | 55 / 102 / 175 | 47 / 79 / 127 |
| E11 electret PP plain, 110 mm, 30 x 2.5, no carbon | 1836 | 97.3 % | 43 / 83 / 149 | 35 / 61 / 101 |
| E11 glass plain, 110 mm, 30 x 2.5 + 8 mm bed of 3 mm pellets on 85 cm2 (Variant B) | 1836 | 97.3 % | 96 / 175 / 300 | 88 / 153 / 252 |
| E11 glass plain, 110 mm, 30 x 2.5 + 8 mm bed of 2 mm granules on 150 cm2 | 1836 | 97.3 % | 94 / 166 / 276 | 85 / 144 / 228 |

### V1 prototype (bench condition, assumed losses)

| case | flow L/s | fan pressure Pa | in stall region | lost in make-up holes Pa | pad + carbon sheet Pa | hole jet m/s | carbon contact ms | bare-fan dBA 1 m |
|---|---|---|---|---|---|---|---|---|
| rim sealed | 2.3 (26 % of free air) | 98 (81 % of shut-off) | yes | 54 | 37 | 9.6 | 5.6 | 53 |
| rim leaking 6.6 cm2 | 3.3 (38 % of free air) | 87 (72 % of shut-off) | no | 16 | 57 | 5.2 | 3.8 | 48 |

The same V1 blower on the brief-default V2 cartridge would deliver only 0.7 L/s (67 Pa).

### Module / battery transient (15 min cook at 5 L/s over a 230 C pan, then 20 min; placeholder thermal network)

| soak scenario | tray/basket max C | upper housing max C | battery max C | battery at 35 min C |
|---|---|---|---|---|
| fan runs on at 3 L/s | 79 | 46 | 40 | 37 |
| fan off, burner off | 110 | 49 | 42 | 41 |
| fan off, pan stays at 230 C | 141 | 59 | 49 | 49 |

### Open-pan plume (lid off or tilted)

| convective power | at rim height (50 mm) L/s | at dome-ceiling height (115 mm) L/s | at 300 mm L/s | MTT form at 115 mm L/s |
|---|---|---|---|---|
| 163 W | 6.0 | 7.7 | 13.4 | 7.6 |
| 250 W | 6.9 | 8.9 | 15.5 | 8.8 |
| 400 W | 8.1 | 10.4 | 18.1 | 10.3 |
| 1500 W | 12.6 | 16.1 | 28.1 | 16.0 |

First row = natural convection of the bare pan surfaces alone (model); 250 / 400 W = electric/induction nominal / worst case, 1500 W = gas (research/K03).

### Numerical checks

- Pleat-channel solver grid convergence (factor for the brief default): n=40: 1.3202, n=80: 1.3205, n=160: 1.3205, n=320: 1.3205.
- Monte-Carlo view factors: floor-to-opening 0.7727 vs analytic 0.7723; independent floor/wall estimates agree to 0.43 %. Effect of ray count/seed on (gas, glass, tray) temperature at 5 L/s: 100000 rays, seed 1: 61.13 / 85.94 / 84.42 C; 300000 rays, seed 7: 61.13 / 86.01 / 84.36 C; 300000 rays, seed 11: 61.13 / 85.96 / 84.33 C; 1000000 rays, seed 3: 61.13 / 85.94 / 84.44 C.
- Energy-balance closure of the thermal solver: 5.8e-13 W (of about 250 W). Inlet-network mass residual: 0.0e+00 kg/s. Fan/system intersection residual: 5.5e-07 Pa.

