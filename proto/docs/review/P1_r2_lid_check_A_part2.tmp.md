## Part 2. Manufacture at JLC, part by part

**What R1 knew, and what R9 has confirmed since.** When the draft of this check was written, R1 was the only source and half of it was from memory. Research report R9 (`research/R9_lid_parts_and_jlc.md`, a web search of 28 November) arrived afterwards; I made no web search myself. Facts marked [R9] below are its web findings, read by me in its text only:
- **Materials:** aluminium 6061 and 7075, stainless 304, brass, POM, PC, PMMA, nylon. **No PEEK and no PTFE** [R9]. Acetal's grade (copolymer or homopolymer) is not stated: write "POM-C" on the drawing.
- **Anodising:** Type II and hardcoat are offered; about 8 µm for clear and about 15 µm for coloured coats; 5 to 25 µm is JLC's own range for Type II [R9]. **Parts ordered with anodising are bead-blasted by default** unless the remark says "NO bead blasting"; JLC's own guide warns that blasting deforms walls under about 1.5 mm and leaves media in threads under M5 [R9]. Whether threads are masked: not found.
- **Drawings and threads:** tick the threads option, upload a 2D drawing that states each thread, model tapped holes at tap-drill size; custom threads are thread-milled on a note; ISO 2768-m where nothing is toleranced; ±0.02 "geometry permitting" [R9, R1].
- **Walls:** metal about 0.8 mm, plastic about 1.5 mm, "a starting point for the design review, not a hard cutoff" [R9].
- **Sizes:** milling up to 950 × 560 × 120 or 1,100 × 600 × 500 (JLC's two pages disagree); **largest turned diameter: not stated** [R9]. 3-, 4- and 5-axis milling are offered.
- **Sheet metal:** 5052 and 304, 0.5 to 6 mm, laser ±0.1, holes at least 1 mm and half the thickness; **countersinks in sheet: not confirmed** [R9].
- **Still from memory or not found (UNCONFIRMED):** inside-corner rule, lead times, bending of the spanner, inspection reports as an option, how the reviewers treat thin floors.

**General answers to prepare for JLC's reviewer.** (1) "Wall thickness under 0.8 mm": this design has ten such places (list in Part 1, finding A-07); correct them before upload, because each one stops the automatic quote. (2) "Tolerance tighter than ±0.05 / H7": only the two fits named below need it. (3) "Thread non-standard": give the three diameters in numbers. (4) "Anodise: where may the rack touch, and are threads masked": say it on every drawing.

### 2.1 Seat ring M-D02 (6061, from plate 340 × 340 × 12)

| Item | Finding |
|---|---|
| Set-ups | Two: top (web top, land, wall, 12 bosses, tapped holes, inner and outer contour), then turned over for the 1.0 deep recess between the lips. No undercut. Tool access is free everywhere; the narrowest place is the 12 mm between the wall and the land's step |
| Thin walls | Web 1.0 × 41.5 wide over Ø329 (ratio 41); wall 1.2 × 8.7 (ratio 7.2, a free-standing ring Ø288); lips 1.2 × 1.0; **0.68 mm under the 9.0 deep tapped holes** (a drill point breaks through) |
| Stock and waste | The part is 4.0 % of the plate (148 g of 3,745 g). 12 mm is enough (10.7 needed) |
| Distortion | Expect 0.5 to 1.5 mm out of flat in the free state (est.; see Q3): 96 % of the stock is cut away and the web is a membrane. The ring alone is so soft in a two-wave warp (25 mm per N/mm) that the tube's clamp load flattens it against the glass. Flatness in the free state cannot be held and is not needed |
| Bead blasting | Blasting one face of a 1.0 mm web bows it. Blast both faces alike, or not at all |
| JLC will ask | "Thin web, deformation, flatness not guaranteed: accept?"; "blind M3, full thread 8 in a 9 hole?"; "where may the rack marks be?" |
| Answers | Flatness is specified restrained (below). Tap M3 **through** into the recess (it is covered by the bonded silicone): no blind depth, no bottoming (A-05). Rack contacts in the recess or in the tapped holes |
| Drawing callouts | Material 6061-T6; web 1.2 ±0.1 (recommended, Q3); land 1.2 ±0.05 below datum A (wall top); **wall top to land 8.48 ±0.05**; wall inner face Ø286.2 ±0.1, Ra 1.6; 12 × M3-6H THRU on Ø294.0, position 0.2, "6H after anodising, chase if needed"; flatness of the underside 0.3 "restrained: part pressed on a flat plate with 12 loads of 10 N on the bosses" (ISO 10579-NR); break edges 0.2 to 0.3, R1 on the two outer corners of the brim; clear anodise 5 to 10 µm, no blasting, no rack marks on the top face of the brim |

### 2.2 Top ring M-D05

**As drawn** it is a flat ring Ø302 / Ø279.2 × 2.0 with twelve countersinks. The document offers laser-cut sheet as the cheap way; countersinks in JLC's sheet are not confirmed [R9] and brief 10.8 does not rely on them, so it is a machined part either way. Milled from 3 mm plate down to 2.0 it warps a little; it is screwed down flat, so call out "flat within 0.5 restrained".

**As the collar ring proposed for finding A-04** it is no longer flat: a flange 2.0 thick (r 143.0 to 151.0) and a cone 1.2 thick that rises inward over the glass edge to z -54.7 (7.4 mm overall height). Cut from 8 mm plate 310 × 310 (95 % becomes chips, like every ring here). Two set-ups on a 3-axis machine: (1) underside up: flange face, the pilot nose (Ø286.0, 0.76 deep), the cone face and the lip with a ball cutter; (2) top side up: flange top, outer contour, the cone's outside, the bore flank, twelve holes and countersinks. **No undercut:** every face of the lip is seen from one of the two sides. Thinnest wall 1.2 mm (the cone), 7 mm long, supported all round.
- Callouts: cone face at 52.5° ±0.5° to the flange's underside, given by its two end points in the section table of "Cures for A-04" (dimension them from the flange's underside and the nose diameter, the part's own datums); position of the face ±0.1 square to itself; **Ra 1.6 on the cone face** (the tube bears on it; no cutter steps over 0.02); lip 1.0 +0.1 / 0 proud, its edges R0.3; nose Ø286.0 0 / -0.13 (h9) in the seat ring's wall bore, which then needs Ø286.2 +0.13 / 0 (H9) instead of the general tolerance (±0.5 at this size); 12 × Ø3.4 on Ø294.0, countersunk 90° to Ø6.7 to 6.9 (A-27); "Type II clear anodise, NO bead blasting".
- JLC will ask: "3D surface, which tolerance?" (the two callouts above) and "thin wall 1.2" (yes, accepted: no load). Price: est. $100 to $200 against $60 to $120 for the flat ring (est., not quoted).

### 2.3 Hub M-H01

| Item | Finding |
|---|---|
| Set-ups | Lathe from below (sleeve, thread, relief groove, flange underside cone, well bore), lathe from above (flange top with its R3, hub top face, **the groove under the lug ring**), mill from above (six through-slots of the annulus between the ribs, the lug ring cut back to three lugs). Three set-ups |
| An undercut the document does not name | The space under the three lugs (2.7 mm at r 54) cannot be reached from above. It is turned as a groove from outside while the lugs are still a full ring. Say so on the drawing, or JLC will ask for a T-slot cutter |
| Thin walls | Sleeve under the thread root 0.88 (document). **At the thread relief groove Ø85.4 the neck is 0.70 mm at z 0.5 and 0.59 mm at z 1.5**, where the R3 mouth of the annulus cuts into it: under 0.8. Make the groove Ø85.8 and start the R3 at z 1.5 (then 0.9) |
| Annulus | Slot 5.4 wide, 11.2 deep (ratio 2.1): easy. Ribs 1.0 × 9.2, held at both ends: acceptable. Well wall 1.15 × 11.2 with an H9 bore: bore it before the annulus is milled |
| Thread | M87.6 × 1.5 is not a standard size, so there is no gauge: it is thread-milled or single-point cut to numbers. On a sleeve only 0.88 thick under the root, cantilevered 7.5 mm, it will sing; light passes |
| JLC will ask | "Thread data?"; "thin wall at the groove"; "tolerance class of the cones" |
| Answers and callouts | External thread: major Ø87.57 0 / -0.24; pitch Ø86.49 0 / -0.16 (6g less 0.10); root Ø85.76 max. "Checked by fit with M-H02: the nut must run on by hand over the full length after anodising; ship as a fitted pair." Flange underside: cone through the two gauge points, form 0.1. Well bore Ø70.90 +0.07 / 0. Hub top flat 0.1. Black anodise 5 to 10 µm, thread included. Deburr the thread start; **12 notches 2.2 × 1.2 across the sleeve's end** if the lock of Q6 is adopted |

### 2.4 Clamp nut M-H02

| Item | Finding |
|---|---|
| Set-ups | Lathe from above (top cone, collar, internal thread), mill from below (roof cone round the six posts, spokes, ring bore, entry legs), keyseat cutter for the horizontal legs. Three set-ups; the roof cone is 3-D milled because the posts stand in it, so Ra 1.6 there costs time: ask for Ra 3.2 |
| The keyseat cutter | A Ø6 × 1.6 cutter reaches: it enters the Ø71 bore from below, the slot is 1.6 to 3.0 mm above the ring's lower face (10 mm below the collar top from the other side). For a cut 1.1 deep its neck must be Ø3.4 or less; a Ø3 shank cutter does it. The detent (0.3 dip) is a ramped move of the same cutter. **But the slot is 0.4 mm too low for the Ø2 pin (A-02)**: with ears 1.3 high (Q1) the 1.6 slot is right |
| Thin walls | Collar 1.05 × 3.3 (with an internal thread); wall behind the slots 0.8; **lip edge 0.4 at Ø124** (under 0.8: ask for 0.8, the roof step becomes 1.55 instead of 1.15, or accept "0.5 +0.2 / 0, no burr"); a roof of 0.3 over a 2.3 slot is not possible |
| JLC will ask | "Undercut inside the bore: special cutter, extra cost, accept?"; "internal thread data"; "0.4 edge" |
| Callouts | Internal thread: minor Ø85.98 +0.30 / 0; pitch Ø86.73 +0.21 / 0 (6H plus 0.10); "fitted pair with M-H01". Slot floor to the gauge point of the top cone at r 46: ±0.1 is what two set-ups give (the document's ±0.05 is optimistic; the float of the nozzle ring must carry it: A-03). Posts Ø3.0 0 / -0.1, R0.5 at the root. Black anodise, thread included |

### 2.5 Cap with chimney M-C01

| Item | Finding |
|---|---|
| Set-ups | Lathe from above (cone, land, flange, chimney outside), lathe from below (underside, skirt bore, chimney bore up to z 6.25), mill from above (three bosses left standing in the top 2 mm of the bore, magnet pockets, six pad pockets), **mill from below for the three key ribs** (the flange at r 75.5 overhangs the skirt at r 73.2: the keys cannot be reached from above), radial holes on a fourth axis if pins are kept. Four to five set-ups: the document's price is low |
| Thin walls | Cone 1.2 spanning 26 mm: a diaphragm on the lathe, chatters, but 0.04 mm of deflection under the pads is harmless. Chimney 1.5 × 22 at Ø70.5 with an f8 outside: turn it on a mandrel. **Land wall 0.55 at the relief; shelf 0.60 between land and skirt; 0.2 between the pad pockets and the skirt bore; magnet boss wall 0.125; magnet pocket floor 0.30; pocket to flange edge 0.70** (A-07) |
| Radial Ø2 H7 holes in a 1.5 wall | A drill walks on the curved Ø70.5 surface: spot-face first. H7 on Ø2 is a 10 µm band, tighter than JLC's stated best (±0.02). After anodising the hole is 10 to 30 µm smaller (Q1). Not needed if the ears are machined |
| Stock | Bar Ø155 × 40: the cap is 3.8 % of it |
| JLC will ask | The six thin places; "H7 before or after anodising"; "keys under the flange: extra set-up" |
| Callouts | Chimney outside Ø70.50 0 / -0.05; land Ø137.60 0 / -0.05; pad pocket floors to the ears' underside ±0.05; cord groove bottom Ø143.7 ±0.05; skirt outside Ø146.4 0 / -0.1 (it has no tolerance in the document: with ISO 2768-m it may be ±0.5 and the basket's bead would not pass); black anodise 5 to 10 µm |

### 2.6 Nozzle rings M-C02, M-C02b (PEEK; acetal)

Turned on both sides, then milled between the twelve ribs. The rib tops and the lip crest are cut in one set-up, so 2.00 ±0.05 between them is realistic. The bottom face is cut in the other set-up: ±0.1 to the rib tips (the document says ±0.05). The section is 1.3 mm at r 74, not "1.7 to 2.7": under the 1.5 mm plastic minimum; lower the bottom face by 0.2 or accept. The snap bead is not an undercut if the bore is finished from both sides. A ring Ø152 with a section of 2 × 6.6 mm is limp; it springs 0.1 to 0.3 mm out of flat when released, which the pads press out (0.4 N flattens 0.1 mm over a quarter of the ring). JLCCNC lists no PEEK [R9]: its ring is acetal (POM-C), with the acetal sizes of 1d; a PEEK ring for gas comes from another shop. JLC will ask: "thin part, flatness not guaranteed". Callouts: rib tops on sphere R 169.0 through a point 2.00 ±0.05 above the crest at Ø151.0; top edges of the ribs R0.5; bore Ø137.80 +0.05 / 0 (acetal ring: Ø138.00); "flatness 0.3 restrained"; no burr on the crest.

### 2.7 Filter frame M-C04, basket M-K01, mesh retainer M-K02

- **Frame:** wall 1.1 × 10 at Ø140 (ratio 9) and two comb bars 1.4 × 2.0 that span 125 mm across the opening. JLC will object to the bars (they vibrate and bend while being cut). Make them 2.0 wide, or cut the V-notches into two stiff bridges 3 mm deep that are part of the flange. The band groove of 0.2 removes the band's squeeze (finding A-20).
- **Basket:** as [DN] 2.5 (lathe twice, then 116 slots with a Ø1.5 cutter of 25 mm reach, webs 0.81 at the limit). New in this revision: the bead moved down to z -24.2 / -23.2, and it is 0.05 mm from the cap's skirt (A-08). Turning of a Ø149 part at JLCCNC is UNCONFIRMED.
- **Mesh retainer:** laser-cut 304, 0.5 mm, 3 mm wide: within the sheet rules.

### 2.8 Tools: templates M-X03, spanners M-X06, dome gauge M-X07

- **Templates:** fine as laser-cut sheet. Ring A (r 124.2 to 163.3) is 39 mm wide and 1.5 thick: stiff enough to cut along.
- **Spanner for the nut:** it cannot be used as drawn. At the posts' height (z -10) the glass is at r 66, and the plate is 140 × 140 (corner at r 99) with a radial handle to r 200 (finding A-10). Make the nut's tool a **disc Ø128** with the six holes and a handle bent 50 degrees downward at r 64 (one bend; or the founder bends the 20 mm wide tongue in a vice), and put the long flat handle on the hub's spanner, which works above the glass. Holes Ø3.3 over Ø3.0 posts leave 0.15 per side for the position errors of six posts and six laser holes: make them Ø3.6.
- **Dome gauge:** an arc template cannot judge the dome's height (a 2 mm error changes the gap under an 80 mm arc by 0.08 mm). Keep only the foot with the go and no-go steps at 66.3 and 70.3, and add a second step for the height at r 100 (42.5 ±2.0).

### 2.9 The large fine thread and its anodising allowance

On a 60 degree thread the pitch diameter changes by four times the growth per face, and the growth is about half the coating thickness (est. 40 to 50 %).

| Coating per face | Pitch diameter change, each part | Both parts | Least clearance of plain 6g / 6H (0.032) | With the document's two 0.10 allowances |
|---|---|---|---|---|
| 5 µm | 0.010 | 0.020 | +0.012 | +0.212 |
| 10 µm | 0.020 | 0.040 | -0.008 (binds) | +0.192 |
| 25 µm (hard anodise) | 0.050 | 0.100 | -0.068 (binds) | +0.132 |

**So 0.10 per part is right, and generous enough even for a 25 µm coat.** The loosest pair then has 0.60 mm of play on the pitch diameter before tightening (0.30 per side) and 0.51 mm of flank overlap left of 0.81: it strips at about 57 kN with the shortest engagement, against a clamp load under 1 kN. **Leave the threads anodised, not bare:** bare 6061 on bare 6061 is the pair most likely to gall; masking a Ø88 thread costs extra and leaves an edge. Put a film of grease on the thread at every assembly (make it a step): **a silicone-free food-grade PTFE grease, not the silicone grease the document names** (silicone grease swells silicone rubber, and G1, G2 and the band are beside this thread [R9]). Ask for Type II at 8 to 15 µm, not a hard anodise [R9].

### 2.10 The ±0.05 callouts at these sizes

| Callout | Realistic? |
|---|---|
| Seat ring: wall top to land 8.48 ±0.05 | Yes: one set-up, two faces |
| Nozzle ring: rib tops above the crest 2.00 ±0.05 | Yes: one set-up. Ask for the inspection report |
| Cap: groove bottom Ø143.7 ±0.05, land Ø137.6, chimney Ø70.5 | Yes: turned diameters |
| Nut: slot floor to the top cone at r 46, ±0.05 | No: a gauge point on a cone against an undercut cut from the other side: ±0.1 |
| Cap: pin axis (or ear underside) to the pad pocket floors, ±0.05 | Marginal: milled pockets against a turned or fourth-axis feature: ±0.08 |
| Nozzle ring: bottom face to rib tips ±0.05 | No: two set-ups on a limp plastic ring: ±0.1 |
| Seat ring: flat within 0.5 over Ø329, free | No (2.1) |

### 2.11 Stock, waste and the largest diameters

| Part | Largest diameter | Stock (est.) | Part as a share of the stock | Lathe needed? |
|---|---|---|---|---|
| Seat ring M-D02 | Ø329 | Plate 340 × 340 × 12 (3.7 kg) | 4.0 % | No: milled |
| Top ring M-D05 | Ø302 | Sheet 2.0, 310 × 310 | 13 % | No: laser |
| Hub M-H01 | Ø111 over the lugs | Bar Ø115 × 16 | about 8 % | Yes, for the thread, the cones and the groove under the lugs (a mill can interpolate them at more cost) |
| Clamp nut M-H02 | Ø124 | Bar Ø130 × 18 | about 7 % | Yes |
| Cap with chimney M-C01 | Ø151 | Bar Ø155 × 40 (2.0 kg) | 3.8 % | Yes |
| Nozzle ring M-C02 | Ø152 | PEEK plate 160 × 160 × 6, or bar Ø160 | about 4 % | Yes |
| Frame M-C04 | Ø146 | Plate 150 × 150 × 12 | about 2.5 % | No |
| Basket M-K01 | Ø149.3 | Bar Ø155 × 25 | about 5 % [DN] | Yes |

JLCCNC states no largest turning diameter [R9]; every one of these parts can also be milled on a 3-axis machine, so a refusal to turn Ø111 to Ø152 changes the price, not the design. Every one of these parts turns 92 to 97 % of its stock into chips: the prices in the document's table 2.1 are driven by machine time, and the cap (four to five set-ups) and the nut (undercut, 3-D milled roof) will be at the upper end.
