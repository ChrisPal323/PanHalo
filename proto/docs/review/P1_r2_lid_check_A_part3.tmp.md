## Part 3. The dome drawing and the request for quotes, as papers that go to a glass factory

I rendered `fig/P1_M-D01_glass_dome.svg` (Chromium) and the PDF (pdftoppm) and read both at full size. The PDF and the SVG are the same picture and have the same faults.

### 3.1 What is wrong on the drawing

| No. | Place on the drawing | What is wrong | Why it matters | Fix |
|---|---|---|---|---|
| D-1 | Hole B, section view | The hole's wall is drawn parallel to the axis, and "Ø92.0 +0.5 / 0" does not say where it is measured. A lid factory cuts the hole in the flat blank and bends afterwards, so the wall of the finished hole is square to the glass: tilted 15.5 degrees. Its diameter differs between the two faces by 1.60 mm (3.0 mm glass), 1.71 (3.2), 2.14 (4.0), 2.25 (4.2) | Our nut's collar is Ø90.0 with a 0.8 mm band. If the factory takes Ø92.0 at the top face, the smallest diameter is 90.40 (3.0 mm), 90.29 (3.2), **89.86 (4.0), 89.75 (4.2)**: the collar does not pass, or passes metal on glass. This is the one error that can waste the longest lead of the project | Draw the wall square to the glass. Dimension the **smallest** diameter: "B = Ø92.0 +0.5 / 0, the smallest diameter of the hole (at the inner, concave face). A Ø92.0 plug must pass; a Ø92.6 plug must not." Add a hole detail like the edge detail |
| D-2 | Notes D and F | Note F (hole edge) is printed on top of note D (outer sphere); the leader of D runs through the figures "R 172.0"; the label "B hole" runs into the title "SECTION"; the title "DETAIL" lies on the glass of the detail | A reader cannot be sure of "R 172.0" or of the profile note | Move D to the right of the section, F to the left above the hole, the detail title above the view; no leader through text |
| D-3 | Dimension C against the table | C says 68.3; the table's first row says 68.2 (the true value is 68.250: one was rounded up, one down) | The factory will ask which is right | Give both as 68.3, or the table to two decimals. Say how C is measured: "dome standing on a flat plate; from the plate to the top face at the upper edge of the hole" |
| D-4 | Note D, "profile within ±1.0 of the sphere between the hole and r 120" | It contradicts C ±2.0: a dome whose C is 2 mm off is 2.0 mm off the R 172 sphere at the hole when both stand on the edge plane (0.5 mm if the template may slide along the axis). Read as a template gap it controls nothing: a 2 mm error of C changes the gap under an 80 mm template by 0.08 mm. A lid factory cannot measure a profile band anyway | An unverifiable tolerance invites the answer "OK" and means nothing | Delete the profile band. Give the table as "mould reference (theoretical)". Tolerance two heights that a factory can measure: C 68.3 ±2.0 and the height of the outer surface at r 100: 42.5 ±2.0, both on the same set-up; and "no flat, kink or wave deeper than 0.3 on any 50 mm of the surface between r 50 and r 90" |
| D-5 | Note G and the edge detail | G says "C or pencil edge" (a fully rounded edge); the detail shows a flat edge face square to the glass with two arrised corners. These are two different edge types | The lowest point of a pencil edge is not the inner corner: with Ø281.0 over the largest diameter it lies at r 139.0 and C is 68.5 instead of 68.25 (est.). Our rim takes both, but the factory must not have to guess | "Edge ground on the flat blank before bending: C-edge (pencil) preferred; a flat edge with both corners arrised 0.5 to 1.0 is accepted. A is the largest diameter of the finished edge. Send a sketch or photo of the edge section" |
| D-6 | "Full cap height (as if there were no hole): 72.8 over Ø281.0" | 72.8 is the rise of the outer surface above the circle of the **outer corners**. A lid standing on a table is 74.5 high to its (virtual) apex, because it stands on the inner corner 1.7 lower | A lid maker's "height" is the standing height. 72.8 against C 68.3 implies a rise of 4.5 from the hole to the apex; the true rise is 6.3 | "For the mould maker: outer surface = sphere R 172.0; its rise over the Ø281.0 circle of the outer edge is 72.8; the lid standing on a plate is 74.5 high to the apex of that sphere" |
| D-7 | Flatness "edge plane flat within 1.0" | With a hard flat seat and a lid that weighs 14 N, the dome's edge decides how well the rim sits on the pan (Q3): 0.5 mm of mean gap leaks about 1.3 L/s of the fan's 4.0 (est.) | Function of the prototype | Ask for 0.5; accept 1.0 only if they cannot hold it, and pick the flattest samples |
| D-8 | Hole | No roundness, no chip limit | A chip at the hole is the usual fracture origin | "Hole round within 0.5; no chip larger than 0.5 mm at the hole or the edge; both edges of the hole arrised 0.5 to 1.0" |
| D-9 | Thickness | "as the float glass standard" | Our stack takes 2.8 to 4.4 only after finding A-06 is corrected | "Thickness tolerance ±0.2" |
| D-10 | Detail view | The glass is cut by a straight line at r 128 without a break line | Looks like a real edge | Break line |

What is right on the drawing (recomputed): every height of the table (largest difference 0.05, the rounding), the slopes 15.5 and 54.8 degrees, the masses 529 / 563 / 701 g, the hole-to-diameter ratio 0.327 (0.330 at the worst), the edge points.

### 3.2 Would a lid factory understand the datum?

Not as written. "The outer surface is the datum" is a design-office idea. A lid factory sets up three things: the bending mould (from the height table), the blank's diameter and the hole's diameter; and it checks diameter, standing height, hole, flatness on a plate and thickness with a caliper and a height gauge. So the drawing must give those five as toleranced dimensions and the sphere as mould reference. Whether their mould fixes the outer or the inner face only matters when the thickness differs from 3.0 (question b of the request): with the inner face fixed, a 4.0 mm lid is 1.0 mm larger outside and 0.58 mm lower at the edge plane; all inside our ranges.

What they will ask back (prepare the answers): which face is Ø92; C-edge or flat edge; 68.2 or 68.3; whether ±2 on C applies to their existing high-dome mould; whether 4 mm is acceptable (their stock); how the 180 K shock test is to be done (their usual test is oven to cold water); quantity for the mould fee.

### 3.3 Corrected notes for the drawing (replace the block NOTES)

> 1. Material: clear soda-lime float glass, fully tempered AFTER cutting, edging and drilling (GB 15763.2 or EN 12150-1). Thickness 3.0, 3.2 or 4.0 (state which you propose), tolerance ±0.2.
> 2. Shape: one spherical surface. Mould reference (theoretical): outer (convex) surface R 172.0; see the table of heights. A lid of 3.0 mm standing on a plate is 74.5 high to the apex of that sphere.
> 3. A: largest diameter of the finished outer edge, 281.0 ±1.0.
> 4. B: ONE centre hole. Smallest diameter of the hole (at the inner, concave face) 92.0 +0.5 / 0 (tell us what you can hold; we can accept up to 93.0). The hole wall is as cut in the flat blank (square to the glass). Round within 0.5, centred on diameter A within 1.0, ground, both edges arrised 0.5 to 1.0, no chip over 0.5.
> 5. C: lid standing on a flat plate; from the plate to the top face at the upper edge of the hole: 68.3 ±2.0. Checked on the same set-up: height of the outer surface at radius 100 from the axis, 42.5 ±2.0.
> 6. Surface: no flat, kink or wave deeper than 0.3 on any 50 mm between radius 50 and radius 90 (the zone round the hole carries our seals).
> 7. Outer edge: ground on the flat blank; C-edge (pencil) preferred, flat edge with both corners arrised 0.5 to 1.0 accepted; no chip over 0.5. NO metal band, NO silicone rim, NO knob hole, NO vent hole.
> 8. Flatness: lid on a flat plate, no gap over 0.5 under the edge (please state what you can hold).
> 9. Tests per lot: fragmentation, with one count square placed next to the hole; thermal shock 180 K or more (your standard method: please name it); please state the maximum service temperature.
> 10. No printing, no logo (a small fired mark within 10 of the outer edge is accepted).
> 11. With the samples: a sheet with A, B (smallest), C, thickness and flatness measured on each piece.
> 12. Packing: each lid in its own carton, convex side up, nothing resting on the hole's edge.
> 13. If you offer an existing mould: send its section (heights of the outer surface at radii 46, 60, 80, 100, 120 and at the edge, the standing height and the diameter) BEFORE making samples. We must check it against our metal parts.

Note 13 replaces the old acceptance rule ("inner height at r 100 within 5 and slope at the hole within 3 degrees") on the drawing: that rule is ours, not the factory's (3.5).

### 3.4 The request for quotes: what is missing

The text asks the right commercial questions. For the JLC order of the lower lid it is not enough, because five machined parts are cut to this glass:

| The JLC order depends on | Asked in the request? | Add |
|---|---|---|
| The smallest diameter of the hole and the tilt of its wall (nut collar Ø90.0, band 0.8) | No | "The Ø92.0 is the smallest diameter of the hole (inner face). Please confirm, and tell us the diameter at the outer face" |
| The edge section and the largest diameter (seat ring wall Ø286.2, top ring bore Ø279.2) | Sketch or photo is asked | "C-edge or flat edge; the largest diameter" |
| The sphere actually made (hub flange cone, nut cone, nozzle ring, wall height) | Only for an existing mould (question c) | "If you make a mould to our table, please confirm R 172 outer. If you use your own mould, send its section before making samples" |
| C and its tolerance (seat gasket choice, lid height) | Yes (d) | "and the flatness you hold on a plate" |
| Thickness tolerance | No | "±0.2?" |
| Measured values of each sample | No | Note 11 above |
| A drawing file a mould maker can open | No (PDF only; the author's work log lists DXF as not done) | Attach a DXF of the section |

Two corrections to its plain-words part. "Our parts accept any thickness from 3.0 to 4.2 mm" is true only after findings A-01 and A-06 are corrected. And the row "Existing mould, different height: usable only inside the rule of question c" is too generous: a mould of another radius means re-cutting parts (3.5), so the rule for the founder should be "do not accept before the lead has checked the section; do not order the hub, nut, nozzle rings, seat ring, top ring or dome gauge before the dome's shape is fixed in writing".

Corrected item 3 and questions for the text to send:

> 3. **ONE centre hole. Its smallest diameter (at the inner, concave face) is 92.0 mm +0.5 / -0 mm** (if you cannot hold that, tell us what you can: we can accept up to 93.0 mm), round within 0.5 mm, centred within 1.0 mm, ground, arrised 0.5 to 1.0 mm on both faces, no chips. We understand that the hole is cut in the flat blank, so its wall is square to the glass: please confirm, and tell us the diameter at the outer face. **No knob hole, no vent hole, no other hole.**
> 4. **Outer edge:** ground on the flat blank, C-edge (pencil) preferred, both corners smooth. Largest diameter 281.0 mm ±1.0. **No stainless band and no silicone rim.** Please send a sketch or photo of the edge section.
> 5. **Flatness:** laid on a flat plate, no gap over 0.5 mm under the edge. Please tell us what you can hold.
> e. Which thickness tolerance do you hold (we assume ±0.2 mm)?
> f. With the samples, please send for each piece: largest diameter, smallest hole diameter, height on a plate to the upper edge of the hole, thickness, flatness.
> g. We attach the section as PDF and DXF. If you make a new mould, please confirm that its outer surface follows radius 172 mm.

### 3.5 Which of our machined parts follow the sphere, and what changes with a factory's own mould

Computed for moulds of other radii at the same Ø281 and 3.0 mm (script section P3):

| Outer radius of the dome | C (mm) | Edge slope | Hub flange underside (cone, r 46 to 54) | Nut top face (cone, r 46 to 62) | Sphere of the nozzle ring's rib tops | Slot height at r 74 with our cap (design 4.10) |
|---|---|---|---|---|---|---|
| 160 | 78.1 | 61.4° | 18.2° | 20.2° | R 157 | 3.35 |
| 165 | 73.5 | 58.4° | 17.7° | 19.5° | R 162 | 3.68 |
| **172 (ours)** | **68.25** | **54.8°** | **16.9°** | **18.7°** | **R 169** | **4.10** |
| 180 | 63.4 | 51.3° | 16.1° | 17.8° | R 177 | 4.53 |
| 190 | 58.5 | 47.7° | 15.3° | 16.8° | R 187 | 5.01 |

Parts that must be re-cut if the radius is not 172 (within about ±2 mm of radius the gaskets and the float take it up):

| Part | Dimensions that change |
|---|---|
| M-H01 hub | The cone of the flange underside (through r 46, z 1.50 and r 54, z -0.93) and with it the flange rim (z 0.27 at r 54) |
| M-H02 nut | The cone of the top face (r 46, z -3.87 to r 62, z -9.27), the lip at r 62, and the roof line if the slot heights are to be kept |
| M-C02, M-C02b nozzle rings | The sphere of the rib tops (R 169), the crest height (z -16.54), the cone it continues |
| M-C01 cap | Only if the slot height at r 74 is to stay 4.10: the cone's end point (74, -17.9) |
| M-D02 seat ring | Wall height 8.48 (5.2 above the glass's outer corner), wall radius 143.1 and land radii if the diameter or edge slope differ |
| M-D05 top ring | Bore Ø279.2 (overlap on the glass corner, Q5). As the collar ring of A-04: the cone's angle (the edge's slope less 2.3°) and its distance from the glass (4.2 mm): it is the part that follows the edge most closely |
| M-X07 dome gauge, M-X03 templates B to D | Arc radius and height step; the template radii if the hole or edge differ |
| Upper lid (not this document) | The drum foot's height over the glass (shadow gap), and the lid's height through C |
| Not affected | Frame, basket, mesh retainer, filter tools, spanners |

### 3.6 Re-check of the corrected drawing and request for quotes (both r3, 28 November 06:18)

The author corrected both papers from the draft of this check while it was being finished. Sections 3.1 to 3.4 above describe the papers of 04:25 and are kept as the record. I rendered the new PDF and read the new request. **Both are fit to send.**

**Right (recomputed with my own script):**
- All nine rows of the height table, outer and inner surface, within 0.05 mm of my values (68.0 / 64.9 at the hole's upper edge, 42.5 / 38.8 at r 100, 5.1 at the inner corner, 1.7 at the outer corner).
- C = 68.0 ±2.0, not 68.3: the hole's upper edge is now at r 46.8 (the 92.0 is at the inner face), where the R 172 surface is 0.22 mm lower than at r 46.0. The same dome; the drawing now agrees with its own table.
- The hole: "smallest diameter (at the inner, concave face) 92.0 +0.5 / 0: a Ø92.0 plug must pass", wall square to the glass, about 15.8° from the axis; Ø93.6 at the outer face for 3.0 mm and Ø94.2 for 4.0 mm (mine: 93.63 and 94.18). The extension lines of B start at the inner corners.
- No text overprints another. Edge, flatness 0.5, the 0.3 mm note for the zone that carries our seals, tests, numbering of the samples, the measurement sheet before shipping, the existing-mould clause: all present, on the drawing and in the request.
- The request's table of answers has the two cases that matter most: "92 is the outside diameter" (not usable: 90.4 to 89.9 on the narrow side: right) and "our own mould" (section first, nothing made before a written yes).

**Four remarks; none stops the papers from going out.**
1. **C depends on the thickness.** The lid stands on its inner corner, and a thicker glass has that corner lower. On an outer-surface mould a perfect lid reads 67.9 / 68.0 / 68.1 / **68.5 / 68.6** at 2.8 / 3.0 / 3.2 / 4.0 / 4.2 mm. The drawing says "glass shown 3.0 thick", so this is covered, but a 4 mm lid uses 0.5 of its 2.0 mm before any error. Add to the founder's arrival sheet: "compare the height with 68.0 + 0.5 × (thickness - 3.0)".
2. **A pencil edge stands lower than a flat edge.** With a fully rounded edge the lid sits up to 0.6 mm lower on the plate than with the square corner the table assumes (0.2 to 0.4 with arrises of 0.5 to 1.0). Inside the tolerance; the seat gasket is chosen from the measured height anyway. Ask for the edge sketch (the request does).
3. **A consequence for the hub, not for the factory.** With 92.0 at the inner face the hole is Ø93.6 to 94.8 at the top face. With its arris the flat glass under the hub's flange starts at r 47.3 to 48.4 instead of r 46.5 to 47.3. G1's inner radius (46.3) and the spring ring that brief 10.9 took from my Q6 (drawn there at r 48) must move outward: tube ring at r 49.7, G1 from r 51.9 to 54.0 (Q6, corrected in this final report).
4. The frame of the design keeps z = 0 at the outer sphere at r 46.0, which is now a point inside the hole (the request's note for the lead says so). Every part drawing that is dimensioned "from the glass top at the hole" must say "at r 46.0 on the sphere", or the CAD engineer will take the real edge, 0.22 mm lower.

