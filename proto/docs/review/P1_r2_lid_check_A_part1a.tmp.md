## Part 1. Independent recomputation

My script `P1_r2_lid_check_A.py` types every dimension from sections 2 to 4 and 10 of the document and recomputes from there. It imports nothing from the author's script. The author's numbers file is opened only in the script's last section, to list differences. The rubber sections are computed by my own small finite-element model (`P1_r2_lid_check_A_fe.py`): plane strain, large strain, nearly incompressible rubber, rigid straight-sided parts, Coulomb friction. Its self-test agrees with Roark's thick-ring theory within 4 to 6 % at small squeeze. The printed output is in `P1_r2_lid_check_A_output.txt`; the picture of the computed tube sections is `P1_r2_lid_check_A_gland.png`.

### 1a. The dome

| Quantity | Mine | Document | |
|---|---|---|---|
| Sphere centre below the hole plane | 165.735 | 165.735 | same |
| Edge slope; slope at the hole | 54.77°; 15.51° | 54.8°; 15.5° | same |
| Outer corner (r, z); inner corner (r, z) | 140.50, -66.519; 138.049, -68.250 | 140.50, -66.52; 138.05, -68.25 | same |
| Height C (edge plane to the top at the hole edge) | 68.250 | 68.3 on the drawing, 68.2 in its table | A-16 |
| Rise of the outer surface over the outer corners ("full cap height") | 72.78 | 72.8 | same; but the lid standing on a table is 74.5 high (A-16) |
| The drawing's table of nine heights | all within 0.05 | | same |
| Mass at 3.0 / 3.2 / 4.0 / 4.2 mm (2.50 g/cm³) | 528.9 / 563.4 / 700.7 / 734.8 g | 529 / 563 / 701 / 735 | same (1 to 2 g more with the real, tilted hole wall) |
| Hole to diameter | 0.327; 0.330 for Ø92.5 in Ø280 | 0.327 | under 1/3 in every case |
| Sphere for C +2 / C -2 | R 169.2 / R 175.1 | 169.2 / 175.0 | same |
| **Hole wall of a pressed lid** | Tilted 15.5°: the two faces differ by 1.60 mm (3.0) to 2.25 mm (4.2) in diameter | Drawn parallel to the axis | **A-01** |

### 1b. The stacks, at nominal and at the ends of the glass tolerances

All in the glass's own frame (z 0 = its outer face at the hole edge); "height" is the seat plane to a head top at z 55.0.

| Glass | Seat plane z | Height | Food room | Thread engaged | Spokes to sleeve end | Chimney to guard |
|---|---|---|---|---|---|---|
| Design: 3.0, Ø281.0, C nominal | -73.00 | 128.00 | 30.00 | 6.40 (4.3 turns) | 0.50 | 1.25 |
| 3.2 mm | -73.11 | 128.11 | 29.90 | 6.19 | 0.71 | 1.46 |
| 4.0 mm | -73.58 | 128.58 | 29.52 | 5.36 | 1.54 | 2.31 |
| 4.2 mm | -73.69 | 128.69 | 29.42 | 5.15 (3.4 turns) | 1.75 | 2.52 |
| C +2 | -75.00 | 129.98 | 31.95 | 6.42 | 0.48 | 1.28 |
| C -2 | -71.00 | 126.02 | 28.05 | 6.38 | 0.52 | 1.22 |
| Ø +1 / Ø -1 | -73.70 / -72.31 | 128.70 / 127.31 | 30.70 / 29.31 | 6.40 | 0.50 | 1.25 |
| Tallest: 4.2, C +2, Ø +1 | -76.39 | 131.37 | 32.07 | 5.17 | 1.73 | 2.55 |
| Lowest: 3.0, C -2, Ø -1 | -70.31 | 125.33 | 27.36 | 6.38 | 0.52 | 1.22 |
| 4.2, C -2, Ø -1 (not in the document) | -71.00 | 126.03 | **26.80** | 5.14 | 1.76 | 2.48 |

- These agree with the document's section 5 within 0.05 mm (my C ±2 uses the drawing's own definition of C; the author's uses the outer corner).
- With the document's own sheet tolerances the tallest lid is **132.1 mm** (document 132.1): inside 133.0 with a head top at z 55.9 or lower. Right.
- The smallest food room is **26.8 mm** (a low dome that is also thick), not the 27.3 of the document's plain words.
- Hole 1 mm off centre: hub tilts 0.33°; ±0.43 mm at r 74; ±0.24 mm at the dish edge. Right, and it costs the nozzle nothing (everything tilts about the sphere's centre).
- Collar to hub flange: 2.10 mm nominal, 1.46 at the worst. Never closes. Right.
- **Spokes and bayonet ring under the hub: 0.50 mm at 3.0 mm glass is not enough.** A 3.0 mm glass at the low end of its own tolerance (2.8) with gasket sheet at -10 % leaves 0.21 mm; the spoke top and the sleeve end have no tolerance in the document (ISO 2768-m: ±0.2 each), or a hard pull on the spanner (gaskets squeezed 0.3 more): **-0.14 to -0.19 mm. The nut lands on the hub before it clamps the glass (A-06).**
- Thread: 4.3 turns at 3.0 mm, 3.4 at 4.2 mm, as the document says; at the worst (4.4 glass, thick sheets, one pitch of chamfers) 2.1 full turns. Enough for the load (1j, 2.9).
- Posts to cap 0.70; bayonet ring to cap top 0.70. Right (1.0 when locked, see 1d).
- Chimney top to the guard at z 9.5: 1.25 (3.0 mm), 2.52 (4.2 mm; document 2.6); 0.6 with thin glass and thin sheets.
- **Rim screws:** an M3 × 10 countersunk screw reaches 8.0 mm below the 2.0 mm ring and the blind thread is 8.0 deep. There is no margin, and the reach varies: the head seats from 0.16 mm proud (a full ISO 10642 head: its cone, if sharp, would be Ø6.72 at the top face [R9]) to about 0.14 under flush (a low head, est.), and the screw's length is ±0.29. Reach 7.55 to 8.43 mm: **about half the screws bottom before the ring is down (A-05).** (The draft of this report had the head 0.2 to 0.4 under flush: that was wrong; the conclusion stands.)
- Edge not flat by ±0.5: the dome stands on its low points; elsewhere the corner is up to 1.0 above the gasket. Neither S2 nor the tube nor the lid's weight flattens it (Q3, Q4).
