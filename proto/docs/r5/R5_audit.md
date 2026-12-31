# R5 audit: what the r4 lid is made of, and what a redesign may take away

STATUS: complete. Nothing in r4 was changed. All costs are estimates: no supplier quote is in the repository. "est." = estimate, "calc" = worked out here, "UNCONFIRMED" = nobody has checked it. Sources are listed at the end.

## In plain words

1. **The r4 lid has 73 kinds of parts and about 147 loose pieces.** 32 kinds are made specially for it (30 machined, cut or printed designs and 2 circuit boards); 41 are bought or cut from sheet. **59 of the pieces are fasteners** (37 screws, 12 melted-in threads, 7 washers, 3 spring plungers). Another 15 pieces exist only to serve or hide fasteners (8 steel sleeves and spacers, 7 plugs and caps). On top come 14 tools and templates that are used once.
2. **Only 21 kinds (24 pieces) do a job that nothing else can do.** The other 52 kinds can be merged into a neighbour (21) or dropped (31). That is the size of the prize: from 73 kinds to about 21, from 59 fasteners to about 6 hidden ones.
3. **Most of the extra parts are not there for the air or the filter. They are there to join things.** Metal rings to hold glass, a clamp through the glass, a twist-lock without play, columns across the exhaust seam, a second circuit board, a head made of layers.
4. **The airflow is the part to protect.** The 2.0 mm air nozzle, the low basket inlet, the exhaust seam aimed 30 degrees up and a good pan seal are what keep the glass clear. Each is a shape, not a part: they can all be moulded into fewer parts, but their numbers may not drift (section 3).
5. **Two cheap-looking shortcuts do not work** and should not be tried again without new facts: a bought blower (none reaches the pressure), and simply moving all the electronics into the head next to the battery (too warm). Sections 3.4 and 3.6.

## 1. Every part of r4: what it is, what it does, and the verdict

How to read the tables: "Pieces" is what you pick up for one lid. "Cost" is in USD, estimated, for the r4 order (mostly two of each made part, three cartridges, smallest shop packs), and the percentage is its rough share of the whole order (middle value about USD 3,700, section 5). "in 90-220" means it is one of about 15 printed parts that cost USD 90 to 220 together; "in 220-520" the same for the small machined and laser-cut parts of the upper lid. A dash means nothing worth counting, or the row above answers it.

Verdicts: **ESSENTIAL** keep the job and a part for it. **MERGEABLE** keep the job, lose the part (the neighbour is named). **REPLACEABLE** keep the job, use a cheaper or standard part. **REMOVABLE** the job itself goes away.


### 1a. Glass and rim

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| M-D01 | Glass dome, dia 281, hole 92 | 1 | tempered soda-lime glass, 3.0 mm, factory | 60-750 (11 %) | See the food; carries everything | No lid | **ESSENTIAL**. Tempered glass cannot be drilled later, so the hole comes from the factory. A quote request for this drawing is already out: another hole size or place means a new request |
| M-D02 | Seat ring | 1 | machined aluminium plate 340 x 340 x 12 | 170-380 (7.5 %) | Carries the glass and the pan seal; wide enough for 10 to 12.5 in pans | Glass would sit straight on the pan; no pan range | **MERGEABLE** into ONE silicone rim fitted on the glass edge (what the product design already had) |
| M-D05 | Top ring | 1 | machined aluminium plate, 12 blind threaded bosses | 130-230 (5 %) | Holds the glass down; is the visible band | Glass lifts out of the seat ring | **MERGEABLE** into the same silicone rim (a rim that grips the glass edge needs no clamp) |
| BP-17 | Rim screws M3 x 8 | 12 | stainless flat head | 10 | Clamp the two rings | Rings fall apart | **REMOVABLE**. No rings, no screws |
| S1 | Pan silicone 2.0 | 1 | cut from sheet, glued on | 50 (1.4 %) | The seal on the pan rim | Leak: with 0.25 mm mean gap 0.75 L/s of room air enters and the glass wash gets weak | **ESSENTIAL**. Becomes the one rim part, moulded |
| S2 | Seat gasket 1.6 | 1 | cut silicone | 12 (sheet) | Soft bed between glass and metal | Glass on metal: cracks | **MERGEABLE** into the silicone rim (it is soft itself) |
| S3 | Edge tube 4 x 6 | 1 | silicone tube | 17 (3 m) | Takes up the glass edge tolerance (dia 280 to 282, wave 0.5) | Glass rattles in the metal ring | **MERGEABLE** into the silicone rim (it stretches) |

### 1b. Hub: the way through the glass

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| M-H01 | Hub with special thread M87.6 x 1.5 | 1 | turned and milled aluminium | 80-160 (3 %) | Air passage through the glass; holds the upper lid | Upper lid has nothing to hold on to | **ESSENTIAL**. But it can be a plain moulded or printed collar; it need not be metal at 36 to 41 C |
| M-H02 | Clamp nut with bayonet ring and 6 posts | 1 | machined aluminium | 110-220 (4.5 %) | Clamps the hub to the glass; hangs the cap; roof of the air slot | Hub falls out; cap has no hook | **MERGEABLE** into the cartridge cap M-C01: the cap itself screws or twists onto the hub and clamps the glass |
| G1 | Hub gasket 1.6, black | 1 | cut silicone | 17 | Seals and cushions above the glass | Metal on glass | **ESSENTIAL**. One gasket at the hole, moulded U shape or thick washer |
| S7 | Hub spring ring, tube 2 x 3 | 1 | silicone tube | 6 (with S4) | Keeps the clamp force when things warm up | Hub gets loose | **MERGEABLE** into G1 (a thicker, softer gasket is the spring) |
| G2 | Nut gasket 0.8 | 1 | cut silicone | 30 (2 sheets, with G11) | Cushion under the glass | Metal on glass | **MERGEABLE** into G1 (U-shaped gasket covers both faces) |
| G6 | Centring band 0.5 | 1 | cut silicone strip | 15 (sheet) | Keeps the hub off the hole edge | Metal touches the weakest edge of the glass | **MERGEABLE** into G1 (the web of the U) |
| BP-50(lid) | Lock screw M3 x 6 | 1 | set screw | 4 | Stops the nut turning loose | Nut may creep loose | **REMOVABLE**. Use a hard stop or snap at the end of the turn |

### 1c. Air-wash slot, cap and basket

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| M-C01 | Cartridge cap with chimney | 1 | machined aluminium, four set-ups | 130-260 (5 %) | Wall between clean fresh air and dirty fume; floor of the air slot; carries the cartridge | Fresh air goes straight to the fan; glass is not washed | **ESSENTIAL**. As ONE printed or moulded part that is also the nut and the nozzle |
| M-C02 | Nozzle ring, 12 ribs | 1 | machined acetal | 25-50 (1 %) | Sets the 2.0 mm nozzle on any glass | Nozzle gap follows the glass error, see section 3.2 | **MERGEABLE** into M-C01: 12 ribs on the cap that touch the glass at r 74 to 76 |
| S4 | Ring pads | 6 | silicone tube 2 x 3 | (with S7) | Push the nozzle ring up against the glass | Ring rattles | **REMOVABLE**. No loose ring, no pads; the soft gasket G1 does it |
| M-K01 | Basket, 116 slots | 1 | machined aluminium | 300-800 (15 %): the dearest part | First grease catcher, drip dish, cover of the filter, low inlet that lets the fresh air reach the pan | Food fat and flames reach the filter; short circuit of the fresh air | **REPLACEABLE** by a pressed or spun perforated stainless cup (product design: USD 3.9 at 1,000), a steel print (USD 60 to 200, est. [R1], but 200 to 300 g instead of 68) or a stock strainer |
| BP-28 | Mesh sleeve, 2 x 40 mesh | 1 | cut wire cloth, sewn or glued | 25 (with discs) | Flame trap and fine grease catcher | A flame can reach the plastic filter | **MERGEABLE** into the basket: one basket whose wall is the mesh or the fine perforation |
| S5 | Basket cord 2 mm | 1 | silicone cord | 32 | Holds the basket and seals its edge | Basket falls off or leaks | **MERGEABLE** into the basket or cap (a bayonet or snap edge) |

### 1d. Filter cartridge

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| M-C10 | Cartridge frame | 1 | MJF nylon | in 90-220 | Holds pleats and carbon as one change part | No bare-hand filter change | **ESSENTIAL**. Product: USD 3.1 cartridge at 1,000 [BOM] |
| M-C11 | Top grid | 1 | MJF nylon, glued | in 90-220 | Keeps the carbon in the cup | Carbon falls up into the fan | **MERGEABLE** into M-C10, or gone with the honeycomb |
| G11 | Cartridge lip 0.8 | 1 | cut silicone, glued | (with G2) | Outer seal of the cartridge | Fume passes beside the filter | **MERGEABLE** into the filter pack (its own sealant or foam edge) |
| BP-05 | Pleat pack, dia 134, 881 cm2 | 1 | pleated by hand from a furnace filter | 96 for 3 (2.6 %) | The filter that takes out the smoke | No product | **REPLACEABLE** by a ready-made filter: a stock round or cut-to-size pleated element, or factory pleated discs. R2 found no 10 mm pleat panel in shops; factories make them to order |
| BP-06 | Carbon honeycomb dia 64 x 15.5 | 1 | cut to order | 40 for 4 (1 %) | Takes some smell out | Smoke is still filtered; smell is higher | **REPLACEABLE** by one filter cloth with a thin carbon layer inside (the kind used in car cabin filters, est.). The plug gives the air only 12 ms (calc) at Medium |
| BP-06 | Carbon cloth discs | 2 | cut wire cloth | (with mesh) | Stop carbon crumbs | Crumbs could fall on food | **REMOVABLE**. Gone with the loose carbon plug |

### 1e. Drum and twist-lock

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| M-FW01 | Lower drum | 1 | MJF nylon | in 90-220 | Outside shell, fresh-air gap, inlet of the fan, lower lip of the exhaust seam | Fan has no housing | **ESSENTIAL** |
| M-F01 | Inlet guard, 511 holes | 1 | laser-cut stainless | in 220-520 | Keeps fingers and bits out of the fan | Finger can touch the wheel with the unit off the lid | **MERGEABLE** into M-FW01 as a printed or moulded grille; keep 23.1 cm2 open |
| BP-57 | Guard ring | 1 | cut silicone | (sheet) | Stops the guard rattling | Rattle | **REMOVABLE**. No loose guard |
| M-F02 | Pilot sleeve | 1 | machined aluminium | no price in files | Takes the sideways play out of the lock (0.05 to 0.10) | Head moves a few tenths when pushed | **REMOVABLE**. Accept a small soft play taken up by the gasket |
| BP-72 | Ball plungers | 3 | bought, set by feel | 24 | Press the lock tight and give the click | Rattle, no click | **REMOVABLE**. One spring finger or the gasket gives preload and click |
| M-F04 | Plunger plugs | 3 | MJF nylon | in 90-220 | Hide the plungers | Holes visible | **REMOVABLE** |
| M-S01 | Column sleeves | 4 | turned stainless | no price in files | Keep the column screws tight on nylon | Screws loosen | **REMOVABLE** |
| BP-16 | Column screws | 4 | stainless M3 | 12 | Hold the two drum halves across the seam | Drum opens | **REMOVABLE**. Thin guide vanes across the seam that snap or twist together, or one printed body |
| BP-70 | Column inserts | 4 | brass, melted in | 16 + 22 tip | Threads for them | - | **REMOVABLE** |
| M-F05 | Screw caps | 4 | MJF nylon | in 90-220 | Hide the column screws | Screws visible | **REMOVABLE** |
| M-T01 | Drum top with neck | 1 | MJF nylon | in 90-220 | Upper lip of the seam; carries motor and head | Fan has no roof | **ESSENTIAL**. As one body with the neck and the head base |
| BP-70 | Collar inserts | 4 | brass, melted in | (with column) | Threads for the head | - | **REMOVABLE**. Neck and head base are one body |

### 1f. Fan and its electronics

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| BP-50 | Motor, 26 x 16.5, 1800 KV | 1 | hobby drone motor | 44 for 2 (1.2 %) | Turns the wheel | No suction | **REPLACEABLE** by a flat motor with its driver inside, if one is found that holds 6,756 rpm and 80 C air. A shop blower does not work: section 3.6 |
| BP-50 | Motor leads | - | with the motor | - | Power to the motor | - | **MERGEABLE**. Shorter, straight to the one board |
| BP-59 | Motor screws M2 x 4 | 4 | stainless | 8 | Hold the motor | Motor falls off | **ESSENTIAL**. 3 or 4 hidden screws; the one place where screws earn their keep |
| M-FW02 | Fan wheel dia 80, 11 blades | 1 | MJF nylon | in 90-220 | Makes the suction | No suction | **ESSENTIAL** |
| M-FW03 | Hub cup | 1 | machined aluminium | in 220-520 | Joins the wheel to the motor bell | Wheel is not held | **MERGEABLE** into the wheel: wheel screwed straight on the bell. Check creep of nylon at 75 C and balance |
| BP-59 | Cup screws M2 x 3 | 2 | stainless | 6 | Hold the cup to the bell | - | **ESSENTIAL**. The same 2 screws then hold the wheel |
| M-FW05 | Clamp ring | 1 | machined aluminium | in 220-520 | Presses the wheel on the cup | - | **REMOVABLE**. No cup |
| BP-59 | Clamp screws | 3 | stainless | (with motor) | Hold the clamp ring | - | **REMOVABLE**. No cup |
| M-T02 | Hat | 1 | machined aluminium | in 220-520 | Holds the motor; cools the fan board with exhaust air | Board gets hotter than its 95 C design point | **MERGEABLE** into the drum top, IF the board sits somewhere cooler or an aluminium-base board takes over |
| BP-30 | Thermal pad | 1 | cut | 9 | Heat path from board to hat | Board overheats | **REMOVABLE**. Goes with the hat |
| BP-16 | Fan-board screws M3 x 5 + 3 washers | 6 | stainless | 9 + 5 | Hold the fan board | - | **REMOVABLE**. Goes with the second board |
| M-E02 | Fan board, dia 50, 59 parts | 1 | 4-layer board, assembled | 185-215 for 2 (5.5 %) | 9 V step-up, motor driver, current guard | Motor does not run | **MERGEABLE** into ONE board with M-E01. Saves a set-up and stencils (55 to 70, est.), the cable, two wires, pad, 3 screws; needs the heat answer of section 3.4 |
| BP-54 | Six-wire cable | 1 | bought, re-pinned with a needle | 11 for 2 | Signals between the boards | - | **REMOVABLE**. One board |
| BP-55 | Supply wires | 2 | cut wire | 9 | Battery power down the neck | - | **REMOVABLE**. One board (or two solderless wires to the motor instead) |
| BP-54 | Link plug | 1 | made from a cable | 5 | Replaces a safety contact that was dropped | - | **REMOVABLE**. Left over from an earlier design |
| BP-55 | Wire link in J3 | 1 | cut wire | - | Fills the socket where the thermostat used to be | Motor has no supply | **REPLACEABLE** by the thermal cut-off itself (about USD 2, est.): it answers the fire finding with one part |
| BP-42 | Neck pads | 4 | cut sponge | 26 (sheet) | Soft hold for the fan board against the neck | Board can buzz | **REMOVABLE**. One board |

### 1g. Head: battery, board, button, light

| No. | Part | Pieces | Material and process | Cost, USD (est.) | Its one job | Without it | Verdict |
|---|---|---|---|---|---|---|---|
| M-G01 | Head base | 1 | MJF nylon | in 90-220 | Floor and grip; holds pack and board | Pack has no floor | **MERGEABLE** into M-T01 |
| BP-16 | Collar screws + 4 washers | 8 | stainless | 10 | Join head and neck | - | **REMOVABLE**. One body |
| M-S02 | Floor spacers | 4 | turned stainless | no price in files | Keep screw force off the soft insulation | - | **REMOVABLE** |
| BP-57 | Floor washers | 8 | cut silicone | (sheet) | Slow the heat through the screws | Pack a little warmer | **REMOVABLE**. No screws, no heat path |
| BP-56 | Sponge disc | 1 | cut sponge | 19 | Insulates the head floor | Pack warmer (size not split out in the files) | **REMOVABLE**. If the pack is not right above the hot neck; else keep as one bought pad |
| M-G05 | Spreader plate | 1 | laser-cut aluminium | in 220-520 | Evens out the heat under the pack | Hot spot under the pack | **REMOVABLE**. Same condition as the sponge disc |
| BP-57 | Head silicone ring | 1 | cut silicone | (sheet) | Bed for plate and pack | - | **REMOVABLE**. Same condition |
| BP-52 | Battery pack 1,920 mAh, 10.5 thick | 1 | bought, with protection board | 17 (0.5 %) | Energy: 2.0 / 1.2 / 0.7 h | Needs a cord | **ESSENTIAL**. Needs 1.6 mm room to swell, has 0.84 |
| BP-52 | Pack wires | - | with the pack | - | - | - | **ESSENTIAL**. Use a plug that keeps the pack changeable |
| M-E01 | Head board, dia 74.6, 121 parts | 1 | 4-layer board, assembled | 180-265 for 2 (6 %) | Charging, control, button, light | No control | **ESSENTIAL**. Becomes the only board. 18 LEDs with 18 resistors and a driver chip can shrink to 6 to 9 LEDs (est.) |
| BP-71 | Post inserts | 4 | brass M2 | 16 + 22 tip | Threads for the board | - | **REMOVABLE**. Board clicks under two hooks and is held by the cap |
| BP-59 | Tray screws M2 x 6 | 4 | stainless | 10 | Hold light tray and board | - | **REMOVABLE**. Same |
| M-G06 | Light tray | 1 | SLS white nylon | in 90-220 | Spreads the light | You see points of light | **ESSENTIAL**. As ONE ring that is the light and nothing else |
| M-G08 | Window segments | 3 | SLS white nylon, glued in | in 90-220 | The visible lit strips | Light not visible | **MERGEABLE** into the light ring M-G06 |
| M-G02 | Head cap | 1 | MJF nylon | in 90-220 | The top the customer sees | Open head | **ESSENTIAL**. Could also be the real handle |
| M-G03 | Button | 1 | MJF rubber | in 90-220 | Press | No control | **MERGEABLE** into the cap (a thin flexing disc) or into the light ring |
| M-G09 | Latch bolt | 1 | MJF nylon | in 90-220 | Locks the cap | Cap can turn open | **REMOVABLE**. Cap snaps and is opened with a tool slot for battery change only |
| M-G07 | USB cover | 1 | MJF rubber | in 90-220 | Keeps splashes out of the socket | Wet socket | **REMOVABLE**. If the socket is a sealed type and sits in the shade under the head (est. USD 0.5 to 1 more) |

Not on the lid but part of the r4 order: 14 tools and templates (disc guide, three-part pleating press, five cutting templates, hub spanner, nut key, lip template, potting stand, practice block). Verdict for all: **REMOVABLE**. Each exists because a part is cut, pleated, glued or tightened by hand. A redesign that needs any of them has not removed the cause. Also: tape, foil, 12 paper squares, three sealants, paste, grease, threadlocker.

## 2. The verdicts added up

| Verdict | Kinds | Pieces |
|---|---|---|
| ESSENTIAL | 16 | 19 |
| REPLACEABLE | 5 | 5 |
| MERGEABLE | 21 | 22 |
| REMOVABLE | 31 | 101 |
| **Total** | **73** | **147** |

**The smallest honest list** (the 21 kinds that stay, 24 pieces): glass; one rim that is also the pan seal; one gasket at the hole; hub collar; one cap that is nut, slot floor and nozzle; basket; cartridge (frame, filter, carbon: three kinds made, one unit in the hand); lower drum with its grille; one upper body (drum top, neck, head floor); motor and its 4 screws; wheel and its 2 screws; thermal cut-off; battery (with its wires); one board; light ring; cap with the button in it.

A bought cartridge would make this two kinds shorter. A real handle or a pan-locating lip should be a shape of the cap and the rim, not a new part.

**Target to judge a concept by (proposed):** 20 to 25 kinds, 25 to 35 pieces, 8 hidden fasteners or fewer, no tool or template made for the build, no part that exists to hide another part.

UNCONFIRMED in this list, in order of weight: (a) who makes a one-piece silicone rim for a single prototype (section 4 A); (b) where one board can sit without heating the battery (3.4); (c) nylon wheel straight on the warm motor bell; (d) drum halves joined without screws and still stiff enough to lift the lid.

## 3. Functions that must survive, with numbers

Check a concept against every row. "r" is the distance from the centre line, "z" the height above the glass top at the hole; pan seat plane at z -73.

### 3.1 Air: how much, and through which openings

| What | Number | Note |
|---|---|---|
| Fume flow | 3 / 4 / 6 L/s at Low / Medium / High | High really gives 5.3 to 5.7 (battery limit 2.0 A) |
| Fan pressure, clean filter | 97 / 136 / 232 Pa | filter due: 144 / 194 / 313 Pa |
| Fan power at 9 V | 2.10 / 3.32 / 7.16 W | runtime 2.0 / 1.2 / 0.7 h with the 1,920 mAh pack |
| Fresh-air gap at the drum foot | 19.5 cm2 | seen from outside: must look intended |
| Way in under the drum | 17.7 cm2 or more | |
| Fresh air down through the hub | 12.4 cm2 or more | the ring between hub and chimney: the tightest place before the nozzle |
| Air slot over the cap | 16.8 cm2 in, 18.5 before the nozzle | |
| **Nozzle against the glass** | **2.0 mm gap at r 76, 9.2 cm2, 4.1 m/s** | the most important shape in the lid |
| **Basket inlet** | **12.9 cm2, on a cone r 41 to 50, z -36 to -43, under a closed flange r 50 to 74** | the place matters more than the area |
| Flame mesh face | 26 cm2 | |
| Filter material | 881 cm2 | 5 % less costs about 1.5 Pa |
| Carbon face, if kept | 32 to 33 cm2 | |
| Fan inlet | 23.1 cm2 open in the guard, 14.2 cm2 wheel eye | |
| **Exhaust seam** | **13.8 cm2, aimed 30 degrees up, 4 mm high on the face** | may look different, may not aim lower |

r4 kept every opening within 2 %. A new layout may change them, but then the fan pressure must be added up again. The fan has little to spare: at High it is already limited by the battery.

### 3.2 Why the glass stays clear (computer flow study, never measured)

| Check | r4 value | Limit |
|---|---|---|
| Fresh air that turns straight into the basket | 0.5 % | 20 % |
| Fresh air stays on the glass until | r 118 | r 115 |
| Smoke at the glass (1 = as in the exhaust) | 0.021 | 0.1 |
| Dew point under the dome, Medium | 57.9 C | 60 C |
| Weakest suction at the pan rim, Low | 7.2 Pa | 5 Pa |
| Exhaust sucked back in at the drum foot | 0 % | 10 % |

Three results that decide shapes:

- **Basket inlet moved out from r 50 to r 64: smoke at the glass goes from 0.02 to 0.92** and the glass from 82 to 113 C. So the inlet stays near the centre, under a closed flange.
- **Seam aimed 10 degrees up instead of 30: 84 % of the exhaust is sucked back in.** At 15 degrees it can flip either way. So a nicer vent may have vanes, a thinner lip or a new pattern, but keeps 30 degrees and stays about 19 mm above the fresh-air gap.
- **Gap at the nozzle:** 1.5 and 3.0 mm were only tried with the old basket place. Around 2.0 mm is the only safe value today. If the cap is simply clamped at the hole edge, the glass height tolerance of +-2.0 mm moves the gap by +-0.23 mm (calc) and the gasket by about +-0.1 (est.), so 1.65 to 2.35 mm. If 12 small ribs on the cap touch the glass at r 74 to 76, the gap stays 2.0 and the soft gasket takes the error. **Use the ribs. That is how ring M-C02 and its pads disappear without losing the function.**

### 3.3 Pan seal and glass

| What | Number |
|---|---|
| Pans | 10 to 12.5 in; soft contact band r 125 to 162, on one plane |
| Leak | about 0.1 L/s seated is fine; 0.75 L/s at a 0.25 mm mean gap; at 1.5 L/s the glass wash fails |
| Centring | a 10 in pan rim sits at about r 127 and a 12.5 in rim at about r 159, so the lid may be only 2 to 3 mm off centre before one side leaves the band (calc). Nothing in r4 centres it |
| Seal temperature | 154 C, 182 C on a 260 C pan: silicone only. Printed rubber (TPU) is out |
| Glass to be taken up by the rim | dia 280 to 282, thickness 2.8 to 4.2, height +-2.0, edge wavy +-0.5, hole 92.0 +0.5 / 0 |
| Glass temperature | 87 to 104 C at most in use |
| Food room | 30 mm under the basket dish by design (26.8 in the worst case) |

### 3.4 Heat

| Place (induction, Medium unless said) | Temperature |
|---|---|
| Exhaust air | 68 C, 84 C in the worst case |
| Filter inlet | 77 to 88 C (116 C with a leaky rim); the plastic filter softens above about 100 C |
| Basket dish | 92 to 117 C (128 leaky): metal, not plastic |
| Cap / nozzle / drum / motor | 86 / 55 to 73 / 68 / 75 C |
| Hub and nut | 36 to 41 C: metal is not needed here |
| Fan board on its metal hat | 89 to 97 C |
| Air round the head | 46 to 55 C |
| Battery pocket | 53 to 56 C. Fan stops at 58, cell limit 60 (use) and 45 (charging) |

**The one-board question.** The fan board makes 0.80 W at Medium and 1.34 W at High, the head 0.32 and 0.89 W. The battery rule allows 0.3 and 0.6 W in the head. All of it in today's plastic head (about 95 cm2 of outside surface) would make the pocket about 6 to 9 K warmer (calc, est. 10 to 14 W/m2K), so **59 to 65 C: over the 58 C stop.** One board is still right, but it needs one of these: (a) the power half of the board over the cool fresh-air side or against a metal part, with the battery kept apart; (b) the board low in the neck with only button and light above; (c) a cooler power stage. This decides the layout of the upper lid and should be settled first.

### 3.5 Forces and grip

| What | Number |
|---|---|
| Lifting | 45 N at the head (1.40 kg hanging, times 3). Lighter lid, lighter joint: every 100 g saved is 3 N less |
| Push on the head | 50 N sideways without damage |
| Wrong use | 5 N m twist |
| Nylon stress limit | 12 MPa short, 3 MPa long |
| Twist-lock | 0.48 to 0.89 N m (1.07 hot and dry), 30 degrees, goes in one way only |
| Lid turning on a pan | slips at about 1.1 N m, the same size as the lock. That is why a stuck lid opens the lock first |
| Grip today | 9.7 mm high gap, 4.8 mm overhang. Earlier research asks for 12 to 14 mm finger room |
| Mass | 1,456 g (3.0 mm glass). The rim is about 372 g, the glass 528 g |

The near-zero play of r4 (0.10 mm at 13 N) was a choice, not a need. It costs the pilot sleeve, three plungers, three plugs and four fiddly steps.

### 3.6 Size, use, and two dead ends

- **Height:** 127.6 mm, limit 133. Glass 73.0 + drum 27.0 + neck 10.0 + head 17.6. A better grip (12 mm or more) costs about 2 to 4 mm and still fits; worst case today is already 132.8, so tolerances must shrink too. Fewer stacked parts does exactly that.
- **Use:** one button; light shows the speed; USB-C; fan unit comes off; basket and rim wash; filter changed by hand without tools; no glass fibre; no visible screw; suction on before the lid goes down.
- **Dead end 1, a bought blower:** no 75 mm type reaches High (best 4.8 L/s at 8 W, 14 mm taller drum); the 97 mm type that does needs a 150 mm drum; all are rated for 70 C air [R2]. Own wheel on a flat motor stays.
- **Dead end 2, a ready-made 10 mm pleat panel:** none found in shops [R2]. It is a factory-made part, or the filter gets another shape.

### 3.7 The five safety findings, turned into requirements

| Finding | What the new design must show |
|---|---|
| Nothing fast stops the fan in a pan fire | At Medium the fan brings about 4.7 g of air a second, enough for a fire of **about 14 kW** (10.7 at Low, 21 at High; calc at 3 MJ per kg of air). With the fan off, natural draught is about 0.2 L/s [spec], about 0.7 kW (calc). **So stopping the fan is what makes the lid a fire blanket.** Smallest answer: a closed-type thermostat of 2 A in socket place J3, opening at about 110 to 130 C (normal exhaust never above 84 C), in the exhaust. It is slow (seconds to minutes, UNCONFIRMED), so a small temperature bead read by the controller should do the fast stop, 3 s in the earlier specification. Both together are 2 bought parts, about USD 2 to 3 (est.). Note: temperature sensing was struck on 28 November to save cost, so the founder should confirm this one comes back |
| Handle is only a 9.8 mm gap | 12 mm or more finger height and 10 mm or more overhang (proposed), as a shape of the cap or drum, not a new part |
| Twisting a stuck lid frees the fan unit | The unlock must not be the same movement as freeing the lid: for example a push button or tab first, or unlocking only from below or with the lid off the pan. At the least, release torque well above 1.1 N m plus a second action |
| Pack has 0.84 mm to swell | 1.6 mm or more (15 %, cell maker's rule), or a thinner pack |
| Flat underside slides off | Steps or a shallow cone in the silicone rim that find the pan edge. This also protects the seal (3.3). One seat plane at z -73 for all pans is then lost: a 5 degree cone changes the height by about 3 mm between the smallest and largest pan (calc) |

## 4. Where the complexity comes from

Every kind of part belongs to one cause; 11 kinds (14 pieces, 6 of them screws) are the core that any version needs. The other ten survivors of section 2 (rim seal, hub, hole gasket, cap, basket, three cartridge kinds, motor, thermal cut-off) are counted under the cause that made them complicated.

| | Root cause | Kinds | Pieces | Fasteners | Build steps | Known cost, USD (est.) |
|---|---|---|---|---|---|---|
| A | **The rim is built from metal rings** because a silicone rim could not be moulded for one prototype | 6 | 17 | 12 | 12 | 390-700 |
| B | **The hub is clamped through the glass** by a special thread | 7 | 7 | 1 | 5 | 260-450 |
| C | **The upper lid must come off, and with no play at all** | 3 | 7 | 3 | 6 | 24 + sleeve |
| D | **The drum is split at the exhaust seam** and bolted together through it | 6 | 18 | 8 | 4 | 50 + sleeves, guard |
| E | **The air slot, basket and cartridge are made piece by piece,** the filter by hand | 12 | 18 | 0 | 20 | 650-1,300 |
| F | **A hobby motor needs its own wheel, cup, hat and a second board** | 14 | 24 | 9 | 10 | 310-340 + hat, cup, ring |
| G | **The head is a stack of layers** screwed together, opened only to change the battery | 14 | 42 | 20 | 14 | 77 + 8 printed or cut parts |

(The other 13 of the 84 build steps are shared: cutting, practice, first fitting. Machined sleeves and small parts without their own price sit in the "220-520" group.)

**A. Metal rim.** M-D02, M-D05, 12 screws, S1, S2, S3; two templates; 12 paper squares; 24 h under weight and 72 h without heat. It weighs 372 g. The product design did the same job with one silicone moulding and a thin band: 120 g, about USD 3.6 at 1,000 pieces. *Way out:* ask the pan-lid glass factory for the dome **with its silicone rim already on**; such factories sell lids that way (UNCONFIRMED for this size). Otherwise cast one rim in a printed mould. This is the biggest open question of the redesign, because it is also the pan seal and the visible edge.

**B. Clamp through the glass.** M-H01, M-H02, G1, S7, G2, G6, lock screw; hub spanner, nut key, two templates. *Way out:* two parts and one gasket: a collar above, the cartridge cap below as the nut, a coarse thread or bayonet that can be printed and moulded.

**C. Lock without play.** M-F02, 3 plungers, 3 plugs, plus the extra blocks on the hub. *Way out:* allow a few tenths of soft movement, and let one rubber or spring part give both the preload and the click.

**D. Split drum.** 4 screws, 4 inserts, 4 sleeves, 4 caps, guard and its ring. All of it crosses the exhaust seam, which is the part people look at. *Way out:* thin vanes across the seam that belong to one half and lock into the other. They can be the new look of the vent. Printed as one piece it is also possible if the wheel can go in from below.

**E. Filter side.** M-C01, M-C02, 6 pads, M-K01, mesh, cord, frame, grid, lip, pleats, honeycomb, 2 cloths; 7 tools; 20 steps; about 4 days, mostly curing. *Way out:* cap with nozzle ribs in one piece; basket as one pressed or spun mesh cup; cartridge as one bought unit, carbon inside the filter cloth.

**F. Fan unit.** Hat, cup, clamp ring, 3 clamp screws, 3 board screws and washers, pad, 4 sponge pads, second board, cable, link plug, 3 wires. *Way out:* wheel straight on the motor, motor straight on the body, one board. Two of the wires are left over from functions that were dropped on 28 November but whose board was never redrawn.

**G. Head.** 12 screws and inserts, 4 washers, 4 sleeves, 8 silicone discs, heat plate, foam, ring, latch, 3 windows, button, USB cover. *Way out:* one body for drum top, neck and head floor; one light ring; one cap with the button in it. With battery and board inside, that is all the head needs.

Behind all seven sits one habit: **each problem found in a review was answered with a new part.** Screws showed, so caps were added; the joint rattled, so a sleeve and plungers were added; heat reached the pack, so a plate, foam and washers were added. The redesign should answer with a shape or by removing the reason.

## 5. Cost and assembly drivers

### 5.1 Money, one r4 lid (all est.)

| Group | USD | Share |
|---|---|---|
| Seven machined parts of the lower lid | 945-2,100 | 41 % |
| of these the basket M-K01 | 300-800 | 15 % |
| of these the rim M-D02 + M-D05 | 300-610 | 12 % |
| Bought parts (with three cartridges, whole shop packs) | 809 | 22 % |
| Two circuit boards, two of each | 365-480 | 11 % |
| Glass dome samples | 60-750 | 11 % |
| Small machined and laser-cut parts, upper lid | 220-520 | 10 % |
| Printed parts, upper lid | 90-220 | 4 % |
| **Whole order** | **about 2,500-4,900** | 100 % |

How sure: the prices were made for a Chinese shop and two pieces of most parts, in an earlier round. The build guide now orders single pieces from a US shop, where no price is known. Expect the machined share to be higher, not lower. Tools and templates (about 60 to 135 plus the pleating press) and shipping are not in the table.

Inside the USD 809: silicone sheet, tube and sponge 224; filter, carbon and mesh 176; **screws, inserts and plungers 174**; sealants and pastes 121; motor, battery, cables 86; hex keys 28. Motor and battery, the parts that do the work, are USD 61 of it.

**Biggest savings, in order**

1. **No machined part in the lower lid: up to 945 to 2,100.** Basket pressed, spun or bought; rim moulded; hub, nut, cap and nozzle printed (moulded later).
2. **Screws, inserts, plungers and their two iron tips gone: about 150 of 174.** The soldering iron and the practice block go with them.
3. **Sheet silicone cut to rings gone: about 150 to 200 of 224,** with five templates.
4. **One board instead of two: about 55 to 70 for the second set-up and stencils,** plus cable, plug, wires and pad (34), plus double-bought special parts.
5. **Upper-lid metal gone** (hat, cup, clamp ring, sleeves, spacers, pilot sleeve, guard, plate): most of 220 to 520.
6. **Cartridge bought or made in one piece:** little money, but 17 steps and 4 days.

At product scale the earlier design was USD 42 of material at 1,000 pieces. Its dearest lines were boards 7.64, basket and mesh 4.73, fan 4.50, battery 3.92, rim 3.64, glass 3.35, cartridge 3.06. So in production the savings come from **the boards, the basket and the fan**; the metal rings and screws of r4 are a prototype cost.

### 5.2 Work

| Block | Steps | Slow or difficult part |
|---|---|---|
| Preparing wires and battery | 1-3 | re-pinning a cable with a needle |
| Melting in 12 inserts | 4-9 | soldering iron, practice block |
| Lower lid | 10-31 (22) | 12 screws from below, 12 paper squares, pan seal 24 h under weight and 72 h without heat, two special spanners on the hub, basket glue 24 h |
| Filter cartridges | 32-48 (17) | **longest: about 4 days** (flatten overnight, cure 48 h, bake 2 h, grid 24 h) |
| Fan unit | 49-65 (17) | plungers set by feel, sleeve overnight, column sealant 24 h |
| Head | 66-77 (12) | layers of foam, foil and plate; windows glued |
| First fitting | 78-84 (7) | needs firmware that is not written |

84 steps, eight waits of a night or longer (steps 23, 30, 34, 43, 45, 58, 65, 75). **Proposed target: 20 steps or fewer, no glue that must cure, no iron, one hex key and one screwdriver, done in an evening.**

## 6. What this audit does not know

- No real price for any made part, and no rim maker has been asked.
- No part of r4 has been built or measured. All air and heat numbers come from calculation.
- The five safety findings came with the task; no separate safety report is in the repository.
- The fire numbers, the one-board heat estimate and the centring margin in section 3 were worked out here and have not been checked by anyone else.

**Sources:** `proto/cad/p1/out/parts.json` and `PART_LIST.md` (counts, masses), `BUILD.md` (steps, bought cost), `proto/order/bom/*.csv`, `proto/docs/P1_r2_lid_group.md` 2.1 and `P1_architecture_r2.md` 5.7 to 7.4 (costs, heat, loads), `proto/docs/r4/R4_rim.md`, `R4_joint.md`, `R4_head.md`, `R4_cartridge.md` 7, `analysis/cfd/fix/interior_results.md`, `exterior_results.md`, `fix_final.md` (air), `proto/research/R1`, `R2`, `R7`, `R12`, `docs/BOM_and_cost.md` 4, `docs/V2_design_spec.md` (fire mode, R15), `proto/PROTO_BRIEF.md` 10.12 to 10.34.
