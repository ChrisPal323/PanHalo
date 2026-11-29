# Check A of the P1 lower-lid definition: geometry, tolerances, mechanics, manufacture

Checker's report on `proto/docs/P1_r2_lid_group.md`, its check script, its figures, the glass drawing `fig/P1_M-D01_glass_dome.pdf` and the request for quotes `P1_glass_dome_RFQ.md`, **as they stood on 28 November 2026 at 04:25**. Nothing here has been built, quoted or measured; every force, temperature and price is an estimate. No file of the author was changed.

**How this report came about.** A draft of it (06:07, with one part unwritten: the cure for the edge tube) was read by the lead together with check B. The lead's rulings on both are in `PROTO_BRIEF.md` sections 10.8 and 10.9, and the author began correcting from them (drawing and request for quotes r3 at 06:18). This is the finished report. What it adds to the draft, and the two places where it corrects the draft, are listed first.

Files of this check (all in `proto/docs/review/`):

| File | What |
|---|---|
| `P1_r2_lid_check_A.md` | This report |
| `P1_r2_lid_check_A.py` | My own recomputation, typed from the document's sections 2 to 4 and 10 (it imports nothing from the author's script) |
| `P1_r2_lid_check_A_fe.py` | My own small model of a silicone section squeezed between rigid parts (used for the tube, the pads, the cord) |
| `P1_r2_lid_check_A_fe.json` | The saved results of that model (`python3 P1_r2_lid_check_A.py --fe` recomputes what is missing) |
| `P1_r2_lid_check_A_author_0425.json` | The author's numbers as checked (his own file has been rewritten since) |
| `P1_r2_lid_check_A_output.txt` | The printed output of the script |
| `P1_r2_lid_check_A_gland.png`, `.svg` | The computed tube sections: flat ring and proposed collar ring |
| `P1_r2_lid_check_A_WORKLOG.md` | Work log |

Tags: **(est.)** an estimate made here; **UNCONFIRMED** a fact nobody has checked; [R1], [R4], [R9], [DN], [V4] the research reports and files as in the document; [R9] is the web research of 28 November that arrived after the draft.

---

## New in this final report (against the draft the lead read)

1. **The cure for the edge tube (finding A-04) is written and computed.** No dimension of the flat top ring gives the tube one place: with the bore as drawn the tube comes up through the gap from a friction of 0.1; with the ruled bore of 278.0 it is down at 0 to 0.1, caught under the ring at 0.2 (2.7 times the load) and up from 0.3; at the tight end it is jammed or nipped. **A top ring whose underside is a cone nearly parallel to the glass does it:** the same force wet or dry, never nipped, the tube held between the wall and a lip at every accepted glass, hot and cold (22 computed sections). +13 g, no new bought part. See "Cures for A-04".
2. **Correction of the draft: "the ring always closes on metal" is withdrawn for the tight end.** At the largest, thickest, high-edged glass (and under a 3.2 mm seat gasket) the flat ring's inner edge nips the tube against the glass. My model cannot follow a nipped tube; four computed lines are now marked "not valid" instead of being read as low forces.
3. **Correction of the draft: the rim screws' heads.** A full M3 countersunk head stands 0.16 mm proud of a Ø6.4 countersink; the draft had it 0.2 to 0.4 under flush. The finding (the screws bottom) stands: reach 7.55 to 8.43 mm against 8.0 mm of blind thread.
4. **New finding A-28:** the stack lets the glass stand on a sharp inner corner; the drawing asks for an arris of 0.5 to 1.0 there. The real glass sits 0.3 to 0.6 mm lower in the rim (0.6 to 0.8 with a pencil edge). The measured standing height takes care of the lid's height and the food room; the edge gland does not know it. The collar ring's distance is set for it.
5. **A consequence of the corrected hole (my own A-01) for the hub:** the hole is now Ø93.6 to 94.8 at the top face, so the spring ring of Q6 moves from r 48 to r 49.7 and G1 becomes 2.1 mm wide. The lock lumps of Q6 are corrected to z -11.5 to -8.0 (the draft's -7.5 contradicted A-06).
6. **The corrected drawing and request for quotes (r3) are re-checked** (Part 3.6): fit to send; four remarks.
7. **Facts that arrived after the draft are worked in:** JLCCNC machines no PEEK and blasts anodised parts by default [R9]; the bought 4 × 6 tube is 70 Shore A [R9]: read the 70 A figures; the gas study puts the rim at 159 to 185 C and the nozzle ring at 61 C (induction) and 160 C (medium gas flame). Sizes for an acetal nozzle ring are computed (1d). The float need of the nozzle ring with the real sheet tolerances is 1.15 to 1.36 mm at the worst.

---

## In plain words

**The verdict.** The idea of the lower lid is sound, and most of its arithmetic is right: I get the same dome, the same seat plane, lid height and food room for every glass (within 0.05 mm), the same flow areas (one row apart), the same masses (0.1 %), the same magnetic fields (1 %). **But the dimensions of 04:25 were not ready for CAD or for an order.** Three things could not work as dimensioned, and each would have cost an order:

1. **The glass drawing did not say where the hole's 92 mm is measured.** A lid factory cuts the hole in the flat sheet and bends afterwards, so the hole's wall is tilted, and its diameter differs by 1.6 to 2.3 mm between the two faces. Read one way, a 4 mm dome arrives with a hole of 89.9 mm, and our 90.0 mm collar does not go through (finding A-01). **Corrected in drawing r3, re-checked here.**
2. **The cartridge's three ear pins did not fit their slots.** The pins are 2.0 mm thick, the slots 1.6 mm high. The cartridge could not be locked (A-02).
3. **The nozzle ring could not rise to the glass when the cartridge is locked.** It has 0.1 mm of travel upward and needs 0.3 mm in an ordinary build, 1 mm in an unlucky one. The 2.0 mm nozzle, the most sensitive gap of the air path, would be wider and uneven (A-03).

All three have small cures that fit the space (ears machined on the chimney, 1.3 mm high; a longer relief on the cap; heights given for the locked position), and brief 10.9 has taken them.

**Thirteen more things must be corrected before the parts are drawn** (A-04 to A-16). The ones a founder would meet with the parts in hand:
- The twelve rim screws bottom in their holes before the top ring is down (tap the holes through).
- **The silicone tube round the glass has no place of its own under a flat top ring.** Slippery, it drops beside the glass edge; with any grip it rolls up through the gap between ring and glass and shows; with the largest domes the ring's edge nips it. Which of the three happens is decided by how dry the rubber was. The reason is the shape, not a dimension: the ring pushes straight down on a tube that lies on a slope, so 1.8 mm of glass tolerance becomes 3.3 mm of height. **The cure is a top ring that pushes square to the glass:** its underside a cone that follows the glass, with a small lip at its inner edge. Then the tube lies between two faces like between two plates, the force is the same wet or dry (about half of what the flat ring gives), and it can go neither down nor out. It costs 13 g and a dearer ring.
- The basket cannot be clicked on or off by hand: a solid 2 mm cord squeezed all round needs 570 to 1,500 N, not 35 N.
- The nut under the glass can be loosened by hand through either bayonet, and after the first hot use its gaskets no longer hold it at all. It needs a positive lock and a real spring.
- The spanner for that nut does not fit inside the dome.
- Ten walls are thinner than JLC's guide value; one is 0.125 mm.
- On a gas flame, with a dome at the small end of its tolerance, the flat aluminium top ring grows larger than the glass: then only the tube keeps the rim on the dome. (The collar ring is 4 mm smaller than the smallest glass even then.)
- The flat silicone seat cannot follow a pan under a lid that weighs 14 N. If the seat is a quarter of a millimetre out of flat on average, the rim leaks about 0.75 L/s of the fan's 4.0 (est.); the simulations assumed 0.10 and failed their air-wash test at 1.5. Ask the factory for a flat edge and measure the leak in every test.

**What I confirm as right** is listed at the end of Part 1: the dome's geometry and mass, the height and food-room table, the thread and its anodising allowance, the flow areas, the magnets, the masses, the heat growth, the top ring's strength, the choice of a machined seat ring.

**What it costs.** The corrections add about 30 to 45 g (web 1.2 mm +15 g, collar ring +13 g, lock +2 g, 1.5 mm brim +15 g if wanted) and no part that is not already bought, except three set screws. They remove the three pins and the retaining compound.
