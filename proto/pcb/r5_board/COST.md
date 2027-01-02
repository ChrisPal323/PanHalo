# Board 20: what the order costs, and how to make it cheaper

For the owner. Prices in USD, read on 2 January 2027. They come from JLCPCB's published fee tables, its public price page for bare boards, and the live pages of all the parts. **They do not come from a full quote for this board.** The owner's own parts list from JLCPCB's order page for revision 3 (all 37 part numbers found, about 92 for 5 boards) agrees with the parts figure below; the assembly fees, the board price, shipping and tariff were not on that list. "About" figures are rounded from the three cost studies of that day.

## 1. What the quote is made of today

The order as first planned: 5 boards, all 5 assembled, 4 layers, 1.0 mm, ENIG (the gold finish), "Standard" assembly, the 37 part numbers of revision 3.

| | USD | Share |
|---|---|---|
| Parts for 5 boards | about 91 | 39 % |
| Assembly fees | about 120 | 51 % |
| Bare boards, 5 pieces | about 25 | 10 % |
| **Goods in all** | **about 236** (range 219 to 248) | |

The assembly fees, one by one: loading fee 37 part numbers x 1.53 = 56.61; set-up 25.56; stencil 8.21; jig for the sunk USB socket 2 x 8.21 = 16.42; X-ray 5 x 1.64 = 8.20; solder joints 3.66; packing and "confirm placement" 0.96. The range comes from the open points: 219 if no jig is charged, 248 if JLCPCB also X-rays the three chips without legs and solders the socket's legs by hand.

**A buyer in the USA** pays on top: shipping about 26 (UPS, duties paid), and a tariff line of 37.5 % that JLCPCB collects at checkout, about 88. **About 350 landed.** The tariff depends on the buyer's country. In the EU there is no such line; there VAT and customs fees apply, and shipping starts at about 11.

Of the 236, about 132 does not depend on how many boards are assembled (about 108 of fees, 24.60 of boards). Each assembled board adds about 20.

## 2. What to do now, with no design change

| Step | Goods | Saves |
|---|---|---|
| **Have 2 of the 5 boards assembled** | about 176 | about 60 (about 82 landed in the USA) |
| Use revision 4: two part numbers fewer (35 x 1.53) | about 173 | about 3 more |
| Leave "black", "filled vias" and "2 micro-inch gold" unticked | | each would add about 17 |
| Keep ENIG | | it costs 16.60 more than the cheapest finish, 11.60 more than lead-free HASL (the tin finish); see below |

- **2 of 5** is the one large saving that changes nothing on the board. Landed in the USA: about 268 (goods x 1.375 + 25.59) instead of 350, and about 263 with revision 4. JLCPCB allows it, and charges parts for the assembled boards only. The price of it: a later second lot pays the fixed fees (about 108) and new boards again, because JLCPCB only assembles boards it makes in the same order. For a board that has never been built, two is the right number.
- **Keep ENIG.** JLCPCB's own page calls HASL "unsuitable for fine-pitch components" and awkward on thin boards. The controller module has 53 pads underneath that cannot be seen or repaired. 11.60 is not worth one dead board.
- 1.0 mm costs nothing extra; 0.8 to 1.6 mm have the same price.

## 3. Why "Basic" instead of "Extended" parts does not help here

JLCPCB has two kinds of assembly. In **Economic**, "Basic" and "Preferred Extended" parts load free and every other "Extended" part number costs 3.07. In **Standard**, every part number costs 1.53, whatever its kind: 37 x 1.53 = 56.61 for revision 3, 35 x 1.53 = 53.55 now.

This board can only be ordered as Standard, for three reasons on JLCPCB's own pages: the sunk USB socket is marked "Standard Only"; the controller module is marked "Standard Only"; and a 1.0 mm board with ENIG is not in the Economic list. So swapping an Extended part for a Basic one saves no fee at all. Only a shorter parts list does, 1.53 for each number. Revision 4 took out the two that could go by a plain change of value.

## 4. What would make it much cheaper, and what each costs

Every line below is a design change. None is in revision 4. Savings are for the goods only; a buyer in the USA saves 1.375 for every dollar, because of the tariff line.

| | Change | Saves on a 2-board order | Saves per board at 100 boards | What it costs in risk and work |
|---|---|---|---|---|
| a | Make the order "Economic" | about 49 in fees (about 54 if 5 are assembled); about 16 of it is the jig fee, itself not confirmed. Goods then about 116 (HASL, 1.0 mm) or 127 (ENIG, 1.6 mm) instead of 176. After that 3.07 for each Extended part avoided: three can go with no layout change (9.21), one more with a small footprint change | nothing: Economic ends at 50 boards (30 at 1.0 mm), 100 boards are always Standard | Three things must change together. A different USB socket, not sunk: the lid's USB opening and cover change. A different controller module: every version of the present one is Standard-only; the larger one that is not needs a new place on a full board. And either HASL at 1.0 mm or ENIG at 1.6 mm. A new layout, all checks again |
| b | Charger BQ25887 to MP2672A | about 6 (2.92 per board) | 1.74 | Loses the reading of each cell; the controller has no free pin to measure them itself, a pack reading at best. New charger layout with a finer chip; 850 in stock |
| b | Charger to IP2326 | about 9 (4.70 per board) | 3.29 | As above, and a datasheet in Chinese only; wants a trial on a bought module first |
| c | 3.3 V by the linear HT7533-1 in place of TPS62162 and its coil | about 2 (1.04 per board), and 1.53 for one part number fewer | 0.68 | About 0.07 W more heat, 3 % less running time on Low, and the radio can never be used. The part is specified for 70 mA; the two studies do not agree on whether that is enough |
| d | LEDs in 18 pairs | under 0.2 (0.08 per board) | about 0.08 | Ring routed again. From a full pack to 6.4 V the light falls by 69 to 83 %, against 35 % today, and may nearly go out. Saves 0.11 W of heat |
| e | A controller without radio (CH32X035) | about 5 (2.59 per board) | 1.97 | All firmware on a new chip and new tools; about double the off current |

**Motor driver: no substitute.** Every cheaper driver JLCPCB stocks fails on at least one point: it needs 6.2 to 8 V where the pack goes down to 6.0 V, or its switches have 240 to 750 mohm against 95 (heat), or it is not a quiet sine drive, or it needs the maker's own tool or six outside transistors.

The same changes as three packages. Parts cost per board, whole parts list:

| Package | What changes | At 5 boards | At 100 boards |
|---|---|---|---|
| A | nothing: all four chips as today | 17.50 | 12.32 |
| B | line c | 16.46 | 11.64 |
| C | lines b (IP2326), c and d; controller and motor driver as today | 11.68 | 8.30 |

Between them: B with the MP2672A charger 13.54 and 9.91; C with the controller of line e 9.09 and 6.33. The four chips are 85 % of package A.

## 5. Recommendation

1. **For the first build keep the circuit. Order 5 boards, have 2 assembled:** about 173 for the goods with revision 4, instead of 236.
2. Tick nothing extra; keep ENIG, 1.0 mm, green.
3. **Decide on the deeper cuts only after a board has run.** Each deep cut is in effect a new board that nobody has checked, and one failed order costs more than all of section 4 saves on a first lot. The charger's cell readings are also the measuring tool for what is still unproven on the first board.
4. On the first board measure what the cheaper design would need: LED voltage at 2 mA, the real 3.3 V current, heat at High. Then cut in this order: charger, 3.3 V supply, LED pairs. Leave the motor driver and the controller until the product sells in hundreds.

**Not confirmed:** the real cart total for this board, whether a jig fee is charged for the sunk socket (16.42, counted in above), and how many parts JLCPCB X-rays (the module only, or the three chips without legs as well).
