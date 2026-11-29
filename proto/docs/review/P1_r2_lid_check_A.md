# Check A of the P1 lower-lid definition: geometry, tolerances, mechanics, manufacture

Checker's report on `proto/docs/P1_r2_lid_group.md` (28 November 2026), its check script, its figures, the glass drawing `fig/P1_M-D01_glass_dome.pdf` and the request for quotes `P1_glass_dome_RFQ.md`. 28 November 2026. Nothing here has been built, quoted or measured; every force, temperature and price is an estimate. No file of the author was changed.

Files of this check (all in `proto/docs/review/`):

| File | What |
|---|---|
| `P1_r2_lid_check_A.md` | This report |
| `P1_r2_lid_check_A.py` | My own recomputation, typed from the document's sections 2 to 4 and 10 (it imports nothing from the author's script) |
| `P1_r2_lid_check_A_fe.py` | My own small model of a silicone section squeezed between rigid parts (used for the tube, the pads, the cord) |
| `P1_r2_lid_check_A_fe.json` | The saved results of that model (`python3 P1_r2_lid_check_A.py --fe` recomputes what is missing) |
| `P1_r2_lid_check_A_output.txt` | The printed output of the script |
| `P1_r2_lid_check_A_gland.png`, `.svg` | The computed tube sections in the real gland |
| `P1_r2_lid_check_A_WORKLOG.md` | Work log |

Tags: **(est.)** an estimate made here; **UNCONFIRMED** a fact nobody has checked; [R1], [R4], [DN], [V4] as in the document.

---

## In plain words

**The verdict.** The idea of the lower lid is sound, and most of its arithmetic is right: I get the same dome, the same seat plane, lid height and food room for every glass (within 0.05 mm), the same flow areas (one row apart), the same masses (0.1 %), the same magnetic fields (1 %). **But the dimensions are not ready for CAD or for an order.** Three things cannot work as dimensioned, and each would cost an order:

1. **The glass drawing does not say where the hole's 92 mm is measured.** A lid factory cuts the hole in the flat sheet and bends afterwards, so the hole's wall is tilted, and its diameter differs by 1.6 to 2.3 mm between the two faces. Read one way, a 4 mm dome arrives with a hole of 89.9 mm, and our 90.0 mm collar does not go through. One sentence on the drawing prevents it. Do not send the drawing as it is (finding A-01; corrected wording in Part 3).
2. **The cartridge's three ear pins do not fit their slots.** The pins are 2.0 mm thick, the slots 1.6 mm high. The cartridge could not be locked (A-02).
3. **The nozzle ring cannot rise to the glass when the cartridge is locked.** It has 0.1 mm of travel upward and needs 0.3 mm in an ordinary build, 1 mm in an unlucky one. The 2.0 mm nozzle, the most sensitive gap of the air path, would be wider and uneven (A-03).

All three have small cures that fit the space (ears machined on the chimney, 1.3 mm high; a longer relief on the cap; heights given for the locked position).

**Thirteen more things must be corrected before the parts are drawn** (A-04 to A-16). The ones a founder would meet with the parts in hand:
- The twelve rim screws bottom in their holes before the top ring is down (tap the holes through).
- The silicone tube round the glass does not stay where the sketch shows it. It still holds the glass at every tolerance, with less force than stated, but it either drops beside the glass edge or squeezes out between the top ring and the glass, depending on whether it was wet or dry.
- The basket cannot be clicked on or off by hand: a solid 2 mm cord squeezed all round needs 570 to 1,500 N, not 35 N.
- The nut under the glass can be loosened by hand through either bayonet, and after the first hot use its gaskets no longer hold it at all. It needs a positive lock and a real spring.
- The spanner for that nut does not fit inside the dome.
- Ten walls are thinner than JLC's stated minimum; one is 0.125 mm.
- On a gas flame, with a dome at the small end of its tolerance, the aluminium top ring grows larger than the glass: then only the tube keeps the rim on the dome.
- The flat silicone seat cannot follow a pan under a lid that weighs 14 N. If the seat is a quarter of a millimetre out of flat on average, the rim leaks about 0.75 L/s of the fan's 4.0 (est.); the simulations assumed 0.10 and failed their air-wash test at 1.5. Ask the factory for a flat edge and measure the leak in every test.

**What I confirm as right** is listed at the end of Part 1 and in the summary table of the structured output: the dome's geometry and mass, the height and food-room table, the thread and its anodising allowance, the flow areas, the magnets, the masses, the heat growth, the top ring's strength, the choice of a machined seat ring, PEEK for the nozzle ring.

**What it costs.** The corrections add about 20 to 35 g (web 1.2 mm, lock, wider top ring) and no part that is not already bought, except three set screws. They remove six parts (three pins, the retaining compound's use on them, and with the captive pockets the compound altogether).

---

## Findings

Severity: **blocker** = as dimensioned the part cannot work or an order would be lost; **major** = must be corrected before the CAD or the order, a function or a fit is at risk; **minor** = correct when the document is next edited. Every number is from `P1_r2_lid_check_A_output.txt` unless marked (est.).

### Blockers

| ID | Place | What is wrong | Evidence | Fix |
|---|---|---|---|---|
| **A-01** | Glass drawing M-D01 and the request for quotes: hole B | The hole's wall is drawn parallel to the axis and "Ø92.0 +0.5 / 0" is not located. A lid's hole is cut in the flat blank; after bending its wall is square to the glass (tilted 15.5°) | The hole's diameter differs between its two faces by 1.60 mm (3.0 mm glass), 1.71 (3.2), 2.14 (4.0), 2.25 (4.2). With Ø92.0 taken at the top face the smallest diameter is 90.40 / 90.29 / **89.86 / 89.75**; the nut's collar is Ø90.0 plus a 0.8 band | Dimension the smallest diameter: "92.0 +0.5 / 0 at the inner face; a Ø92.0 plug passes". Draw the wall tilted. Wording in Part 3.3 and 3.4 |
| **A-02** | Nut M-H02, L-slots (4.4) against the ear pins of the cap (4.5) | The horizontal legs are 1.6 high (z -10.6 to -9.0) and the entry legs end at z -9.0; the ear is a Ø2.0 pin whose top is at z -8.6. Section 2.1 claims "0.3 axial clearance" | The pin is 0.4 mm taller than its slot. A slot of 2.3 would leave 0.3 mm of ring above it (the ring ends at z -8.0, 0.5 under the hub). The slot height is CAD V4's, made for a 1.0 mm ear; the author's script checks only the radial fit | Ears machined on the chimney, 2.0 wide × 1.3 high × 1.1 proud (Q1), in the 1.6 slot. One consistent set, to be verified in CAD: hub well ends at z -7.0; ring z -12.0 to -8.3; spokes z -10.5 to -8.0, 3.0 wide; slot floor z -10.8, roof z -9.2, dip to z -11.1; ear underside at z -11.1 when locked |
| **A-03** | Nozzle ring M-C02 on the cap M-C01 (4.5, 4.6, 7.2) | (a) The lock is the bottom of a 0.3 mm dip, but every nozzle dimension is given with the pins on the floor. (b) The snap bead (0.5 wide at the bore's lower edge) meets the end of the relief (z -18.3) after 0.4 mm, not after the "1.1" of the document (1.1 is the land's length). (c) The float table leaves out the three-point lever and the sideways play | Locked, the ring can rise **0.10 mm**. It needs 0.31 mm statistically and 1.05 mm at the worst (document: 0.29 / 0.79). In most builds the ring hangs on its bead, the ribs do not reach the glass and the nozzle is wider than 2.0 mm by up to 1.0 mm, unevenly. Pads when locked: squeezed 0.7 mm, 3.6 N at 60 Shore A (document 1.0 mm, 10 N) | Give every height for the locked state (ear underside at the bottom of the dip). Relief from z -20.4 up to z -17.9; bead 0.3 wide: 1.0 mm of travel upward. Pad squeeze 1.0 when locked. Pockets 4.4 wide (the pad is 3.8 to 4.1 wide when squeezed). Put the lever and the play into table 7.2 |

### Majors

| ID | Place | What is wrong | Evidence | Fix |
|---|---|---|---|---|
| **A-04** | Rim gland and edge tube S3 (4.1, 4.2, 9) | The gland is not a closed triangle: the top ring ends 2.26 mm (square to the glass) short of the glass, and the glass's corner is 2.60 mm from the wall. Both gaps are wider than the flattened tube (2.0 mm) | Computed sections: wet, the tube drops beside the glass edge onto the seat gasket; dry, it rolls up through the gap at the ring's inner edge and stands 1.0 to 3.1 mm above the ring's underside (0.2 to 1.1 mm above the ring's top face with large or thick glass). At the tight end the room above the corner is 13.6 mm² for 15.7 mm² of rubber. Forces are lower than the document's and never too high: ring lifted with 0.12 to 0.59 N/mm, glass held down with 88 to 400 N (60 A). So it holds, but where the tube sits is left to chance and it shows | See "Cures for A-04" below the tables |
| **A-05** | Seat ring bosses and rim screws (4.1, 4.2) | M3 × 10 countersunk through the 2.0 ring reaches 8.0 mm; blind thread 8.0 full, drill 9.0, 0.68 mm of web left | A real M3 head (Ø5.6 to 6.0) sits 0.2 to 0.4 under flush in the Ø6.4 countersink: the screw reaches 8.2 to 8.4 mm and bottoms before the ring sits on the wall. Length tolerance alone is ±0.29 | Tap the twelve holes through into the recess (it is covered by the bonded silicone). Keep M3 × 10 |
| **A-06** | Nut's spokes and bayonet ring under the hub (4.4, 7.3) | 0.5 mm of room at 3.0 mm glass | A 3.0 mm glass at 2.8, sheets at -10 %: 0.21 mm. With the untoleranced spoke top and sleeve end (ISO 2768-m ±0.2 each) or a hard pull on the spanner: -0.14 to -0.19 mm: the nut lands on the hub before it clamps | 1.0 mm or more at 3.0 mm glass: the set of A-02 gives 1.0 (spokes) and 1.3 (ring) |
| **A-07** | Thin walls (4.1, 4.3 to 4.6) | Ten places under JLCCNC's stated 0.8 mm (metal) or 1.5 mm (plastic) | Magnet boss wall **0.125**; pad pocket to skirt bore 0.20; magnet pocket floor 0.30; nut ring over a 2.3 slot 0.30; nut lip edge 0.40; cap land wall at the relief 0.55; hub neck at the thread relief groove 0.59 to 0.70; cap shelf between land and skirt 0.60; seat ring under the tapped holes 0.68; pad pocket to flange edge 0.70; nozzle ring at r 74: 1.30 (document: "1.7 to 2.7") | Magnets: Q2. Land wall inside face to r 67.6. Shoulder of the skirt bore to z -21.4 (shelf 1.0). Pad seat as a ledge open to the outside, or one turned groove (A-13). Hub groove Ø85.8, R3 from z 1.5. Nut lip 0.8. Ring bottom at z -19.4. Bosses tapped through |
| **A-08** | Basket on the cord (4.5, 4.8, 7.5) | A solid 2 mm cord squeezed all round is far stiffer than the document's 0.9 N/mm per mm; its factor for the pull-off force has no basis | O-ring load by Lindley's formula (my section model gives 20 to 45 % more): 0.28 N/mm at the 0.20 squeeze on the plain wall = **130 N radial**, 26 to 78 N to slide the basket; 0.83 to 1.74 N/mm on the bead: **570 to 1,500 N to pass it** (60 A; more at 70 A). Document: 35 N, "a pull of 2 to 5 kg". Also: bead Ø146.5 over the skirt Ø146.4 (0.05 per side, skirt untoleranced); the keys engage the bead only, 0.3 × 0.8 mm | Bead on three arcs of 10 mm only; plain bore line-to-line with the cord (groove bottom Ø143.3): 37 to 99 N to pass (60 A). Skirt Ø146.4 0 / -0.1 or Ø146.0 |
| **A-09** | Clamp nut on soft gaskets (4.4, 11.2 step 7) | No stop, no lock. With a right-hand thread both bayonets' unlocking turns loosen it | Fresh joint: loosens at 2.0 to 4.6 N m; after heat the preload is gone (gaskets grow 0.06 mm into a joint whose elastic squeeze is 0.002 to 0.04 mm): 0.1 to 0.2 N m. A hand puts in 3 to 12 N m (est.). Without preload the hub also turns in the round hole and the drum cannot be unlocked. "A further quarter turn" would need 2,400 N or more | Q6: three M3 dog-point lock screws in lumps on the nut into 12 notches in the sleeve's end; one ring of the 3 × 2 tube beside a narrowed G1 as the spring; witness mark; tighten by torque, not by angle |
| **A-10** | Spanner M-X06 for the nut (4.9, 11.2 step 7) | A flat plate 140 × 140 with a radial 130 mm handle cannot lie on the nut's posts inside the dome | At the posts' height (z -10) the glass is at r 66; the plate's corner is at r 99, the handle at r 200. Holes Ø3.3 over Ø3.0 posts: 0.15 per side for six posts and six laser holes | Nut tool: disc Ø128, six holes Ø3.6, tongue bent 50° downward at r 64. The long flat handle goes on the hub's spanner, above the glass |
| **A-11** | Top ring bore Ø279.2 (4.2) | The glass is kept in the rim by metal only while the ring is cool | Glass minus bore: +1.8 mm nominal; +0.6 smallest glass; **-0.26 at a medium gas flame, -0.56 at the upper bound** (the ring grows 1.2 to 1.5 mm). Then only the tube holds the rim on the dome | Bore Ø278.0: +0.65 at the worst, still 0.67 mm clear of the tightest glass. Check "tube in place" at assembly (Q5) |
| **A-12** | Seat on the pan (4.1 flatness, 9 D) | A flat 2 mm silicone sheet on a rigid ring cannot follow a pan under 14 N. The document checks only the all-round rolling of the ring | S1 squeezes 0.001 mm under the lid; the glass edge gives about 0.1 mm. With the dome at -23.8 Pa (simulations) a mean gap of 0.25 / 0.5 mm leaks 0.75 / 1.3 L/s of 4.0 (est.); the simulations assumed 0.10 for a seated rim and failed their air-wash criterion at 1.5 ("leaky seat") | Ask the factory for an edge flat within 0.5. Measure and report the rim leak in every air test. Keep a sponge-silicone ring (same template) as the experiment (Q3) |
| **A-13** | Nozzle ring's bore on the cap's land (4.5, 4.6, ruling 4) | The plastic ring grows off the aluminium land when hot; the gap is a second outlet under the lip | Share of the fresh air that misses the nozzle (est.): 0.7 % cold; PEEK 6 % at 100 C, 9 % at 138 C; **acetal 25 % at 100 C**. Acetal also grips the land below about 3 C and its bead lets go above 37 C | PEEK for both rings; acetal for cold fit checks only. To close the leak for good: one full ring of the 3 × 2 tube in a turned groove instead of six pads in milled pockets (it seals and springs; price: 35 to 50 N to push the cartridge home instead of 4 to 5 N) |
| **A-14** | Magnets (4.5, 8) | Open-top pockets, held by a compound at its temperature limit; the pocket as drawn has a 0.125 mm wall | A loose magnet (0.095 g) is lifted by any steel within 5 mm with 11 times its weight; with 4.0 or 4.2 mm glass it can leave its pocket in use (2.6 mm of room, pocket 1.7) and pass the guard's Ø4 holes | Q2: pocket from below, closed on top, trapped by the carbon; r 32.1; Hall element to r 32.1, z 11.5 (upper lid) |
| **A-15** | Ear pins (4.5, 2.3 BP-47, BP-49) | Ø2 m6 in H7 through 1.5 mm is a transition fit; anodising and heat move it; the compound is at its limit on gas | 0.008 clearance to 0.008 interference; -0.002 to -0.023 after 5 to 15 µm of coating; 2 µm lost hot. A loose pin falls out when the cartridge is out of the lid | Q1: ears machined on the chimney (same change as A-02) |
| **A-16** | Glass drawing M-D01, other points | Notes printed over each other; C 68.3 against 68.2 in the table; "profile ±1.0" contradicts C ±2.0 and cannot be measured; "C or pencil edge" against a drawn flat edge; "full cap height 72.8" is not the lid's standing height (74.5); flatness 1.0 | Part 3.1, rows D-2 to D-10 | Part 3.3 |

### Minors

| ID | Place | What is wrong, with the evidence | Fix |
|---|---|---|---|
| A-17 | Tube joint (2.2 S3) | The 20 mm plug of 4 mm cord makes a solid spot: about 100 N locally (est.), lifts the ring 0.4 mm between two screws | RTV butt joint over a 10 mm sleeve of the 3 × 2 tube; joint under a screw |
| A-18 | Section 6 | Row "inlet path under the skirt" should read 18.47 (+3.2 %), not 17.90. A section of 11.46 cm² between the bayonet ring's top corner and the sleeve's end is not listed (annulus 13.01). Locked, slot heights are 0.3 larger | Correct the row; chamfer the ring's top outer corner 1 × 45° (12.9 cm²) |
| A-19 | Brim (9 C) | Only a vertical pull is checked (57 MPa: right). Held level by one side the brim sees 106 MPa, 213 with the document's factor 2 (limit 184) | Web 1.2 everywhere (148 MPa); 1.5 for the brim if it will be carried so |
| A-20 | Frame band G7, carbon wrap G8, centring band G6 | The 0.2 deep band groove of 4.7 leaves the 0.8 band loose by 0.1 (the script leaves the groove out). A flat band between two rigid walls is no spring: 0.1 mm of squeeze needs 14 kN all round. The wrapped plug has 0.05 mm of interference on a hand-cored block of ±0.5. G6 lies loose on a collar that turns four times in the hole | Slip fits for G7 and G8 (the basket's ledge holds the frame; three dabs of sealant hold the plug). Bond G6 to the collar |
| A-21 | Section 5 and 11.1 | The smallest food room is 26.8 mm (low and thick dome), not 27.3. A 3.2 mm seat gasket under a dome of nominal height pushes the tube out above the ring. "H" read at the hole's upper edge is 0.2 to 0.5 low | State 26.8; allow S2 3.2 only when the measured height is under 67.3; correct the rule's constant when the hole is defined |
| A-22 | Section 7.6 | Worst Hall margin is 1.5 times (the lock is 0.3 lower), not 1.7; the switch operates from 13° of the 20° turn; at 172 C the magnets lose strength for good | Correct the table; see ruling 7 |
| A-23 | Text | "3.0 mm radial from the wall to the glass corner" (2.60); "two 1.0 mm lips" (1.2 wide, 1.0 deep); "accept 1.2 mm (+25 g)" (+14.6 g); band groove "5.2 wide" at z -26.0 to -21.5 (4.5); "seven decisions, in section 11" (12.2); nozzle ring "1.7 to 2.7 thick" (1.3 to 2.7); "top ring 1.2 mm at the tightest glass" is the gap, the overlap is 0.9 | Edit |
| A-24 | Manufacture | The hub's lugs hide an undercut (turned groove) that the document does not name; bead-blasting one face of the 1.0 web bows it; M3 screws bind in holes anodised 10 µm or more; frame comb bars 1.4 × 2.0 × 125 long; ±0.05 across two set-ups (nut slot floor, ring bottom) is ±0.1 | Part 2 |
| A-25 | Assembly step 7 | "A further quarter turn (90 degrees)" is not possible on flat gaskets (0.375 mm = 2,400 N or more) | Torque, then the lock (Q6) |
| A-26 | Nut spokes; chimney under the guard | Spokes 2.0 × 2.5 reach 120 to 240 MPa at a hard set-down (est.). Chimney top to guard is 0.6 mm with thin glass and thin sheets (document: 1.25 to 2.6) | Spokes 3.0 wide; tell the upper lid |
| A-27 | Top ring countersinks | Ø6.4 lets a real M3 head sit 0.2 to 0.4 under flush | Ø6.0 +0.2 / 0, or accept (the screws are then tapped through, A-05) |

### Cures for A-04 (the edge tube)

Computed for each (60 Shore A; picture `P1_r2_lid_check_A_gland.png`):

(to be written)

---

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
- **Rim screws:** an M3 × 10 countersunk screw reaches 8.0 mm below the 2.0 mm ring and the blind thread is 8.0 deep. A real M3 head (Ø5.6 to 6.0) sits 0.2 to 0.4 under flush in the Ø6.4 countersink, so the screw reaches 8.2 to 8.4 mm: **it bottoms before the ring is down (A-05).**
- Edge not flat by ±0.5: the dome stands on its low points; elsewhere the corner is up to 1.0 above the gasket. Neither S2 nor the tube nor the lid's weight flattens it (Q3, Q4).

### 1c. The edge tube in its gland: the real cross-section

**The gland is not the closed triangle of the document.** The triangle "wall, top ring, glass" needs a top ring that reaches the glass. It does not: its inner edge is at r 139.6, the glass at that height is at r 136.83. Two gaps stay open, and both are wider than the flattened tube (two walls of 1.0 = 2.0 mm):

| Glass | "Squeeze" as the document counts it | Gap between the top ring's inner edge and the glass (square to the glass) | Gap between the glass's outer corner and the wall | Room above the corner (mm²) | Cavity below the corner (mm²) |
|---|---|---|---|---|---|
| Nominal | 28.7 % (document 29) | **2.26** | **2.60** | 21.3 | 7.4 |
| Ø +1 / Ø -1 | 34.4 / 22.9 % | 1.84 / 2.69 | 2.10 / 3.10 | 19.3 / 23.1 | 6.5 / 8.3 |
| 4.2 mm | 34.2 % | 1.86 | 2.60 | 17.7 | 11.2 |
| Edge +0.5 / -0.5 | 32.7 / 24.6 % | 1.98 / 2.55 | 2.60 | 18.6 / 24.0 | 7.6 / 7.1 |
| Tightest (Ø +1, 4.2, edge +0.5) | 43.9 % (document 44) | 1.16 | 2.10 | **13.6** | 10.2 |
| Loosest (Ø -1, 3.0, edge -0.5) | 18.9 % (document 19) | 2.98 | 3.10 | 26.0 | 8.1 |
| S2 of 3.2 mm under a nominal dome | 41.5 % | 1.34 | 2.60 | **13.3** | 8.2 |
| Hot, gas upper bound, loosest glass | 12.3 % (document 12) | 3.45 | 3.68 | 28.2 | 9.9 |

The tube's rubber is 15.7 mm² (28.3 mm² with its bore). **Is there room for the rubber?** At nominal yes, with the bore squeezed from 12.6 to about 6 mm². At the tight end no: 13.6 mm² of room for 15.7 mm² of rubber, which does not compress. The rubber must leave through one of the two gaps.

**Where it goes and where it bears (computed sections; picture `P1_r2_lid_check_A_gland.png`).**
- **Slippery (wet or soapy, no friction):** the top ring pushes the tube down the wedge between glass and wall, past the glass's outer corner, into the 2.6 mm gap, until it **lies on the seat gasket beside the glass edge**, wrapped round the corner. It bears on the glass face only 0.8 to 2.7 mm above the sharp corner (that is on and just above the arris), on the ground edge face, on the wall over 2.7 mm, on the top ring over 0.8 mm, and on S2.
- **Dry (friction 0.3 or 0.6, both computed):** the tube cannot slide down. The top ring covers only its outer 58 %, so the inner part rolls **up through the gap between the top ring's inner edge and the glass** and stands 1.0 to 3.1 mm above the ring's underside. With large or thick glass, or a 3.2 mm seat gasket, it stands 0.2 to 1.1 mm **above the top face** of the 2.0 mm ring. It bears on the glass 2 to 6 mm above the corner and on the ring's inner lower edge.
- So the document's check "the tube bears on the glass above the arris, 1.4 mm clear" and its limit "usable to about 55 % squeeze" describe neither state.

**Forces (per mm of circumference; multiply the model's value by the shear modulus: 0.82 / 1.20 / 1.84 MPa for 50 / 60 / 70 Shore A, est. ±15 %).**

| | Model, per MPa | 60 Shore A | 70 Shore A | Document |
|---|---|---|---|---|
| Force that lifts the top ring, nominal glass | 0.20 to 0.21 | 0.24 to 0.25 N/mm = **213 to 220 N in all** | 0.37 to 0.38 N/mm = 326 to 337 N | 0.42 N/mm, "370 N in all (240 to 560)" |
| The same over every glass tolerance | 0.10 to 0.50 | 0.12 to 0.60 N/mm | 0.18 to 0.91 N/mm | 0.27 to 0.64 N/mm |
| Glass pushed down, nominal | 0.12 (tube down) to 0.21 (tube up) | 122 to 215 N in all | 186 to 329 N | "370 N holds the glass down" |
| Glass pushed down, least (4.0 mm glass, tube down) | 0.083 | 87 N | 134 N | - |
| Glass pushed inward (this centres it) | 0.25 to 0.32 | 0.30 to 0.38 N/mm | 0.47 to 0.59 N/mm | - |
| Pull in one screw (the tube acts 6 mm inboard of the screws: lever 2.6) | | 50 N nominal, 120 N at the most | 76 N nominal, 185 N at the most | 30 to 47 N |

- **What closes the ring:** 0.1 to 0.9 N/mm, 105 to 810 N in all over hardness and glass; the curve rises smoothly from first touch (ring 3.57 mm high: document 3.6) with no peak above the closed value. Twelve M3 screws close it easily at every glass.
- **At which glass does the ring no longer close, or the tube no longer touch?** Neither happens inside the allowed tolerances, and not with the hot gland either: at the loosest glass with the ring at 245 C the tube still pushes the glass down with 0.10 N/mm per MPa (105 N at 60 Shore A). The tube would stop touching only with a dome 5 mm smaller in diameter. The reason is not the one the document gives: the tube escapes instead of being squeezed harder, so the force stays near 0.2 N/mm per MPa whatever the glass.
- The author's formula (thin ring × 1.5, E 4.5 MPa) gives forces 1.2 to 1.7 times mine for the same hardness. Between flat plates a 6 × 4 tube is 28 % softer than the thin-ring formula with the plane-strain modulus (its wall is 0.4 of its mean radius), as Roark's thick-ring correction also says.

**Verdict.** As a spring the tube is sound and gentler than the document says: the glass is held and centred at every tolerance, and the ring always closes on metal. As a design it is not finished: where the tube ends up depends on whether it was dry or wet when the ring went on, it will differ round the circumference, and with the larger or thicker domes it shows above the ring. The gap between ring and glass also leads into a cavity that cannot be cleaned without taking twelve screws out. Finding A-04 gives the cures.

**The tube's joint.** A 20 mm plug of solid 4 mm cord makes the tube solid there. A solid Ø6 section squeezed like the tube pushes with about 100 N on 20 mm (est.) and lifts the top ring 0.4 mm if it lies between two screws; at the tight end it does not fit at all. Join the ends with RTV only, over a 10 mm piece of the soft 3 × 2 tube as an inner sleeve, and put the joint under a screw (A-17).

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

The plastic ring grows off the aluminium land when hot. For PEEK that is a known, moderate loss; for acetal it is a second, uncontrolled outlet under the lip (finding A-13).

**Can the ring cock or jam?** No. On its land it is a washer on a spigot: guided length 1.1 mm on Ø137.7 (length to diameter 0.008). Such a ring can only bind by tilting if its clearance on the diameter is under L² / 2D = 0.005 mm; it has 0.14 to 0.20. Heat only opens the fit (PEEK: 0.46 at 100 C). Cold closes it: PEEK still has 0.07 at -20 C; **acetal grips the land below about 3 C** (-0.04 at 0 C). The snap bead (0.20 of interference at 20 C) no longer holds a PEEK ring above about 82 C or an acetal ring above about 37 C: a warm ring lifts off the cap freely when the cartridge is out (harmless, but the bead is not a hot retainer).

**Thin places** in the cap and the ring: see finding A-07.

### 1e. The bayonet

| Check | Mine | Document | |
|---|---|---|---|
| Ear pin Ø2.0 on the floor: underside / top | z -10.6 / **-8.6** | underside -10.6 | |
| Horizontal leg of the L-slot | z -10.6 to **-9.0**: 1.6 high | 1.6; "0.3 axial clearance" | **The pin is 0.4 mm taller than the slot (A-02)** |
| Entry leg | open up to z -9.0 | | The pin cannot rise to the floor's level in it |
| Radial: pin over the floor / tip to slot bottom / ring bore to chimney | 0.85 / 0.25 / 0.25 | the same | Right |
| Play of the chimney in the well (bore H9 on shaft f8) | up to 0.275 per side | "0.2 per side" | With it the cartridge can sit 0.33 off centre in the ring: one pin's tip then rubs the slot's bottom (-0.08) and another has 0.53 of engagement |
| Entry leg width; arc of the 20° turn | 6.2 mm; 12.5 mm | | Right for a Ø2 pin or a 2 mm ear |
| What holds it locked | The pads and the weight press the pins into the 0.3 mm dip: 7.3 N in all with the pads at 5 N. Torque to climb out 0.2 to 0.4 N m; the dip alone resists 0.02 to 0.1 N m | "the same 10 N holds the pins in the detent" | Holds against nothing but its own friction; enough, because nothing turns the cartridge in use. With the pads gone: 0.06 to 0.12 N m |
| Axial play | none (the pin does not fit); 0.3 once the slot is corrected | 0.3 | |
| Loads on the three pins | 6.8 N each from the pads at their highest plus weight; 38 N each at a hard set-down (50 g mean), 76 N at the peak (est.) | 1.9 MPa shear | Pin shear 2 to 24 MPa, bending 6 to 66 MPa; edge pressure in the 1.5 mm wall 15 to 170 MPa; **spoke root 120 to 240 MPa at the peak** (yield 276): make the spokes 3.0 wide |

The cartridge is 0.3 mm lower when locked than the position for which the document gives the nozzle ring, the pads, the posts and the magnets, because the lock is the bottom of the dip, not the floor. This is counted in 1d and 1g.

### 1f. Flow areas against CAD V4 (cm², 3.0 mm glass)

| Section | CAD V4 | Document | Mine | |
|---|---|---|---|---|
| Shadow gap at the drum foot | 18.93 | 19.51 | 19.55 | +3.3 % against V4. Right; V4's number is reproduced with its 0.16 mm frit (18.93), and a foot at z 0.14 gives 18.97 |
| **Inlet path under the skirt** | 17.90 | 17.90 ("0") | **18.47** | The narrowest place is between the foot's inner corner and the glass: it loses the same frit (+3.2 %). V4's 17.90 is reproduced with the frit (17.86) |
| Under-deck channel at r 42 | 17.15 | 17.15 | 17.15 | Right |
| Hub annulus net of 6 ribs | 13.17 | 13.01 | 13.01 | Right |
| Slot inlet at r 42 net of 3 spokes | 17.15 | 17.00 | 17.00 | Right; 17.55 / 19.75 / 20.30 at 3.2 / 4.0 / 4.2 mm, as the document |
| Slot at the posts | 21.98 | 21.98 | 21.98 | Right |
| Slot upstream of the lip | 19.08 | 19.08 | 19.08 | Right |
| Air-wash nozzle | 9.25 | 9.13 | 9.13 | Right (the gap square to the glass is 1.79 mm; V4 counts the vertical 2.00 too) |
| Basket cone | 12.67 | 12.89 | 12.89 [DN]; 13.0 by my count of 116 slots | Right |
| Dish plenum; flange plenum | 30.01; 14.61 | 28.34; 14.61 | 28.34; 14.61 | Right |
| Clean plenum entry; under the mouth | 15.03; 15.52 | 15.03; 15.52 | 15.03; 15.41 | Right (0.7 % on the mouth from my reading of the profile) |
| Carbon face | 34.21 | 33.91 | 33.91 | Right |
| **Not in the table:** between the bayonet ring's top corner (r 37.4, z -8.0) and the sleeve's end (r 42, z -7.0) | - | - | **11.46** (12.46 at 4.2 mm) | The ring stands 0.8 mm into the annulus's outlet, 1.0 below the sleeve: a section 12 % under the annulus. Still over the nozzle's 9.13. Chamfer the ring's top outer corner 1 × 45° or end the ring at z -8.5 (13 % becomes 9 %) |

Roof step at the nut's lip 1.15 and slot height there 7.7: right. When locked, every slot height over the cap is 0.3 larger than the table (slot inlet 17.8 cm²).

### 1g. The magnets' field at the Hall element

Axial field of a uniformly magnetised cylinder summed loop by loop with elliptic integrals (it equals the closed form on the axis: 20.57 mT at 4.05 mm). N42SH: 1.30 T at 20 C, -0.12 % per K. The switch operates at 4.0 mT at the most and releases at about 1.2 mT at the least (the release point is UNCONFIRMED, as the document says).

| Case | Gap | Off axis | Mine (mT) | × 4.0 mT | Document |
|---|---|---|---|---|---|
| 3.0 mm, cold, pins on the floor (the document's nominal) | 4.05 | 0.5 | 20.0 | 5.0 | 20.1, 5.0 × |
| The same, **locked in the dip (0.3 lower)** | 4.35 | 0.5 | 17.0 | 4.2 | - |
| 3.0 mm worst (0.5 further, 1.2 off, 125 C), locked | 4.85 | 1.2 | 10.4 | 2.6 | 12.4, 3.1 × |
| 4.0 mm worst, locked | 5.91 | 1.2 | 6.6 | 1.6 | 7.5, 1.9 × |
| 4.2 mm worst, locked | 6.12 | 1.2 | **6.0** | **1.5** | 6.9, 1.7 × |
| 4.2 mm worst, the document's way (no dip) | 5.82 | 1.2 | 6.8 | 1.7 | 6.9 |
| Asked position (r 32.75, z 11.7): 3.0 / 4.2 worst, locked | 4.35 / 5.62 | 0.7 | 14.5 / 7.9 | 3.6 / 2.0 | 4.3 × / 2.2 × |
| Unlocked: magnet 11.37 mm to the side | 4.05 | 11.4 | -0.37 (-0.46 with thin glass) | inside ±1.2 | under 0.6 |

- The document's fields are right to 1 % for its own cases. Its worst cases leave out the 0.3 mm of the dip: the true worst margin is **1.5 times**, not 1.7.
- The switch already operates when the cartridge is 13° of its 20° turned (the field passes 4.0 mT at 7° from the lock) and releases at 10°. It proves "present and mostly turned", not "in the detent".
- Heat: the field falls reversibly to 87 % at 125 C and 84 % at 150 C. At the 172 C assumed for the exhaust on gas a disc of this shape passes the knee of the grade and is partly demagnetised for good (est.): more than the document's "a few per cent per excursion". The firmware's stop keeps it below.

### 1h. Masses (density × my own volume from the profiles)

| Part | Mine (g) | Document (g) |
|---|---|---|
| Seat ring M-D02 | 148.0 | 147 |
| Top ring M-D05 | 54.7 | 56 |
| S1 / S2 / tube S3 / screws and RTV | 84.8 / 16.0 / 16.6 / 8.3 | 85 / 16 / 17 / 9 |
| **Rim** | **328.3** | **328** |
| Hub M-H01 | 35.6 | 37 |
| Clamp nut M-H02 | 46.8 | 44 |
| Cap with chimney M-C01 | 77.9 | 78 |
| Nozzle ring (PEEK) | 7.2 | 7 |
| Frame M-C04 | 18.2 | 18 |
| Basket M-K01 (from the [DN] profile) | 65.9 | 68 |
| **Lower lid without glass** | **652.6** | **651** |
| **With 3.0 / 3.2 / 4.0 mm glass** | **1,182 / 1,216 / 1,353** | **1,180 / 1,214 / 1,352** |

The document's masses are right (0.1 %). Stock: the seat ring is 4.0 % of its plate, the cap 3.8 % of its bar. A web of 1.2 mm everywhere costs +14.6 g (the document says +25 g; the land is 1.2 already).

### 1i. Strength and stiffness

| Check | Mine | Document | |
|---|---|---|---|
| Brim, twice the lid's weight at the edge (the document's case) | 57 MPa, 0.23 mm | 57 MPa, 0.23 mm | Right |
| Brim, **lid held level by one side** (the hand also carries 2.1 N m) | 106 MPa; **213 MPa with the same factor 2** (limit 184) | not checked | At 1.2 mm: 148; at 1.5 mm: 95 (A-19) |
| Top ring between two screws (span 77 mm) | Roof load 0.25 to 0.38 N/mm (60 to 70 Shore A, computed section): sag 0.04 to 0.07 mm, 16 to 25 MPa | 0.11 mm, 41 MPa with 0.64 N/mm | Better than the document |
| Screw pull | 50 to 76 N: the tube pushes 6 mm inboard of the screws, so the ring levers on the bosses' outer edge (factor 2.6) | 30 to 47 N | Higher, still nothing for an M3 |
| M3 in 6061, 6 mm engaged | strips at about 6 kN; the A2-70 screw breaks at 3.5 kN | "over 1,500 N" | Right |
| Seat ring section, bending out of plane | I = 264 mm⁴ | 248 | +6.5 % (I count the land step and the wall from the web) |
| Rolling of the ring under the lid's weight (all round) | 0.004 to 0.008 mm at the edge | 0.004 to 0.009 | Right |
| **Waviness (what the document does not check)** | Twist constant J = 19 mm⁴. A two-wave warp gives 25 mm per N/mm (ring alone), 7 mm per N/mm with the top ring acting as one. 0.5 mm of two-wave warp is flattened by 0.02 to 0.07 N/mm: 1.3 to 4.3 times the lid's weight; a three-wave warp needs 18 to 64 times | - | The tube (0.14 to 0.25 N/mm) flattens the ring onto the glass; the lid's weight flattens nothing (Q3) |
| Thread M87.6 × 1.5 | Loosest fit, shortest engagement (3.2 mm): strips at about 57 kN; clamp under 1 kN | 3.4 turns | Right |
| Hub's well on six ribs | 2.7 MPa for a 50 N side push, 5.4 MPa for 100 N down | "no load but the seal" | Right |
| Cap's 1.2 mm cone under the pads | 0.04 mm and 7 MPa at 18 N (flat-plate bound); 0.18 to 0.37 mm and 35 to 70 MPa at a hard set-down | "stiff enough" | Right |
| Spokes of the nut at a hard set-down | 120 to 240 MPa | - | Make them 3.0 wide (A-26) |

### 1j. Heat growth

| Case | Mine | Document |
|---|---|---|
| Gland opens: induction (ring 110 C, glass 95 C) / gas medium (200 / 150) / upper bound (245 / 150) / high flame (300 / 210) | 0.20 / 0.43 / 0.58 / 0.69 mm | 0.20 / 0.43 / 0.58 / 0.69 |
| Fast heating (ring 150, glass 60) / cooling (ring 60, glass 140) / cold store -20 | +0.38 / -0.02 / -0.08 | - |
| **Glass corner under the top ring** (0.90 cold) | 0.70 induction; 0.47 gas; 0.32 upper bound. **With the smallest glass and the ring at +0.1: 0.10 / -0.13 / -0.28** | "1.2 mm at the tightest glass" (that is the gap, not the overlap) |
| Hub and nut in the hole (1.00 radial) | 0.92 on gas; 0.81 with the hub at 250 C and the glass at 150 C; the 0.8 band still has 0.09 / is squeezed 0.04 | "1.0 mm" |
| Gaskets in the clamp | They grow 0.04 to 0.06 mm more than the 5.25 mm of aluminium round them (80 to 115 K): three times the clamp's elastic squeeze | - |
| PEEK / acetal ring on the land (0.20 on the diameter at 20 C) | PEEK: 0.07 at -20 C, 0.46 at 100 C, 0.58 at 138 C. Acetal: **-0.04 at 0 C (grips)**, 1.15 at 100 C | "0.3 mm on Ø152 over 100 K" |
| Cord on the basket | +0.06 mm of squeeze per 100 K (both parts aluminium) | "heat does not change it" |

The ring never squeezes the glass: the gland closes by 0.08 mm at -20 C and never comes near the 2.6 mm between wall and glass.

### What I recomputed and found right

| Item of the document | My number | Document |
|---|---|---|
| Sphere, edge points, slopes | centre 165.735 below the hole plane; corners (140.50, -66.519) and (138.049, -68.250); 54.77° and 15.51° | the same |
| Glass mass | 528.9 / 563.4 / 700.7 / 734.8 g | 529 / 563 / 701 / 735 |
| Hole to diameter | 0.327 (0.330 at the worst) | 0.327 |
| Seat plane, height, food room for the eleven glass cases | within 0.05 mm of the document | section 5 |
| Tallest lid with a head at the 128 target | 132.1 mm | 132.1 |
| Highest head top that stays under 133.0 with any glass | z 55.9 | z 55.9 |
| Nut travel 3.0 to 4.2 mm, thread engaged | 1.25 mm; 6.40 mm (4.3 turns) and 5.15 mm (3.4 turns) | the same |
| Hole 1 mm off centre | 0.33°, ±0.43 mm at r 74 | 0.33°, ±0.4 |
| Gland's inscribed circle and its "squeeze" | 4.28 mm; 18.9 to 43.9 % | 4.28; 19 to 44 % (the number is right; what it describes is not, A-04) |
| Ring stands on the round tube before the screws are tightened | 3.57 mm | 3.6 |
| Nozzle gap on other glass | 2.000 / 1.999 / 2.032 | 2.000 / 1.999 / 2.031 |
| Float terms the document lists | 0.79 worst, 0.29 statistical | 0.79 / 0.29 (but terms are missing, A-03) |
| Flow areas | 14 of 15 rows within 0.7 % | section 6 (skirt row apart, A-18) |
| Field at the Hall element, the document's own cases | 20.0 / 6.8 mT | 20.1 / 6.9 |
| Masses | rim 328.3 g; lower lid without glass 652.6 g | 328; 651 |
| Brim under twice the lid's weight at its edge | 57 MPa, 0.23 mm | 57 MPa, 0.23 mm |
| Rolling of the ring on the 12.5 in pan | 0.008 mm | 0.009 |
| Top ring between screws | sag 0.04 to 0.07 mm with the computed loads | 0.11 mm (it has more margin than stated) |
| Gland opening with heat | 0.20 / 0.43 / 0.58 / 0.69 mm | the same |
| Tube still pushing with the loosest glass at the gas upper bound | yes: 0.10 N/mm per MPa | "still holding" |
| Thread strength; M3 strength | strips at 57 kN or more; M3 at 6 kN (the screw breaks first at 3.5 kN) | "over 1,500 N" |
| Anodising allowance on the thread | 0.10 per part leaves 0.13 to 0.21 mm of least clearance for coatings of 25 to 5 µm | 0.10 |
| Collar never meets the hub flange | 1.46 mm at the worst | "never touching" |
| The ring cannot jam on its land | binding would need under 0.005 mm of clearance; it has 0.14 to 0.20 | "0.1 per side" |
| Cap's 1.2 mm cone under the pads | 0.04 mm at 18 N | "stiff enough" |

## Every difference between my numbers and the author's (over 1 % or 0.05 mm)

The script's last section compares 47 quantities and 11 tolerance cases. All others agree within 1 % and 0.05 mm.

| Quantity | Mine | Author | Why |
|---|---|---|---|
| Seat ring section, second moment of area | 264 mm⁴ | 248 mm⁴ | I count the 0.2 mm land step and take the wall from the web (8.68 high), the author from the land. No consequence |
| Food room, lowest dome (3.0, C -2, Ø -1) | 27.36 mm | 27.31 mm | "2 mm low" is taken on the drawing's C (edge plane) by me, on the outer corner by the author |
| Height and food room for C +2, C -2 and the two combined cases | 129.98 / 31.95; 126.02 / 28.05; 131.37 / 32.07 | 130.00 / 32.00; 126.00 / 28.00; 131.39 / 32.12 | The same definition; 0.05 mm at the most |
| Force that lifts the top ring (60 to 70 Shore A) | 213 to 337 N | "about 370 N" (240 to 560) | Computed section against a thin-ring formula × 1.5 with E 4.5 MPa. The tube is a thick ring and it leaves the gland instead of being squeezed in it |
| Pad preload at 1.0 mm (60 Shore A) | 5.2 N; 3.6 N at the true 0.7 mm | 10 N | Computed section against a thin-ring formula × 1.3 with E 4.5 MPa |
| Clamp force of the nut at 4 N m | 80 to 115 N dry (230 N greasy) | 228 N | The nut turns on silicone at r 54, not on a washer with "nut factor 0.2" |
| Basket pull-off | 570 to 1,500 N as drawn | 35 N | O-ring load by Lindley against 0.9 N/mm per mm and an unexplained factor of 0.225 |
| Ring's travel upward | 0.40 mm (0.10 when locked) | "1.1" | The document quotes the land's length |
| Worst Hall margin | 1.5 × | 1.7 × | The dip of 0.3 mm |
| Flow, inlet path under the skirt | 18.47 cm² | 17.90 cm² | The frit that P1 does not have |
| Flow, clean plenum under the mouth | 15.41 cm² | 15.52 cm² | 0.7 %: my reading of the profile between two given points; under the threshold |
| Mass of the nut | 46.8 g | 44 g | +6 %: posts, spokes and ring counted from the stated sizes |
| Web 1.2 everywhere | +14.6 g | "+25 g" | The land is 1.2 already |

---

## Part 2. Manufacture at JLC, part by part

**What R1 knows and what it only remembers.** Seen in search results by R1: JLCCNC machines aluminium, POM, PC, PMMA; maximum size 950 × 560 × 120; minimum wall about 0.8 mm in metal and 1.5 mm in plastic; ISO 2768-m by default, ±0.05 routine and ±0.02 the best "geometry permitting"; sheet metal 5052 and 304 from 0.5 to 6 mm, holes at least 1 mm and half the thickness. **From memory only (UNCONFIRMED):** the metal grades (6061), turning, anodising and its thickness, bead blasting, PEEK stock, thread callouts, inside-corner rule, lead time, laser tolerance, countersinking and bending of sheet. Nothing below was confirmed with JLC; no web search was made for this check.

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

A flat ring Ø302 / Ø279.2 × 2.0. Machining it from 3 mm plate down to 2.0 warps it; **laser-cut 5052 sheet 2.0 mm** with twelve countersinks is the right process (countersinking of sheet at JLCCNC: UNCONFIRMED; if refused, the founder cuts them with a 90 degree countersink in a drill: 6.4 mm, twelve times, aluminium). Callouts: inner edge R0.3 below and 0.6 × 45 degrees above; 12 × Ø3.4 on Ø294.0, countersunk 90 degrees to Ø6.4 +0.2 / 0 (the head of an ISO 10642 M3 is 5.5 to 6.7 across: flush or 0.2 under); flat within 0.5 (it is screwed down). JLC will ask nothing if the countersink is accepted. Bore Ø279.2: see Q5 before it is released.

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

Turned on both sides, then milled between the twelve ribs. The rib tops and the lip crest are cut in one set-up, so 2.00 ±0.05 between them is realistic. The bottom face is cut in the other set-up: ±0.1 to the rib tips (the document says ±0.05). The section is 1.3 mm at r 74, not "1.7 to 2.7": under the 1.5 mm plastic minimum; lower the bottom face by 0.2 or accept. The snap bead is not an undercut if the bore is finished from both sides. A ring Ø152 with a section of 2 × 6.6 mm is limp; it springs 0.1 to 0.3 mm out of flat when released, which the pads press out (0.4 N flattens 0.1 mm over a quarter of the ring). PEEK stock at JLCCNC is UNCONFIRMED. JLC will ask: "thin part, flatness not guaranteed". Callouts: rib tops on sphere R 169.0 through a point 2.00 ±0.05 above the crest at Ø151.0; top edges of the ribs R0.5; bore Ø137.80 +0.05 / 0 (acetal ring: Ø138.00); "flatness 0.3 restrained"; no burr on the crest.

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

**So 0.10 per part is right, and generous enough even for a 25 µm coat.** The loosest pair then has 0.60 mm of play on the pitch diameter before tightening (0.30 per side) and 0.51 mm of flank overlap left of 0.81: it strips at about 57 kN with the shortest engagement, against a clamp load under 1 kN. **Leave the threads anodised, not bare:** bare 6061 on bare 6061 is the pair most likely to gall; masking a Ø88 thread costs extra and leaves an edge. Put a film of food-grade silicone grease on the thread at every assembly (the document names it as a remedy; make it a step). Ask for a coating of 5 to 10 µm, not a hard anodise.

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

Turning of parts of Ø111 to Ø152 at JLCCNC is UNCONFIRMED (R1 has turning from memory only). Every one of these parts turns 92 to 97 % of its stock into chips: the prices in the document's table 2.1 are driven by machine time, and the cap (four to five set-ups) and the nut (undercut, 3-D milled roof) will be at the upper end.

---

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
| M-D05 top ring | Bore Ø279.2 (overlap on the glass corner, Q5) |
| M-X07 dome gauge, M-X03 templates B to D | Arc radius and height step; the template radii if the hole or edge differ |
| Upper lid (not this document) | The drum foot's height over the glass (shadow gap), and the lid's height through C |
| Not affected | Frame, basket, mesh retainer, filter tools, spanners |

---

## Part 4. The lead's questions

### Q1. The three bayonet ears (Ø2 m6 pins in H7 holes through a 1.5 mm wall)

**The fit.** Pin Ø2 m6 is +0.002 to +0.008; hole Ø2 H7 is 0 to +0.010. The pair runs from **0.008 mm of clearance to 0.008 mm of interference**: a transition fit, a coin toss per pin. Over the 1.5 mm of wall an interference of 0.008 holds about 250 N and 0.003 about 90 N (est., friction 0.15); a clearance holds nothing. Two things move it further:
- Anodising after the hole is cut makes the hole 0.005 to 0.015 smaller: the fit becomes 0.002 to 0.023 of interference, and the pin scrapes the oxide out of the hole as it is pressed in.
- Hot, the aluminium hole grows 0.002 more than a stainless pin (150 K): the lightest fits let go.

**What holds a pin if the compound fails.** Inward: the carbon's wrap (the pin stands 0.4 into the bore). Outward, with the cartridge locked in the lid: the slot's bottom after 0.25 mm. Outward, with the cartridge in the hand or in the sink: nothing. A loose pin weighs 0.07 g and drops out; the cartridge then hangs on two ears. The compound is rated to about 180 C against 172 C assumed on the exhaust side on gas.

**The choices compared.**

| Ear | Adhesive? | Can it come out? | Who does what | Problem | Verdict |
|---|---|---|---|---|---|
| As drawn: m6 pin in H7 | Yes | Yes | JLC reams three radial holes on a fourth axis; founder presses and glues | Fit not controlled through the anodising; H7 on Ø2 is tighter than JLC's stated best | No |
| True interference (s6 pin or a smaller hole) | No | Unlikely | Special pins or a 0.01 mm hole band | No standard s6 pin; cannot be held through anodising | No |
| Grooved or knurled pin Ø2 | No | By friction only | Plain drilled hole H11 | Shortest standard length 4 mm or more (UNCONFIRMED): 1.4 mm stands into the carbon; only 1.5 mm of grip | No |
| Slotted spring pin Ø2 × 4, stainless (ISO 8752) | No | By friction only; works hot and cold | Plain drilled hole Ø2.0 H12; founder presses it in with pliers | 4 mm is the shortest (UNCONFIRMED): ploughs the carbon's wrap; the ear is a split tube with chamfered ends on a 0.85 mm engagement | Second choice |
| Headed pin or rivet from inside | No | No | Founder upsets a rivet | The head (Ø3.5 × 1.2) sits where the carbon is (0.05 mm of room); no tool can counterbore inside a Ø67.5 bore; riveting on a 1.5 mm tube | No |
| Screw from inside | No | No, if it has a head | M2 cheese head, 3.75 threads in the wall | Head in the carbon's space; the ear is a thread that files the slot floor. A headless M3 dog-point (dog Ø2.0 × 1.5 as the ear) avoids both but only friction stops it unscrewing | Third choice (dog-point with a nylon patch) |
| **Ears machined on the chimney** | **No** | **No** | **JLC: an end mill runs round the chimney's foot in the top-side set-up (reach 19 mm, outside corners only). Founder: nothing** | Aluminium on aluminium | **Recommended** |

**Recommendation: three ears machined on the chimney, 2.0 wide (tangential), 1.3 high, 1.1 proud, lower corner R0.3.** It removes the pins, the compound, its cure, the three H7 holes and the fourth-axis set-up. It also fits the 1.6 mm slot that the document already draws, which the Ø2 pin does not (finding A-02), and it lets the bayonet ring end at z -8.5, which doubles the room under the hub (finding A-06). The worry behind the pins was aluminium sliding on aluminium. Here the load is 2.4 N per ear on about 2 × 0.85 mm (1.4 MPa) for 20 degrees of turn per fitting, anodised on anodised: the same pairing as the hub's thread and the chimney in the well, at a small fraction of the thread's load. At a hard set-down (76 N per ear, est.) the ear sees 29 MPa in shear and 95 MPa in bending against a yield of 276. A trace of food-grade silicone grease on the three ears at each cartridge change is enough.

### Q2. The three magnets

**Pull of nearby steel on a loose magnet (est., dipole and its image; order of magnitude).** The magnet weighs 0.095 g (0.93 mN).

| Steel | Pull | Times its weight |
|---|---|---|
| The motor's steel bell, about 20 mm away | 0.04 mN | 0.04 |
| The stainless guard 1.25 to 2.6 mm above (304 is weakly magnetic after laser cutting) | 0.5 to 8 mN | 0.6 to 9 |
| A steel face 5 mm away (a knife, a spoon, the pan, a steel sink) | 10 mN | 11 |
| A steel face 2 mm away | 400 mN | 430 |
| Touching steel | about 2 N | about 2,400 |

**Can a loose magnet leave its pocket?**
- **In handling and washing: yes.** The pocket is open at the top. Turned over, the magnet falls out; any steel within 5 mm lifts it out. It then lies in the sink, on the pan or in the food.
- **In use with 3.0 mm glass: no.** The guard is 1.25 mm above the chimney; the magnet can rise 1.35 mm, is 1.59 thick, and stays 0.35 deep in a pocket of 1.7. The motor's bell pulls with 4 % of its weight.
- **In use with 4.0 or 4.2 mm glass: yes.** The chimney is 2.3 to 2.5 mm under the guard; the magnet can rise 2.6 mm, clear its pocket and lie on the carbon or under the guard. The guard's Ø4 holes pass a Ø3.18 magnet; the wheel is above.
- Heat: at the 172 C assumed on gas a disc of this shape passes the knee of N42SH and loses strength for good (est.); at 150 C it does not. The firmware's stop keeps it below.

**The pocket as drawn cannot be made**: Ø3.25 at r 32.75 in a boss that ends at r 31.0 leaves **0.125 mm** of wall inside and a 0.30 mm floor (finding A-07).

**A captive design without adhesive (tool access checked):**
- The pocket is cut **from below**, closed on top, and the carbon plug (pushed up against the bosses, as now) traps the magnet.
- The cutter (Ø3, reach 21.7 mm = 7.2 diameters, acceptable in aluminium for a pocket this small) comes up the Ø67.5 bore. It can only stand at **r 32.1 or less** (pocket tangent to the bore); at the document's r 32.75 it would have to cut a 0.6 mm flute up the whole bore.
- Boss from the bore to r 29.7 (0.8 of wall), 5.5 wide, z 5.75 to 8.25; pocket Ø3.25 × 1.7 from below; **roof 0.8**. The carbon block is trimmed to 19.5 mm (it is cored by hand anyway). Magnet face at z 7.45.
- The price is field: the magnet is 0.7 lower and 0.65 further in. With the Hall element left where it is (r 33.25, z 12.2) the worst case with 4.2 mm glass is 4.2 mT against the 4.0 mT operate point: **not enough**. With the element moved to **r 32.1, z 11.5** it is 6.4 mT (1.6 times), as good as today's 6.0 mT (1.5 times). So this design needs the upper lid to move the Hall element; that belongs to ruling 7.
- If the Hall element cannot move: keep r 32.75, let the cutter leave three shallow flutes (3.3 wide, 0.63 deep, 0.87 of chimney wall left; the carbon's wrap bridges them), roof 0.3 with a Ø1.0 hole in it for pushing the magnet out: 5.6 mT (1.4 times). The 0.3 roof is under JLC's minimum and must be agreed.
- Rejected: a staked rim (a punch next to a brittle magnet on a 1.5 mm tube, in hard anodised metal); a retaining ring in a groove above the magnets (one more part, 0.6 mm more gap); a pocket from the side (the boss is only 2.0 high).
- When the carbon is changed the magnets come down with it: the guide must say "hold the cap chimney-up".

### Q3. The seat ring's 1.0 mm web

**Distortion after machining (est.).** 96 % of a 12 mm plate is cut away to leave a 1.0 mm membrane 41.5 wide and 329 across with one 8.7 mm wall. Expect 0.5 to 1.5 mm out of flat in the free state, mostly as a two-wave (saddle) warp, more if one face is bead-blasted. The ring cannot resist that warp: as an open section it has a twist stiffness of J = 19 mm⁴ only, and a two-wave warp of 0.5 mm is flattened by 0.02 N/mm, about the weight of the lid.

**Will JLC accept it?** 1.0 mm is over their stated 0.8 mm minimum (R1, seen), so the wall check passes; the reviewer will warn about deformation and refuse to guarantee a free-state flatness. That is acceptable, because the free state does not matter: screwed to the top ring and clamped to the glass by the tube (0.14 to 0.25 N/mm, computed) the ring takes the shape of the **glass edge**.

**What the lid does on a pan if the seat is 0.5 mm out of flat.**
- The 2 mm silicone does not help: under a pan rim 3 mm wide it has a stiffness of 11 N/mm² per mm of rim; the lid's 14 N would squeeze it 0.001 mm.
- The glass does not help: its edge gives about 0.1 mm under the lid's weight on two high points (est.).
- So the lid stands on two or three high points and the rest is a gap. The simulations have the dome at 23.8 Pa below the room (`analysis/cfd/fix/fix_final.md`). At that pressure a mean gap of 0.25 mm leaks about **0.75 L/s** of the fan's 4.0 L/s and 0.5 mm about **1.3 L/s** (est.). The simulations assumed 0.10 L/s for a seated rim, which is a mean gap of 0.03 mm; their "leaky seat" case, in which the air-wash no longer met its criterion, had 1.5 L/s, which is a mean gap of about 0.65 mm. The nozzle gets correspondingly less (3.25 and 2.7 L/s instead of 3.9), and on gas the leak is the hottest gas there is.
- This is a limit of the flat, hard seat of P1, not of the web thickness. What controls it is the flatness of the dome's edge (ask for 0.5, finding A-16) and of the pan. The air tests must measure it (0.1 mm feeler round the rim on the pan used; smoke at the rim) and the test report must state the leak. A softer ring cut with the same template (closed-cell silicone sponge 3 mm) is the cheap experiment if the leak spoils the tests.

**Recommendation.**

| Web | Mass against the document | Brim stress, lid held level by one side (factor 2) | JLC | Verdict |
|---|---|---|---|---|
| 1.0 (land 1.2) | 0 | 213 MPa (limit 184) | Warning | No |
| **1.2 everywhere** (one plane with the land) | **+14.6 g** (the document says +25) | 148 MPa | Easier: one flat face, no step | **Recommended** |
| 1.2 inside, 1.5 for the brim outside the wall | +30 g | 95 MPa | As 1.2 | If the lid will be carried by its brim |
| 1.5 everywhere | +45 g, and the glass sits 0.3 higher | 95 MPa | Easiest | No: mass, and the stack moves |

**Flatness callout:** "underside flat within 0.3, restrained: part pressed on a flat plate by 12 loads of 10 N on the bosses (ISO 10579-NR). Free state not specified." No bead blast on one face only.

### Q4. The glass on its inner corner

**Static.** The corner carries the tube's downward push (0.07 to 0.70 N/mm over the hardness range and the two positions of the tube, computed) plus 0.013 N/mm of weight. On a 1.6 mm sheet of 60 Shore A an arris of radius 0.3 to 0.75 mm makes a contact 0.2 to 0.75 mm wide with a peak pressure of **0.4 to 1.9 MPa**. Bending in the glass edge from the tube's push 3.5 mm away: under 2 MPa. Nothing for tempered glass.

**Hard set-down (1.45 kg from 20 mm, stopped by the two silicone layers).** Stiffness of the two layers in series about 4,200 N/mm if the seat touches all round: stop in 0.37 mm, **peak force about 1,500 N (about 100 g)**; through the seat gasket 1.4 N/mm, contact 1.0 mm wide, peak pressure **1.7 MPa**. If the seat touches at three places of 40 mm (a seat that is not flat): softer, peak 570 N, but 3.6 N/mm locally; the contact becomes as wide as the sheet is thick and the sheet bottoms: several MPa, still compression. The parts that suffer in a set-down are the cartridge's spokes (120 to 240 MPa at 100 g) and the thin brim, not the glass.

**One-hand lift at the brim.** If the lid is held level by one side, 2.1 N m go through about 100 mm of glass edge: 14 MPa of bending in 3.0 mm glass, 8 MPa in 4.0 mm (est.), against a design value of about 50 MPa for a tempered edge. The tube bottoms there (it cannot carry 7 N/mm); the brim is the weak part (Q3).

**Flat land or a land cut to the edge face's slope?** Keep the flat land.
- A land at the edge face's 35 degrees spreads the load over the 3 to 4 mm face, but the pressure is already only 1 to 2 MPa.
- It makes the height more sensitive to the diameter: 1.06 mm per mm of diameter instead of 0.71.
- It is a 35 degree cone at the bottom of a groove: 3-D milling or a special cutter.
- It works only for a flat ground edge; a pencil edge (D-5) would sit on a line again.

**What lid makers do.** They never load the bare corner in service: a stainless band is rolled round the edge (G and C types) or a silicone rim is moulded or stretched over it; the lid then bears on its faces close to the edge. Bare ("rimless") lids exist and sit on the pan with their ground edge, glass on metal, and survive. A corner on 1.6 mm of silicone is gentler than that. The real risk of the bare edge is a chip at the arris while the dome is handled and laid into the ring; a C-edge is the better edge for that (D-5).

### Q5. Can the dome leave the rim in any single-fault case?

**What holds it.** Two things: the tube, and metal. The metal is the top ring's bore (Ø279.2) under which the glass's largest diameter (281.0 ±1.0) lies. A round disc cannot pass through a smaller round hole however it is shifted or tilted, so the question is only whether the glass is larger than the bore.

| Case | Glass diameter minus the ring's bore | Captive by metal? |
|---|---|---|
| Nominal, cold | +1.80 mm (0.90 per side: the document's figure) | Yes |
| Smallest glass (280.0), ring at +0.2, cold | +0.60 | Yes |
| Smallest glass, induction (ring 110 C, glass 95 C) | +0.20 | Yes, just |
| **Smallest glass, medium gas flame (ring 200 C, glass 150 C)** | **-0.26** | **No** |
| **Smallest glass, gas upper bound (ring 245 C)** | **-0.56** | **No** |
| Nominal glass, gas upper bound | +0.65 | Yes |

The aluminium ring grows 1.2 to 1.5 mm in diameter on gas, the glass 0.3 mm.

| Single fault | What happens |
|---|---|
| Tube softened, set or shrunk | It is still there. Lying beside the edge or standing in the gap, it is thicker (2.0 mm flat, more when not flat) than the way out. The rim hangs on the glass with a rubber wedge: holds. Force left after 100 hot hours: 50 to 180 N against a rim of 3.2 N (Q7) |
| One screw out | The ring spans 154 mm there and lifts about 0.7 mm (60 Shore A). The bore does not change: holds |
| Smallest glass | Holds by 0.3 mm per side cold, by the tube alone on gas |
| Dome pushed sideways | It moves 0.6 mm (tube lying in the gap to the wall) to about 2 mm (tube above) and comes back; the bore is still smaller than the glass: holds |
| **Tube missing** (left out at assembly, or pulled out through the gap when the lid is cleaned) | Cold: the dome stays in, but it can lift 3.9 mm until the glass face bears on the ring's inner edge and slide 2.6 mm until its ground corner bears on the wall: **metal on glass**. **On gas with a dome at the small end: not held at all.** Lifted by its head, the lid leaves the rim (0.33 kg of hot aluminium) on the pan |

**Answer:** with the tube in place no single fault frees the dome. Without the tube the dome is held by metal only while cold, and with a small dome not on gas. The tube being absent is a fault nobody sees from outside (unless it is the kind that stands in the gap).

**Recommendation.**
1. **Top ring bore Ø278.0 instead of Ø279.2** (inner radius 139.0). Then the smallest glass is still 0.65 mm larger than the hottest ring, and the ring still stays 0.67 mm (square to the glass) clear of the tightest glass (document's own limit: 0.4). Mass +3 g.
2. Lower inner edge of the top ring R0.5, and a line in assembly step 5: "the tube is in place all round: look into the gap with a torch".
3. First gas test: lift the hot lid a hand's width only and look at the rim before carrying it.

### Q6. The clamp nut: tightened on soft gaskets, no stop, no lock

**Which way each turn acts (right-hand thread; the nut is screwed on from below).** The nut tightens when it is turned clockwise seen from below. Seen from above that is counter-clockwise: positive in the document's angles.

| Turn | Acts on | Direction (from the document and CAD V4's hooks) | Effect on the nut against the hub |
|---|---|---|---|
| Cartridge **lock** (entry at 25°, locked at 45°: +20°) | Nut | + | **Tightens** (when pushed on against the end of the slot) |
| Cartridge **unlock** (-20°), a sticking bayonet, or pushed on against the entry leg's wall | Nut | - | **Loosens** |
| Drum **lock** (-30°, the hook's leg stops on the lug) | Hub | - (hub against nut) = nut + against hub | **Tightens** |
| Drum **unlock** (+30°), a sticking hook | Hub | + | **Loosens** |

So with a right-hand thread both unlocking turns loosen the joint and both locking turns tighten it. A left-hand thread swaps the two columns. No choice of hand makes every hand torque harmless, because each bayonet has a stop in both directions.

**What holds the nut after tightening.** The nut does not turn on a washer but on the silicone gasket G2, at a mean radius of 54 mm. That friction is most of the tightening torque:

| Friction: thread / nut face on G2 | Clamp force at 4 N m | Elastic squeeze of the two gaskets | Loosening torque while fresh |
|---|---|---|---|
| 0.15 / 0.8 (dry silicone) | 78 N | 0.001 to 0.012 mm | 4.0 N m |
| 0.15 / 0.5 | 115 N | 0.002 to 0.018 mm | 3.9 N m |
| 0.12 / 0.2 (everything greasy) | 234 N | 0.004 to 0.037 mm | 3.9 N m |
| The document: "nut factor 0.2" | 228 N | | 3.2 N m |

- The document's 230 N at 4 N m needs greasy gaskets; dry it is 80 to 115 N. No matter for the glass (0.03 to 0.1 MPa either way).
- The step "a further quarter turn (90 degrees)" cannot be done: flat gaskets of 1.6 and 0.8 mm have a stiffness of 6,300 to 57,000 N/mm together, so 0.375 mm of squeeze would need 2,400 N or more. On real, slightly wavy surfaces the nut will stop after some tens of degrees. Tighten to a torque (a pull on the handle), not to an angle.
- **The preload does not last.** Its whole elastic travel is 0.002 to 0.04 mm. Hot (115 K), the silicone grows 0.06 mm more than the 5.25 mm of aluminium that spans it; the gaskets creep under that; cold again, the preload is gone. Then:

| State | Clamp | Nut loosens through the cartridge at | Hub unscrews through the drum at | Hub and nut together spin in the glass hole at |
|---|---|---|---|---|
| Fresh | 115 N | 2.1 to 4.6 N m | 2.0 to 4.3 N m | 2.4 to 7.2 N m |
| Relaxed to a third | 38 N | 0.7 to 1.5 N m | 0.7 to 1.4 N m | 0.8 to 2.4 N m |
| Preload gone (only 5.4 N of weight on the gasket) | 0 | 0.1 to 0.2 N m | 0.1 to 0.2 N m | 0.1 to 0.3 N m |

(ranges: gasket friction 0.2 greasy to 0.6 dry)

**What a hand can put in (est.: grip force × friction × radius).** Drum Ø123: 7 N m, 12 N m for a strong grip. Grip head Ø80: 6 N m. Basket Ø147 from below: 3 N m greasy, 9 N m dry or with a glove. A hand therefore reaches 3 to 12 N m, the fresh joint resists 2 to 4.6 N m and the relaxed joint almost nothing. **Yes: a hand can loosen the nut, by unlocking either bayonet.** And a second fault hides behind it: the hub sits in a round hole and is kept from turning by gasket friction alone, so with the preload gone the hub turns with the drum and the drum cannot be unlocked at all.

**The lead's candidates.**

| Candidate | Works? | Why |
|---|---|---|
| Painted witness mark | Shows the fault, does not prevent it | Keep it as a check |
| Hand of the thread and bayonet directions chosen so that unlocking tightens | No | Then the locking turn against its stop loosens; every bayonet has two stops |
| Bead of RTV on the thread | Partly | Friction and adhesion, not a positive lock. A full bead (1,400 mm² at 1 to 2 MPa, est.) holds 60 to 120 N m: the founder could not open it. A few dabs hold a few N m, uncontrolled. A fall-back that needs no new part |
| Three jacking set screws in the spokes against the sleeve's end | No, as drawn | The spokes are 2.0 wide (an M3 needs 6); the sleeve's end is 1.8 wide of which 0.9 is thread, with an R1 inside: there is no land to jack on, and jacking is still friction |
| **A positive lock between nut and hub** | **Yes** | Below |

**The cure, checked against the geometry.**
1. **Lock:** three lumps Ø6 on the nut's inner edge, on the three spokes, z -11.0 to -7.5, each with an M3 tapped through and a bought **M3 × 6 dog-point set screw** (ISO 4028, stainless; dog Ø2.0), driven from below with a 1.5 mm key when the cartridge is out. The hub sleeve's end gets **12 radial notches 2.2 wide × 1.2 deep** (a milling pass across the end; they cut the thread's first turn and must be deburred). The three screws stand at 105°, 235° and 5° (10 degrees out of step), so one of them meets a notch every 10 degrees of nut position (0.04 mm of nut travel). One screw is run up into its notch; the other two stay down.
   - At 12 N m one dog carries 280 N: 140 MPa on the notch wall (6061 bearing yield about 380), 250 MPa of bending in the screw (A2-70 yield 450).
   - The lump's top is 0.5 mm under the sleeve's end with 3.0 mm glass and 1.75 with 4.2 mm: an M3 × 6 reaches both and stays 2.5 mm or more in thread.
   - Flow: three lumps on the spokes take 0.3 cm² of the slot inlet's 17.0.
   - To take apart: back the one screw off two turns.
2. **A spring that keeps the preload**, so that the hub does not turn in the hole: one ring of the 3 × 2 mm silicone tube (BP-44, already bought for the pads), 302 mm long, in a locating groove (4.4 wide, 0.2 deep) in the hub flange's underside at r 48, with G1 narrowed to r 50 to 54 as the stop. The tube is squeezed by 1.3 mm and pushes with about 50 N at 60 Shore A (75 N at 70; computed section, est.), with more than 1 mm of travel: fifty times the travel of the flat gaskets, so heat growth and set no longer matter. With it the 10 degree step of the lock costs nothing.
   - This gives the hub about 3 N m against turning in the hole when dry (50 N × 0.6 × 0.104 m) and about 1 N m when greasy. That is enough for a free drum bayonet (est. 0.2 to 0.5 N m), not for a seized one: say so in the guide ("if the drum does not turn, hold the basket").
3. **Witness mark** across hub and glass (paint pen), checked at each cartridge change.
4. Change step 7 of the assembly: "tighten until the flange sits on G1 all round (0.05 feeler), about 4 N m; then turn on to the next notch and run the lock screw up."

Fall-back without re-machining, if the parts are already made: two 10 mm dabs of RTV108 on the thread (est. 2 to 4 N m of extra hold) and the witness mark; and check the nut with the spanner after the first three heat cycles.

### Q7. The silicone springs after 100 hours hot

**Data used (typical for general-purpose silicone rubber, ASTM D395 method B, 25 % squeeze; from makers' data sheets as I remember them: UNCONFIRMED for the parts that will be bought).** 22 h at 175 C: 10 to 30 % for post-cured grades, 40 to 60 % for cheap or not post-cured tubing; 70 h at 150 C: 15 to 35 %; 22 h at 100 C: 5 to 10 %. From these, for 100 h (est.): about 96 C: 5 to 15 %; 131 to 138 C: 12 to 35 %; 172 C: 25 to 60 %. On top of the set a rubber spring relaxes 5 to 15 % physically. Force left = roughly 1 minus set minus relaxation.

| Spring | Squeeze and temperature | Force new (60 Shore A) | Force left after 100 h | Does the joint still work? |
|---|---|---|---|---|
| Edge tube, nominal glass | up to 137 C on gas, about 96 C on induction | glass held down with 122 N (tube down) to 215 N (tube up) | Gas: 61 to 178 N. Induction: 85 to 195 N | **Yes.** It must hold 3.2 N of rim and keep the glass off the metal |
| Edge tube, loosest glass at the gas upper bound | the gland is 0.7 mm wider when hot | 106 N | 53 to 88 N | **Yes.** The tube still touches: this is the case the document rates at "12 % squeeze, still holding at 10 %" |
| Six nozzle pads | 0.7 mm when locked (not 1.0), 131 to 138 C | 3.6 N (document: 10 N at 1.0 mm) | 1.8 to 3.0 N | **Yes for force** (the ring weighs 0.07 N). But the pads lose 0.08 to 0.24 mm of height: that much less reach upward, on top of finding A-03 |
| Basket cord | 0.20 mm on the plain wall, 0.60 over the bead, 100 to 170 C | hundreds of newtons (finding A-08) | set takes 0.02 to 0.07 mm of the 0.20 | **Yes** (it loses grip from 0.20 to 0.13 mm and still clicks; the problem is the opposite one: it is far too stiff) |
| Gaskets G1 and G2 under hub and nut | flat sheet, elastic squeeze 0.002 to 0.04 mm | 80 to 230 N at 4 N m | **About nothing when cold again** | **No.** A flat gasket has no travel to lose: the heat growth of the silicone (0.04 to 0.06 mm) and any set exceed the whole elastic squeeze. Cure in Q6 (a tube ring as the spring, and a positive lock) |

So three of the four spring joints keep working with a wide margin, because a hollow tube squeezed by a third still has most of its travel after a set of a third. The flat gaskets are the exception.

One caution for buying: cheap translucent "food-grade" tubing is often not post-cured and sets badly (40 to 60 % at 175 C). Ask for a post-cured or "low compression set" grade, or bake the cut pieces 4 hours at 200 C before use (the usual post-cure) and air them.

### Q8. Anodised aluminium on anodised aluminium

**Where two aluminium parts slide or bear.**

| Place | Clearance on the diameter as drawn | After 5 / 10 / 25 µm of coating on each face | Movement and load | Verdict |
|---|---|---|---|---|
| Thread M87.6 × 1.5 (both parts anodised) | 0.23 to 0.60 on the pitch diameter with the two allowances | 0.21 / 0.19 / 0.13 at the least | Screwed 4 turns at assembly, then clamped | Fits. Grease it; ask for 5 to 10 µm |
| Chimney Ø70.5 in the hub's well Ø70.9 | 0.43 to 0.55 | 0.42 / 0.41 / 0.38 | Slides 20 mm in, turns 20°, a few newtons | Fits. The document's "0.2 per side" is 0.22 to 0.28 |
| Chimney in the nut's bayonet ring (Ø70.5 in Ø71.0) | 0.50 to 0.58 | 0.49 / 0.48 / 0.45 | May touch on one side (the cartridge can sit 0.33 off centre) | Fits |
| Ears on the slot floor (if machined, Q1) | - | - | 20° of sliding under 7 N | Fits, with a trace of grease |
| Basket bore Ø147.3 on the cap's skirt Ø146.4 | 0.90 to 1.00 | 0.89 / 0.88 / 0.85 | Should not touch | Fits |
| **Basket's bead Ø146.5 over the skirt Ø146.4** | **0.00 to 0.40** | **-0.01 / -0.02 / -0.05** | Passes at every fitting, aluminium on aluminium | **Too tight: skirt to Ø146.0 or bead on three arcs (A-08)** |
| Frame Ø140.6 in the skirt bore Ø142.0 | 1.40 to 1.50 | 1.39 / 1.38 / 1.35 | Band between | Fits |
| Frame flange on the basket's ledge (G10) | Flat on flat | - | Static, 2 N | Fine: anodised faces do not stick |
| Top ring on the wall and bosses | Flat on flat | - | Clamped by 12 screws | Fine |
| **M3 screws in anodised M3 holes** | 0.02 to 0.15 | 0.01 / **0.00 / -0.03** | Stainless in anodised aluminium | **Call out "6H after coating" or "chase the threads"** |
| **Ø2 H7 holes for the pins** | -0.008 to +0.008 | -0.013 / -0.018 / -0.033 | Press | See Q1 |

**Does the coating thickness fit the stated fits of 0.1 to 0.2 per side?** Yes for every plain fit: a decorative coat of 5 to 10 µm takes 0.01 to 0.02 mm off a clearance of 0.4 or more. It does not fit three things: the thread without its allowance (the document gives it), the bought M3 screws in coated holes, and the H7 pin holes.

**Can two aluminium parts seize hot?** Not by heat alone: both parts are the same metal, so a fit changes only when the two parts differ in temperature. The largest case is the chimney (exhaust side) in the well (fresh-air side): 0.07 mm on gas and 0.10 mm on induction, against 0.41 or more of clearance. The basket is outside the skirt and loosens when it is the hotter part. The thread's two parts are at one temperature. What can seize is not the heat but **a dry fine thread with broken oxide in it**: the film on the crests cracks under load and the debris galls the soft metal underneath. That is why the thread wants its coat left on, a film of grease, hand starting over a chamfer, and never a spanner until it runs by hand.

---

## Opinion on the lead's seven provisional rulings

| Ruling | My view, with the evidence |
|---|---|
| 1. Mass: accept that a glass-and-aluminium P1 is over 1,300 g; ask for 3.0 or 3.2 mm glass first; take a saving only where it costs no function and no risk | **Agree.** The document's masses are right (652.6 g without glass against its 651; 1,182 / 1,216 / 1,353 g with 3.0 / 3.2 / 4.0 mm). The corrections of this check add mass, they do not save it: web 1.2 everywhere +15 g (or +30 g with a 1.5 brim), lock lumps and screws +2 g. None of the document's five savings is free of risk: the 1.0 mm brim is already at its limit (Q3), a 1.5 mm top ring cannot take flush screws, 1.5 mm pan silicone goes against ruling 2 |
| 2. Glass drawing stays 68.3 ±2.0; head held at the 128 target; seat gasket chosen per dome | **Agree with the numbers, not with the drawing as it stands.** Height 132.1 at the worst and food room 27.4 at the low end are right; add that a dome which is both low and thick gives 26.8. The drawing must first be corrected (hole, C against the table, profile note, edge type: Part 3), or the ±2.0 is not what the factory will check. The S2 rule needs a cap: 3.2 mm of gasket only under a dome that is low; under a dome of nominal height it lifts the glass 1.6 mm into the gland and the tube stands out above the top ring (1c) |
| 3. Cartridge on the nut and a floating nozzle ring: accepted IF the float, the springs and the bayonet are sound | **The idea is sound; the dimensions are not yet.** Right: the glass thickness is out of the chain (0.07 mm), the ribs are the only hard stop, the ring cannot jam on its land, the pads still push after 100 hot hours. **Not sound as drawn:** the pin does not fit the slot (A-02); the ring has 0.1 mm of travel upward when locked against 0.31 needed statistically and 1.05 at the worst (A-03); the float table leaves out the three-point lever and the sideways play; the nut has 0.5 mm under the hub (A-06); the nut can be loosened by hand (Q6). All five have small, local cures (ears 1.3 high in the 1.6 slot, relief to z -17.9 and bead 0.3 wide, nominal height in the dip, ring top at z -8.5, lock screws) |
| 4. Nozzle ring in PEEK if JLCCNC stocks it, one acetal ring as the induction spare | **PEEK: agree. Acetal as a working spare: no.** Hot, the bore of a plastic ring grows off the aluminium land: 6 % of the fresh air passes under a PEEK ring at 100 C, 9 % at 138 C, **25 % under an acetal ring at 100 C** (est.). The acetal ring's snap bead lets go above about 37 C and the ring grips the land below about 3 C. Order the two PEEK rings (2.0 and 1.5 mm); use acetal only for a cold fit check, with 0.2 mm per side |
| 5. Machined seat ring, not the sheet stack; web thickness to be confirmed by this check | **Agree: machined, web 1.2 mm everywhere** (+15 g; one flat face; brim stress 148 instead of 213 MPa when the lid is held level by one side), 1.5 for the brim if the lid will be carried by it. Flatness called out restrained (0.3), not free. Tap the twelve M3 holes through. No one-sided bead blast |
| 6. No holes in the glass other than the centre hole | **Agree.** The one hole is already at the one-third limit (0.327 to 0.330), and its definition is the open point, not its number |
| 7. Drum side (foot height, Hall position, hooks, probe place): settle with the upper-lid definition | **Agree, with four inputs.** (a) Foot height: keep z 0.30; the missing frit adds 3.3 % at the shadow gap **and** 3.2 % at the skirt's inlet path (the document lists only the first); both are inlets, not throats. (b) Hall: the true worst margin is 1.5 times, because the lock is 0.3 lower than the document's nominal; the asked position (r 32.75, z 11.7) gives 2.0 times. If the magnets become captive from below (Q2) the element must move to r 32.1, z 11.5. (c) Hooks in nylon: right (the upper lid's script has them in MJF PA12); its hook factor of 4.7 is for 15 N static, so 1.6 at the 45 N this document asks for, hot (est.; I could not check its geometry). (d) New for the upper lid: the chimney top can come within 0.6 mm of the guard (thin glass, thin gaskets), and the drum's unlock turn acts on the hub in the loosening sense (Q6) |

## What I could not check

1. **Temperatures inside the dome on gas.** `analysis/cfd/gas/gas_interior.md` and `proto/docs/P1_gas_thermal.md` do not exist yet (only their work logs). Every hot value above uses the document's section 8 (exterior study plus its stated assumptions).
2. **The upper lid beyond its part list.** `P1_architecture_r2.md` ends after section 2. I used `P1_r2_arch_WORKLOG.md` and `P1_r2_checks.py` for the interface only (neck Ø56, nylon hooks, Hall at r 33.25 / z 12.2, guard at z 9.5 to 10.0, lid weight 15 N). Not checked: the hooks' real geometry and clearances on the lugs, the seal on the well's rim, the Hall board's real position, whether the element can move.
3. **Anything at JLC.** No web search was made. PEEK stock, anodising and its thickness, bead blasting, turning of Ø150 to Ø330 parts, the keyseat undercut, thread milling of M87.6 × 1.5, countersinks in sheet, bending of the spanner: all as unconfirmed as in R1.
4. **The silicone's real stiffness and set.** Forces are computed for 50, 60 and 70 Shore A with moduli from Gent's relation (±15 %); compression-set figures are typical data-sheet values from memory. The bought tube and cord must be measured (a kitchen scale and a 10 mm length are enough).
5. **Friction** of silicone on glass and on anodised aluminium (taken as 0 to 0.6), on which the tube's final position depends, and the gasket friction in Q6 (0.2 to 0.8).
6. **The glass.** That a factory will temper this hole, its real hole wall and edge section, its tolerances; the strength figures for tempered edges are recalled values.
7. **The rubber-section model** is plane strain with rigid parts and a simple friction rule; the case with friction 1.0 did not balance (9 %) and is not used. It shows where the rubber goes and the size of the forces (I trust it to about ±20 % for a given modulus), not the last millimetre.
8. **The basket's CAD** ([DN]): I used its stated profile and mass, not the model.
9. **The magnets' release point** (TMAG5231 release threshold and its drift with heat), as the document says.
