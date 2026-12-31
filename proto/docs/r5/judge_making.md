# Judge: making and cost (concepts A to E)

31 December 2026. **Every price is an estimate in USD. No quote was asked for, no CAD was made, nothing was built.** "calc" = I calculated it, "est." = my estimate, UNCONFIRMED = nobody has checked it. Numbers come from `judge_making_calc.py` (run it with `python3`); it reads the concepts' own drawings.

## The short answer

1. **E is the cheapest to order and the quickest to build**, about USD 860 without the glass, against 1,040 to 1,360 for the others (middle of each range, calc). Its hard metal part is one flat laser-cut disc, and glass and rim come as one bought piece. **This holds only if a lid factory really has a dome about 45 high at 264 across. Nobody has asked yet.**
2. **B is the safest to make in volume.** Its fan unit comes out of plain moulds, and its cells and O-ring are stock items. In production **B and E cost the same** within my accuracy (material about 35 and 36).
3. **D is a good module with one body that cannot be moulded as drawn.** The repair is known and free.
4. **A has the fewest parts, but two of its 16 cannot be had as described:** the basket and the filter.
5. **C is the most honest and the least simple.** It could be ordered soonest, but it has the most parts, tools and cost.
6. **Four of the five promise too low a price** (A, B and E in production, and D for its boards). C's claim holds.

| Concept | Score | Kinds / pieces | Hand operations | Prototype without glass, middle | Product material | Tools |
|---|---|---|---|---|---|---|
| **E** | **7.5** | 20 / 24 | 35 | **860** | 35.7 | 76,000 |
| **B** | **7** | 21 / 29 | 48 | 1,090 | **35.2** | **70,000** |
| **D** | **6** | 22 / 27 | 47 | 1,040 | 37.0 | 74,000 |
| **A** | **5.5** | 17 / 22 | 36 | 1,360 (1,080 repaired) | 37.2 | 73,000 |
| **C** | **5** | 25 / 31 | 52 | 1,200 | 38.6 | 78,000 |

**How sure is this?** Prototype ranges are wide (section 4). Product material is good to about ±15 %, tools to ±30 %. So the tool column does not separate the concepts, and in material only "C is dearest" and "B and E are lowest" mean anything.

## 1. Recount

I listed every part of every table. All five lists add up as written. Two leave something out.

| | Claimed | Recounted | Made to drawing | Hidden screws | Claimed steps | Hand operations (calc) | Waiting |
|---|---|---|---|---|---|---|---|
| A | 16 / 21 | **17 / 22**: a first filter needs a ring and a cloth, not "one bought part" | 11 | 6 | 15 | 36 | filter glue, rim |
| B | 21 / 29 | 21 / 29 | 11 | 9 | 16 | 48 | filter 24 h, rim |
| C | 24 / 30 | **25 / 31**: battery tape is in its stack, not in its list | 11 | 9 | 18 | 52 | filter overnight, rim 16 h |
| D | 22 / 27 | 22 / 27; two sealant jobs are only in the steps | 11 | 6 | 15 | 47 | filter, wire seal, rim |
| E | 20 / 24 | 20 / 24; the rim arrives on the glass, so 19 / 23 in the hand | 11 | 6 | 12 + 3 in the workshop | 35 | filter edge, grommet |

- "Steps" are not comparable: one step can hold six actions. So I counted actions the same way for all: a part placed, a screw turned, a wire pushed in, a piece cut, a bead of glue. My count is good to about ±4.
- All five meet the audit's part target (20 to 25 kinds, 25 to 35 pieces) or beat it. r4 has 73 kinds.
- **All five need the same 11 made parts.** They differ in how hard those parts are.

## 2. Can each part be made?

Limits used (R1 and R9, from search results, not from opened pages): printed nylon wall 1.0, moving gap 0.6 per side, flat faces over 100 mm bow 0.3 to 0.8; printed steel wall 1.0 to 1.5 and inner openings up to 0.5 smaller; machined metal wall about 0.8; laser-cut sheet flat or bent only. JLC does not spin or draw metal and does not cast silicone.

| Part | A | B | C | D | E |
|---|---|---|---|---|---|
| Glass | stock shape UNCONFIRMED | same | same | same | stock shape UNCONFIRMED and **must be nearly exact** |
| Pan rim | "from a shop lid": groove will probably not fit | cast at home | cast at home | cast at home | on the glass from the factory |
| **Basket** | **no** at JLC | yes, milled; not printed | **yes**, printed | open: hole size missing | **yes**, flat laser part |
| Filter | **no maker found** | hand-made | hand-made, proven in r4 | hand-made | hand-made |
| Body, prototype | yes | yes | yes | yes | yes |
| **Body, moulded** | yes, two side slides | **yes, straight pull** | yes; base is two mouldings | **no, as drawn** | yes; 28 small side holes |
| Button | too thin (0.6) | good, soft part | good | good, soft part | too stiff (1.2) |
| Lock gaps | 0.3 to 0.4 | 0.3 | thread too shallow | 0.2 | **0.4** |
| Board | tight | fine | fine | fine, one-sided | fine |

### A
- **Basket.** About 1,700 holes of 1.0 leave webs of 0.40. JLC cannot spin the shape. The fall-back, printed steel, does not work either: at 0.5 smaller the holes shrink to 0.5 and the open area falls from 13.2 to 3.3 cm² (calc). That leaves an outside metal spinner plus 3D laser cutting: about 250 to 600 for one (est.). A says 60 to 250.
- **Filter.** Three searches found no exact match, and A gives no plan for that case.
- **Exhaust slot.** The strength check uses six snap legs 8 wide. The area check counts only thin fins. With the legs in, the slot is 12.1 cm², not 13.7 (calc; 13.8 is the target).
- **Button skin 0.6** is under the 1.0 wall, and needs 8 N by A's own sum.
- **Closed hollow ring** in the floor's lip: no mould can form it and print powder stays inside. Easy to open from below.
- All of this can be repaired with C's basket and B's button. Then A costs about 1,080 without glass and stays quick to build.

### B
- **The best body for moulding.** The 36 vanes stand on the lower part and pull straight out. The joint hides in the vent.
- **Basket.** A 7.35 high plate with 116 slots can be milled from above. B says print works as well, but the web between slots is only 0.72 at the inner end (calc). That is slightly thin for milling (0.8) and too thin for printing. About 100 slots would cure it.
- **Lock.** The tube wall is 2.0 and the lugs take up to 1.6, so 0.4 to 0.9 is left. Gap to the chimney 0.3. Move the chimney inwards.
- Two silicone parts to cast at home.

### C
- **The only basket drawn for steel printing:** 49 slots of 3.0 with webs of 2.36. The 1.2 wall needs JLC's yes; at 1.5 it weighs about 270 g.
- Its filter is the one we already know how to make.
- **Thread** is 1.0 deep with 0.3 play. Our own rule is 1.2 deep and 0.35 to 0.4 play.
- **The product base is two welded mouldings,** because the foot ring sits under the deck. Its own text says so, but the part count does not.
- Keeps the pleating press, the carbon plug, the machined top disc and the heat pad.

### D
- **Body.** Both lips and 24 slanted vanes are one part. A mould slide pulls in one direction, and only two vanes can lie in line with a pair of slides. The rest are undercut by up to 5.6 mm (calc). Printing is fine. **Cure, named by D itself:** put the vanes on the grille plate. No extra part.
- **Grille plate** has to lie flat within 0.2. Printed nylon this wide bows 0.3 to 0.8, so it needs a bead or a gasket.
- **Cap gap 0.2** is too tight for a printed part that must turn.
- **Basket hole size is not given.** 40 % open area with webs of 1.0 needs holes of about 2.0; with 1.5 webs about 3.0 (calc).
- **Boards at 110 to 200 for two are too cheap.** r4's head board alone is 180 to 265. I use 170 to 260, which already credits its one-sided layout.
- One text slip: section 1 puts the motor in from above, the drawing and step 2 from below. Below is right.

### E
- **Grease plate:** the 1.0 holes in 0.8 sheet are allowed; the web of 0.5 is thinner than the sheet. Ask for 0.5 sheet or buy perforated sheet.
- **The glass decides everything.** E's own air runs work at 45 high and fail from a cold start at 48.5. Factories hold about ±1.5 to 2, so the shape must be nearly right for every lid, not only the first. An own mould adds 300 to 1,500.
- **Rim is heavier than stated.** The drawn rim is 285 cm³, about 330 g; E says 210 g. That adds about 1.20 per lid and lifts the mass from 1.23 to about 1.35 kg (calc). Hollow steps would cure it.
- **Button** needs about 19 N as drawn (calc). At 1.0, JLC's thinnest wall, still 11 N. Use B's soft part.
- **28 side holes of 2.0** need side pins in the mould, and ±0.3 in print changes their area by about 30 %. Open notches avoid both.

### The same for all five
- **The printed cap sets the 2.0 nozzle with its ribs.** It is about 150 wide and will bow, and R1 recommended a machined acetal cap for this. All need the 12-point gap test and hand-trimming.
- **The glass may need its own mould** for A to D too: no shop lid was found that matches r4's tall dome. Only E says so.
- **The motor's screw circle is open.** A and B draw it near r 6, D and E near r 8.5 to 9. Measure the motor first.

## 3. The basket decides the metal cost

| | Holes or slots | First piece (est.) | In production |
|---|---|---|---|
| A | 1,700 holes in a cone | 250 to 600, outside shop | 5.26 by the cost book's laser rate (calc); A says 3.30 |
| B | 116 slots, 1.5 | 90 to 250, milled | about 2.90, stamped |
| C | 49 slots, 3.0, plus mesh disc | **60 to 200, printed** | about 3.95 |
| D | not given, plus mesh disc | 60 to 200 if holes are 2 or more | about 4.20 |
| E | 1,700 holes in a flat disc | **15 to 50, laser** | 1.26 with an 8,000 to 12,000 die, 2.51 by laser (calc); E says 0.90 |

## 4. Prototype cost on one yardstick

Same rules for all: two of each print, two boards, two motors, three filters, one basket, shipping 100 to 200. Middle values are only for comparing.

| | Concept says | My range with stock-mould glass | Without glass | Middle, without glass |
|---|---|---|---|---|
| A | 620 to 2,020 | 940 to 2,590 | 880 to 1,840 | 1,360 |
| A, basket repaired | - | 760 to 2,200 | 700 to 1,450 | 1,080 |
| B | 567 to 1,859 | 800 to 2,200 | 740 to 1,450 | 1,090 |
| C | 890 to 2,450 | 890 to 2,320 | 830 to 1,570 | 1,200 |
| D | 560 to 2,300 | 750 to 2,150 | 690 to 1,400 | 1,040 |
| **E** | 655 to 1,780 | **700 to 1,960** | 600 to 1,110 | **860** |

- r4 was 2,500 to 4,900. **Every concept cuts the order by more than half.**
- E's glass price already includes the rim. If E also needs an own glass mould (300 to 1,500) and the others do not, **E loses its lead**.
- A, B and C leave shipping out; D and E include it.
- Printed plastic is only 100 to 240 in every concept. **Saving printed parts saves little money. Boards, basket, glass and rim are the cost.**

## 5. Product cost on one yardstick (1,000 pieces)

| | Concept says | My material | Factory price | Main reason for the difference |
|---|---|---|---|---|
| A | 33.56 | 37.2 | about 47 | 1,700 laser holes; heat-proof plastic for the cap |
| **B** | 32.76 | **35.2** | **about 45** | cap, cells, filter |
| C | 37.33 | 38.6 | about 49 | two-part base |
| D | about 37 | 37.0 | about 47 | agrees |
| **E** | 29.85 | **35.7** | **about 45** | rim weight, cap resin (3.44, not 1.00), plate, box |

- The earlier product design was 42.31 of material and 54.31 leaving the factory. So the real saving per lid is **about 9 to 17 %** (material and factory price, calc), not the 21 to 30 % that A, B and E state.
- With a 210 g rim E falls to about 34.5. If a stock lid with rim can be bought for a listed price near 3 (listings of 1.58 to 3.00 exist, without our hole), E could fall by about another 4. That is the only route here to near 30.
- My tool total is 70,000 to 78,000 for all, against 99,800. No concept wins on tools.

## 6. Scores

| | Score | Why |
|---|---|---|
| **E** | **7.5** | Cheapest to order, joint quickest to build, simplest metal. Loses points for the exact glass, the heavy rim, the button and the price claim. **If no factory has the dome, I would give it 5.5.** |
| **B** | **7** | Nothing in it is unmakeable. Best moulds, stock cells and O-ring. Loses points for thin webs and lugs, two castings and the second-most pieces. |
| **D** | **6** | Simple module and one-sided board. The body must be split again before any mould, the plate needs a seal, a hole size is missing. |
| **A** | **5.5** | Quick to build and few parts, but basket and filter have no source. Repaired it would be about 6.5. |
| **C** | **5** | All makeable with JLC's yes to a 1.2 wall. Most parts, most hand work and dearest per lid: the opposite of what was asked. |

**Order: E, B, D, A, C.**

## 7. What would kill each one

| | Killer | How to find out cheaply |
|---|---|---|
| A | No spinner makes the basket at a sane price; no filter maker | Take C's slots and B's filter, then the question is gone |
| B | None in making. Weakest point: lug wall 0.4 to 0.9 | Print one cap and one tube end |
| C | None in making. It fails the brief: too many parts | - |
| D | One-piece body cannot be moulded | Move the vanes to the grille plate now |
| E | **No stock dome near 264 across and 45 high, or no factory that changes the hole for a few pieces** | **One written question to three lid factories, before any CAD** |

## 8. Ideas to take over, and what I would build

- **From A:** the tube through the glass with the filter cap as the nut. All five live from it.
- **From B:** straight-pull vanes on the floor, the joint hidden in the vent, and one soft part for button, light and splash seal.
- **From C:** the 3.0 slots with a flat mesh disc, whenever a basket with depth is needed.
- **From D:** the one-sided board, stock O-rings and U-strip, posts that block the lock when the filter is missing.
- **From E:** the flat laser-cut grease plate, the factory lid with its rim on, vanes that also carry the snaps.

**Cheapest sound mix (my view):** B's fan unit and soft button, D's one-sided board, E's flat plate and factory rim. Ask the glass question first. If only r4's tall dome is on offer, keep that dome with a factory-fitted rim. Whether E's flat plate also works under the tall dome is an air question I did not check.

## 9. Not checked

- No quotes from JLC, glass, rim, filter or metal shops. JLC limits come from search results.
- Print volumes are ring sections from the drawings plus my allowance for ribs, vanes and blades (est.).
- Product resin, press and labour prices are the cost book's recalled values or my estimates; the rule gives 0.95 where the book has 1.01 for a known part, and 2.17 where it has 2.69 for the earlier rim, so my rims may be about 20 % too cheap.
- Air, heat and safety belong to the other judges. I only used E's dome height result because it decides the glass price.
- While I worked, my script saved concept E's drawing again by running E's own drawing code. The picture is the same to the pixel as before, and the script no longer does it.
