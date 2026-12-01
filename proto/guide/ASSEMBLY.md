# P1 assembly guide (release r4)

1 December 2026. This page replaces the r3 guide. It follows the r4 model (`cad/p1/`, release r4) and the rulings in
`PROTO_BRIEF.md` 10.15 to 10.40. Part numbers are those of the model and the part list; fasteners are named by their
McMaster-Carr number (`cad/p1/bought/fasteners.py`). (est.) = estimate. UNCONFIRMED = nobody has confirmed it yet.

**P1 with these filter cartridges is for induction and electric hobs only. Never on a gas flame. Food cooked under this
prototype is not eaten.** (brief 10.34 item 1)

**Nothing of r4 has been built yet.** Every step below was checked in the 3D model only (each part reaches its place:
the packages' assembly sweeps, section "How the order was checked" at the end). Your first build is the real test: if a
step does not work as written, stop and write down what happened.

Other guides: making the filter cartridges `FILTER_CARTRIDGE.md`; cleaning `CLEANING.md`.

---

## Tools

**Hex keys used: 1.3, 1.5, 2.0 and 2.5 mm.** The purchase list buys a metric hex key set with these sizes (the 1.3 mm
key is the one most sets lack: check it is in the set you buy, brief 10.35 item 4). **What you have:**
a 2 mm flat screwdriver (push-in terminals and the plungers); scissors; a sharp knife; a steel ruler; a multimeter;
tweezers; a sewing needle; a permanent black marker; masking tape; a torch.

**One tool added in r4: a soldering iron for the brass heat-set inserts** (brief 10.18 item 3, 10.23 item 1). A plain
40 W iron that takes a 1/4 in shank tip, with the two McMaster-Carr insert tips **92160A227 (M3)** and **92160A311 (M2)**.
If you have no iron, the purchase list has one with tips.

**From the house:** a bank card, a strip of printer paper, a bowl or pot 20 to 26 cm across with a folded towel (the
"bowl stand"), a flat board at least 340 mm across and 4 to 5 kg of books, baking paper, a bottle (roller), isopropyl
alcohol, cotton buds, a mug.

**Made aids from the order:** templates M-X03A to E, hub spanner M-X06a, nut key M-X06b, practice block M-X10 (two are
ordered). The cartridge's tools are in `FILTER_CARTRIDGE.md`.

**Consumables:** RTV108 (food-side silicone), RTV103 black (the dot over the nut's lock screw, L12, and under the plunger plugs, U15), DOWSIL 748 (near boards and filter), PTFE grease (Super Lube 21030),
Loctite 243 ("threadlocker", one drop), the white paint pen, foil tape, thermal paste, thermal pad.

No step needs calipers, gauges, a bench supply, a thermometer or a scale.

### Every key goes straight in. How hard to turn

- **Rim screws (2.0 mm key):** put the **long arm** of the key in the screw and turn by the **short arm** with thumb and
  forefinger. Stop when a firm push on the short arm no longer turns it (0.4 to 0.6 N m). **Never use the long arm as
  the lever**: it reaches 1.5 N m and a broken screw in a blind hole cannot be taken out at home. (R4_rim 6)
- **Screws into brass inserts (M3: 2.0 mm key for the column screws, 2.5 mm for the collar screws):** hold the key by its short end between thumb and one finger and turn
  until it stops. (R4_joint 13.1)
- **M2 flat-head screws into the light tray (1.3 mm key):** turn until the head is flush, **then stop** (about 0.05 N m).
  More crushes the printed tray. (R4_head 6)

---

## The fasteners of one lid (one table)

From the packages' hand-over notes and `bought/fasteners.py`. The order job writes the packs in the purchase list.

| Where (step) | Qty | What | McMaster-Carr | Key |
|---|---|---|---|---|
| Rim, from below (L8) | 12 | M3 x 8 flat head, 18-8 stainless | **92125A128** (nothing else) | 2.0 |
| Clamp-nut lock (L12) | 1 | M3 x 6 dog-point set screw, ISO 4028, A2 | **not McMaster**: Accu SSD-M3-6-A2 (brief 10.23 item 4) | 1.5 |
| Drum columns (U16) | 4 | M3 x 8 **low-head** socket screw, 18-8 stainless (head 5.5 x 2.0) | **92855A309** (brief 10.42 item 2) | 2.0 |
| Head base to collar (H2) | 4 | M3 x 8 socket head, 18-8 stainless, with flat washer | **91292A112** + washer **93475A210** | 2.5 |
| Fan board to hat (U8) | 3 | M3 x 5 button head, 18-8 stainless, with flat washer | **92095A177** + washer **93475A210** (brief 10.45 item 2; the model carries exactly this set) | 2.0 |
| Light tray and board to posts (H5) | 4 | M2 x 6 flat head, 18-8 stainless | **92125A052** | 1.3 |
| Motor base (U3) | 4 | M2 x 4 countersunk | **not McMaster**: the motor's own screws if they fit, else the r3 source (brief 10.23 item 4) | 1.3 |
| Bell face (U2) | 2 | M2 x 3 countersunk | **not McMaster**, as above | 1.3 |
| Wheel clamp ring (U1) | 3 | M2 x 4 countersunk | **not McMaster**, as above | 1.3 |
| **Inserts M3** (I1, I2) | 8 | brass heat-set insert M3 x 0.5, 4.3 mm long, for a 4.0 mm hole | **94459A130** (BP-70) | tip 92160A227 |
| **Inserts M2** (I3) | 4 | brass heat-set insert M2 x 0.4, 4.0 mm long, for a 3.3 mm hole | **94459A120** (BP-71) | tip 92160A311 |
| Ball plungers (U12) | 3 | ball-nose spring plunger M4 x 0.7 x 9, ball dia 2.5, slotted, 18-8 | **85015A46** (BP-72), data UNCONFIRMED | 2 mm screwdriver |
| Column sleeves (U16) | 4 | flanged steel sleeve M-S01 (made part) | - | - |
| Floor spacers (H2) | 4 | steel spacer M-S02 (made part) | - | - |
| Practice (I0) | 4 + 4 + 2 | two practice blocks M-X10 are ordered: on each, two M3 inserts, two M2 inserts and one plunger hole | from the packs above | - |

**Counts in one lid:** 37 screws (12 rim flat heads, 1 set screw, 4 M3 low-head and 4 M3 socket heads, 3 M3 button heads, 4 M2 flat
heads, 9 M2 countersunk on the motor side), 7 washers, 12 inserts (8 M3, 4 M2), 3 plungers. Plus 4 + 4 inserts and two
plunger holes for the two practice blocks (a plunger tried in a block is turned out again and used in the lid).

**Not one screw head may show from outside the finished lid** (brief 10.18 item 1). If you can see a screw anywhere
after a step, something is in the wrong place.

---

## Before you start (one evening)

1. **Six-wire cable (Molex 0151340601):** beep cavity 1 to 1 ... 6 to 6 with the meter. If 1 beeps to 6, the cable is
   the reversed kind: re-pin plug B with the needle as in `pcb/SIMPLIFIED_BUILD.md` section 5 (swap 1-6, 2-5, 3-4, one
   pair at a time). Beep again.
2. **Link plug (Molex 0151340501):** make it as in `pcb/SIMPLIFIED_BUILD.md` section 4: one wire looped from cavity 2
   to cavity 3 of one 5-way plug. Meter: cavity 2 beeps to cavity 3.
3. **Battery (Jauch pack):** meter across its two wires: 3.0 to 4.2 V with red = plus. Keep it away from the lid until
   step H4.
4. **Push-in terminals (WAGO 2060, both boards):** press the terminal's button with the 2 mm screwdriver, push the
   stripped wire in, release, tug gently: it must not move.
5. **Home prints** (your FDM printer): light tray M-G06 and three window segments M-G08 in plain white PETG; button
   M-G03 and USB cover M-G07 in black TPU if you print them (or ordered from PCBWay, see the order sheets); the cartridge's
   tools M-X01, M-X08, M-X09. Print a spare of each small part.
6. **Start the filter cartridges now** (`FILTER_CARTRIDGE.md`): they need about 4 days of curing, mostly waiting.
7. **The rim's arrival checks** (step L0 below) are done the day the machined parts arrive, within the shop's
   complaint time.

### Plan of days (est.)

| Day | Work | Waiting |
|---|---|---|
| 1 | Practice block, all twelve inserts (I0 to I3); cut the soft parts (L1); rim arrival checks (L0) | - |
| 1 | Close the rim (L2 to L8) and bond the pan silicone (L9) | 24 h under weight, 72 h without heat |
| 1 | Pilot sleeve into the lower drum (U11) | overnight |
| 2 | Hub, nut, lock (L10 to L13); fan group (U1 to U9) | - |
| 2 | Plungers and their setting (U12 to U15); close the drum (U16, U17) | 24 h before the lid is lifted by its head |
| 3 | Head (H0 to H9); cap, nozzle ring, basket (L14 to L17) | - |
| 4 to 5 | Cartridges finished; hot seal test (FILTER_CARTRIDGE 3.11); first fitting and power-on (F1, F2) | - |

---

## Part 1. Heat-set inserts first (all twelve, on the bare printed parts)

The inserts go in before anything else is fitted to these parts, because the iron needs the part bare and lying flat.

![I1: the four column inserts](img/inserts_columns.png)
*I1: the drum top upside down, seen from below: the four M3 inserts (brass) in the ends of the four round columns.*

![I2 and I3: collar and post inserts](img/inserts_collar_posts.png)
*I2 (left): the four M3 inserts in the drum top's collar round the neck. I3 (right): the four M2 inserts in the head
base's posts. Every insert position of the lid is in these two pictures.*

| Step | Part | Holes | Insert | Tip | Which way | Finished height |
|---|---|---|---|---|---|---|
| I1 | Drum top M-T01, **upside down** | the four round **columns** (dia 8.4) on its underside, holes dia 4.0 x 5.0 | 4 x **94459A130** (M3) | 92160A227 | into the column's end | **flush** with the column's end (press the hub spanner's flat plate on it until the plate sits on the column) |
| I2 | Drum top M-T01, **right way up** | the four holes in the **collar** round the neck, at (x +-16.0, y +-26.5) mm, dia 4.0 x 5.0, from the collar's top | 4 x **94459A130** (M3) | 92160A227 | into the collar's top face | **flush to 0.1 mm proud, never under** (the steel spacer sits on the brass) |
| I3 | Head base M-G01 (two are ordered) | the four **posts** (dia 8, each with a flat on its outside), holes dia 3.3 x 4.7 from the top | 4 x **94459A120** (M2) | 92160A311 | into the post's top | **flush to 0.1 mm under, never proud** |

### I0. Practise first (15 min)

On the practice block M-X10 (20 x 15 x 10 mm): two M3 inserts, two M2 inserts, and one ball plunger into the dia 3.5
hole with the 2 mm screwdriver. **Look at the plunger: which end has the slot?** Write it down; step U12 needs it.
The plunger must turn in firmly without the slot tearing. (brief 10.37 item 8; lead's notes for the guides item 4)

### How to set one insert

1. Iron on, tip fitted, **about 220 to 250 C for this nylon (est.)**; wait 2 minutes for the tip to heat through. If
   your iron has no dial: the nylon should soften under the insert in 3 to 5 s; if it smokes or bubbles, it is too hot.
2. The part lies flat on the table, the hole straight up. Set the insert on the hole, **knurled end down, small chamfer
   down** (the tip's end goes into the insert's thread).
3. Put the tip into the insert and let it sink **by its own heat and a light push** (no force): about 5 to 10 s. Keep the
   iron upright; a crooked insert is worse than a slow one.
4. Stop when it stands **about 0.3 mm proud** (a hair above the face). Take the iron away.
5. **At once** press a flat steel face on it (the hub spanner's flat plate, or the steel ruler laid flat) until the
   steel lies on the nylon round the insert. Hold it **one minute** while it cools.
6. Trim any raised ring of nylon with the knife, flat with the face.
7. **Check:** the face is flat (lay the ruler across: no rocking on the insert); a screw turns in by hand with no
   force; the insert does not turn when the screw is tightened lightly.

**A crooked insert:** heat it, thread a screw in, pull it out hot with the screw, let the hole cool, set a new insert.
On the head base's posts there is only 0.82 mm of nylon beside the M2 insert (brief 10.31 item 6): set it slowly; if
the post's outer flat bulges, shave the bulge with the knife until the head's cap drops on. A spoiled post: use the
second head base.

---

## Part 2. The lower lid (glass, rim, hub, cap, cartridge, basket)

![The lower lid from above](img/lower_lid_above.png)
*The finished lower lid from above: the three solid lock blocks on the hub, the cap's chimney, the glass and the rim.*

### L0. Rim arrival checks (before anything is assembled; no measuring tool) (R4_rim 6.1)

| # | What | Pass |
|---|---|---|
| 1 | Top ring M-D05 alone, bosses up. Look at its top face | No hole, no mark, no dimple over the twelve bosses |
| 2 | Run **one rim screw (only 92125A128)** by hand into each of the twelve bosses until its head touches the boss end | The head touches the boss end at every boss. **A gap under the head = the thread is too short: the part goes back** |
| 3 | A screw stiff from the first turns: run it in and out twice with a trace of the PTFE grease | It then runs by hand. If not: the part goes back. Do not force it |
| 4 | Dry fit, upside down: top ring face down on a towel, bosses up; lower the seat ring M-D02 onto it, walls down; **turn the seat ring clockwise until it stops** | It drops flat and stops within 30 degrees |
| 5 | Fit all twelve screws by hand; tighten with the short-arm grip | Each runs in (about 9 turns) and ends in the middle of its countersink |
| 6 | **Paper strip:** try to push a strip of printer paper (0.1 mm) into the joint line from outside, all round | It does not enter anywhere. A hairline of light at the twelve small vents is normal |
| 7 | **Bank card:** stand its long edge on the recess floor over each head, torch behind; draw a fingernail across the head | The card does not rock, no light under it, the nail does not catch |
| 8 | Fingernail across the joint line outside | Ring and band feel like one surface |
| 9 | **Tape tick:** one strip of masking tape across the joint line on the band's outside; cut it along the joint with the knife | One half stays on each ring: they show where the top ring sits |
| 10 | Take the twelve screws out; lift the rings apart | - |
| 11 | The two red pan-silicone sheets: lay each on a printed page | The print does not show through; each is flat, 2 mm, a 350 mm circle fits |

### L1. Cut the soft parts

- **S1 pan silicone** from the **first** opaque red 2 mm sheet with template M-X03A. **Only cut it now; it is bonded last
  (L9).** The second sheet is the **spare**: when the rim is ever opened, S1 is destroyed and the spare ring is cut.
- **S2** seat gasket (1.6 sheet, M-X03B); **G1 hub gasket from the black 1.6 mm silicone sheet** of purchase line 11b
  (50 to 60 Shore A: either works, the hub clamps metal on metal) (template M-X03C; then
  trim a knife's width off its outside, so it ends 0.3 mm inside the hub's flange: no pale edge may show in the air
  gap) (brief 10.32 item 4); **G2** (0.8 sheet, M-X03D); **G6** (0.8 sheet, scissors and ruler).
- **S3** edge tube 890 mm (4 x 6 tube); **S7** 302 mm and **S4** six pieces of 8 mm (2 x 3 tube); **S5** cord 456 mm.
- The 40-mesh cloth for the basket on template M-X03E (the offcuts make the cartridges' carbon discs: keep them).
- **Check:** cut edges smooth, no nicks.

r3's G7 band and G8 wrap are gone (the cartridge replaced them).

### L2 to L6. Stack the rim the right way up (as r3)

| Step | Do | Check |
|---|---|---|
| L2 | Seat ring M-D02 on the table, band up (the side with the two walls and the twelve pads) | - |
| L3 | **S2** onto the web, out to the wall | Lies flat |
| L4 | **Glass dome M-D01** onto S2, hole up, centred by eye in the wall | - |
| L5 | **Edge tube S3**, joined end to end, pressed down into the groove all the way round | Even all round |
| L6 | **Top ring M-D05** on, bosses down between the walls, **with its half of the tape tick 1 to 3 mm to the right of the band's half** as you face it. **Turn the ring clockwise (its near side moves left) until it stops**: the two halves of the tick line up. Do not slide it far over the tube. **Torch at the slit between ring and glass:** the tube lies evenly under the ring; ring to glass an even 1 to 2.5 mm. Then **four strips of masking tape**, about 80 mm each, a quarter turn apart, each midway between two screw places: from the ring's top face, down the band, round the brim's edge, onto the underside | The ring lies on the band all round; from the side, no gap |

**One rule whenever the two rings are put together:** the ring that is on top is turned **clockwise as you look down on
it, until it stops**, like closing a jar. (It stays true when the lid is upside down.)

### L7. Turn the lid over (the rim is closed upside down, because the screws come from below)

Hands at 3 and 9 o'clock, thumbs on the top ring, fingers under the brim. Turn the lid over and set the dome down in the
**bowl stand** (bowl 20 to 26 cm across with a folded towel). The glass lies in the bowl, the seat ring lies on the
glass, the tape holds the top ring.

**Check:** it sits steady. Look through one screw hole with the torch: the thread hole is in the middle. If you see bare
metal, the ring was turned the wrong way or has crept: turn the lid back and repeat L6.

![The rim upside down: the twelve screws from below](img/rim_from_below.png)
*The rim seen from below, pan silicone not yet fitted: the twelve flat heads sit in the seat ring's countersinks.*

### L8. The twelve rim screws (from below)

- **Fasteners:** 12 x **M3 x 8 flat head 92125A128**, nothing else. **Key 2.0 mm, short-arm grip.**
- A trace of PTFE grease on the first threads of each screw (none on the head).
- **Start all twelve by hand, three turns or more each, before any is tightened.** Do not hold the ring against its
  stop: it moves back a quarter of a millimetre as the screws pull in.
- Tighten in a star pattern in **two rounds**, with the short-arm grip. Pull the four tape strips and the tick off.
- **Check: bank card and fingernail over every head** (L0 check 7). **No gap in the joint line.**

**L8+ (the rim definition's step 7b+): the last chance to put the tube right.** Turn the closed rim the right way up
onto the table (it is screwed: nothing is loose). Torch at the slit: the tube lies evenly under the ring all round and is
not pinched; ring to glass an even 1 to 2.5 mm. Push the glass sideways with a thumb: it does not move. Paper strip at the
joint line: it does not enter. Turn it back into the bowl. **After L9 the tube can only be reached by destroying S1.**

### L9. Bond the pan silicone S1 over the heads

1. Wipe the recess, the heads and S1 with isopropyl alcohol.
2. Lay a **12 mm square of baking paper on each screw head**, and a small dot of RTV108 on top of each square (it sticks
   the square to S1, not to the screw, so the screws can be undone later).
3. RTV108, about 8 to 10 g in all: **one bead 5 mm outside the inner lip, one bead 5 mm inside the outer lip, and a
   closed sealant ring about 20 mm across round each paper square** (no sealant on the heads). The sealant ring keeps
   water in the band from creeping under S1.
4. Lay S1 in. Roll it down along both beads with a bottle.
5. A board **at least 340 mm across in every direction** on it, and **4 to 5 kg** of books on the board.
6. If the shop sent an anodised test piece: bond a 30 mm offcut of the sheet on it (for the peel test).
7. **24 h**, then the weight comes off and work goes on with the hub. **No heat for 72 h.**
- **Check after 72 h:** S1 stands about 1.0 mm proud of the lips; try to lift its outer edge with a fingernail at three
  places: it does not lift.

Opening the rim later (a broken glass, the tube or S2) uses up S1: `R4_rim.md` section 6.3; cut the spare ring from the
second sheet, then order a new sheet.

### L10. Hub M-H01

S7 and the **black G1** under its flange; a film of PTFE grease on the thread; hub down through the glass hole from above.
The hub has **three solid lock blocks**; the widest one is the key (the upper lid fits one way only).

### L11. Nut M-H02

G6 on its collar, G2 on the nut. Turn the lid over (into the bowl stand) and run the nut on by hand from below,
**clockwise** (right-hand thread), about 4.3 turns to touch-down.

### L12. Tighten and lock the nut

1. **Hub spanner M-X06a** on the hub from above: its stepped notches fit over the three blocks **one way only**; it lies
   on the hub's relieved flange. **Nut key M-X06b** on the nut from below. **Tighten clockwise by feel** (a firm one-hand
   pull). **Check:** the hub did not turn with the nut.
2. **Lock:** line one sight notch of the nut up with a notch in the hub's sleeve; a dab of RTV108 on the **M3 x 6
   dog-point set screw** (Accu SSD-M3-6-A2; not a McMaster part), run it in from below with the **1.5 mm key** until it
   touches, back off a quarter turn. **Check:** the screw's end stands about 1 mm out of its lump; much further out means
   it is on the sleeve's end, not in a notch. **Then cover the screw's end with a dot of black silicone** (RTV103 black,
   purchase line 20b; brief 10.49 item 2): without it the bright end can be seen through the glass from the cook's
   left-front. Let it skin over (about 20 min) before the lid is turned.
3. Paint a mark across hub and glass with the white paint pen (it shows if the hub ever turns).

### L13. Cartridge cap M-C01 and nozzle ring M-C02

1. Fill the cap's three engraved lines, the word LOCK and the arrow with the white paint pen; wipe the face; let it dry.
2. Cap upside down: the six **S4** pads on the ledge. (No carbon goes into the cap in r4: the carbon is in the cartridge.)
3. **Nozzle ring M-C02** snapped over the cap's land. **Check:** it rests on all six pads without rocking.

### L14. Mesh into the basket

Bond the 40-mesh sleeve inside the basket M-K01's cone with RTV108 (as r3). Let it cure 24 h before the basket is
washed. The basket now has a thin **turned hook band** round the outside of its rim: that is where a fingernail pulls it
off (brief 10.34 item 3).

### L15. Cap into the lid

Cord **S5** into the cap's skirt groove. Lid upside down in the bowl stand: cap's three ears into the entry legs, push,
**turn 20 degrees clockwise as you look into the upturned lid**, until it drops into the detent.
**Check:** the three sight marks meet the three notches (seen through the glass).

### L16. Cartridge in (when the cartridges are finished: `FILTER_CARTRIDGE.md`)

Lid still upside down: **cup first into the chimney, any angle**; it drops in. Push the flange down **with flat fingers
all round its edge** until it stops. Never press the middle.
**Check:** the flange lies flat and level, the same height all round; pressing its edge moves nothing.

![The cartridge in the upturned lid, basket off](img/cartridge_in_lid.png)
*Lid upside down, basket off: the grey frame with the cream pleated filter and its two hook tabs.*

### L17. Basket on

Notches over the keys, push until it clicks. **If the basket does not go fully on, the cartridge is not home:** take
the basket off, push the flange's edge down, try again. Never force the basket.

---

## Part 3. The upper lid (fan, drum, head)

### U1 to U3. The fan group (as r3)

| Step | Do | Fasteners, key | Check |
|---|---|---|---|
| U1 | **Wheel M-FW02 onto the hub cup M-FW03's flange** (pins into the notches), clamp ring M-FW05 on | 3 x M2 x 4 countersunk from above, **1.3 key**, one drop of threadlocker each | Ring flat on the wheel |
| U2 | **Cup and wheel onto the motor's bell**: shaft stub into the bore | 2 x M2 x 3 countersunk from below through the wheel's eye, **1.3 key** | The wheel spins true by eye |
| U3 | **Motor into the hat M-T02**: a smear of thermal paste on the motor's base; leads through the hat's slot | 4 x M2 x 4 countersunk from above into the base, **1.3 key**, threadlocker | Each head goes flush. **A screw that stops before flush is too long: stop, do not force it** (it would press the windings). The bell still turns freely |

**Motor screw lengths (brief 10.13 item 3):** the maker does not publish the thread depths. M2 x 4 leaves 2.05 to 2.35 mm
in the base and M2 x 3 leaves 1.4 mm in the bell face (from the published 2 to 3 mm; UNCONFIRMED).

> **Boxed note: the Amazon four-pack of motors (brief 10.25)**
>
> The four-pack that an Amazon search shows first (sold as "2004 Plus 1800KV" by LANNRC / SparkHobby, ASIN B0D266RKY6,
> option "4pcs 2004 1800kv") is **very probably a different motor** from the FlyFishRC Flash 2004 the lid is drawn
> for: the same class, but about 1.0 mm shorter (25.7 x 15.5 mm against 26.0 x 16.5 mm), and its listings disagree on
> the shaft. It is cheaper. **Use it only if all three ruler checks pass when it arrives:**
> 1. the shaft end that sticks out of the bell is **1.5 mm** thick (the hub cup's bore);
> 2. the bell face has **two threaded M2 holes 5 mm apart**;
> 3. the base has **four M2 holes on a 12 mm square**.
>
> Then fit it with **1.0 mm of M2 washers between its base and the hat** (so the wheel sits at the drawn height) and
> motor screws **1 mm longer** (M2 x 5 in the base). Nothing in the model changes for it. If any check fails, use the
> genuine FlyFishRC motor (the purchase list's main line).

### U4 to U6. Fan group into the drum top

| Step | Do | Check |
|---|---|---|
| U4 | **Four sponge pads** (BP-42, 3.2 mm silicone sponge) on the drum top's pilasters | - |
| U5 | Drum top M-T01 (inserts already in, I1 and I2) upside down on a mug. The hat into the opening from below, its notch on the key, pressed until its flange is flush (crush ribs) | **The wheel turns by hand without a sound.** If it rubs at the top: shim washers under the motor. If it rubs at the bottom: shims between the bell face and the cup (then M2 x 4 there) |

### U7 to U10. The fan board and its wires

| Step | Do | Fasteners, key | Check |
|---|---|---|---|
| U7 | A 30 mm disc of thermal pad on the hat boss | - | Cut open over the lead slot |
| U8 | **Fan board M-E02** over the neck, motor leads up through its slot, onto the three posts | 3 x M3 x 5 button head with washers 93475A210, **2.0 key**, firm by hand | Board flat |
| U9 | **Motor leads into fan J1** (marked MOTOR U V W): cut so that 8 mm stripped reaches each pole; push in, any order | - | Tug test |
| U10 | **The two hand tie-offs (the motor never runs without them; brief 10.13 item 1, `pcb/SIMPLIFIED_BUILD.md` sections 3 and 4):** (a) **wire link in fan J3** (marked THERMOSTAT): 30 mm of the red 22 AWG wire, 8 mm stripped and twisted at each end, bent into a U, one end in each pole. (b) **Link plug in fan J5** (marked DRUM CABLE): push it in until it clicks, its loop down through notch N3 | - | Tug test on the link; the plug clicked |
| U10b | **Head cable** (six-wire) into fan J4 (HEAD CABLE). **Supply wires** (2 x 140 mm, 8 mm stripped) into fan J2 (SUPPLY IN): **red into +, black into −** | - | Tug tests |

### U11. Pilot sleeve into the lower drum (day 1: it cures overnight)

Lower drum M-FW01 upside down.
1. **Inlet guard M-F01** with its 0.5 mm silicone ring into the recess, as r3.
2. **Pilot sleeve M-F02** (black turned aluminium): a thin bead of RTV108 round the drum's land. Hold the sleeve with its
   **three notches at the three catches**, push it up against the land, **turn it 60 degrees**: it now hangs on the catches.
3. Wipe off what is squeezed out. **Leave it overnight.** No sponge, no cutting, no measuring.
- **Check after the cure (brief 10.37 item 6): the sleeve cannot be moved by hand.**

The guard is now held behind the bonded sleeve; it is wiped in place from then on (`CLEANING.md`).

### U12 to U15. The three ball plungers and setting the down stops (once)

The plungers push the upper lid up against the hub's lugs (no play) and give the click. They are set once, by feel.

| Step | Do | Tool |
|---|---|---|
| U12 | **Plungers into the lower drum** (3 x **85015A46**), threaded straight into the nylon (no inserts). **Slot at the back end (the usual kind):** screw each one in **from above**, ball first, until the ball's end is about level with the boss's lower face. **Slot at the ball end:** screw it in from below, back end first, to the same place. Turn steadily; if it stalls, back out a turn, then go on | 2 mm screwdriver |
| U13 | **Set the down stops** on the finished lower lid (it must be done; Part 2), with the **lower drum alone** (sleeve and plungers in, no drum top): see below | 2 mm screwdriver |
| U14 | Draw a marker line across each plunger's end and its boss (a line that has moved shows a plunger that has turned) | marker |
| U15 | **Plugs M-F04:** a touch of the black RTV103 (purchase line 20b; brief 10.49 item 2) under each plug's head, then press the plug's ribbed pin into the top of the plunger's hole until the head sits down. It must need a pick to come out (brief 10.37 item 4) | thumb |

**Setting the down stops (R4_joint 13.2):**
1. Put the lower drum on the hub and turn it clockwise to the stop.
2. Hold the drum's edge above one plunger. Press that edge down and let go, a few times. You feel and hear a small knock.
3. Turn that plunger **in** (clockwise seen from above) a quarter turn. Try the knock again. Go on, a quarter turn at a
   time, until the knock is gone. The plunger then turns hard all at once: its body is on the hub. **Stop. Do not force it.**
4. Turn it **back one eighth of a turn**: the slot moves through half a right angle (12 o'clock to half past ten).
5. The same at the other two plungers.
6. Twist the drum off and on three times. Each time: free turn, rising resistance, clack, firm stop. Press each edge: no knock.

If the slot is at the ball end, the same is done from below in steps: drum off, a quarter turn on each plunger, drum on,
feel; at the end, one eighth back. It takes about ten fittings.

![The upper lid from below](img/upper_lid_below.png)
*The upper lid from below: the black pilot sleeve in the middle, the three plunger bosses with their balls, the three
claws in the skirt, the four column pockets (closed by the black caps M-F05 after U17).*

### U16. Close the drum (four columns)

Lower drum (pilot sleeve cured, plungers set, plugs in) onto the drum top (upside down on the mug), motor leads and wires
inside. Into each of the **four pockets** on the lower drum's underside:
1. a pea of RTV108 on the pocket floor;
2. the **flanged steel sleeve M-S01, flange towards you**: push its barrel into the hole's three crush ribs;
3. **M3 x 8 low-head socket screw 92855A309** (not the taller 91292A112 of the head: brief 10.42 item 2), **2.0 mm key**
   held by its short end, turned until it stops.

- **Check: lay the ruler across each pocket: it must not touch the screw's head.** (A sleeve put in the wrong way round
  leaves the head 2.6 mm proud.)
- **Check:** the two drum halves do not move on each other sideways or in twist (the crush ribs locate them).
- Clean the pockets with a cotton bud. **Leave it 24 hours before the lid is lifted by its head.**

### U17. Black caps over the column screws (brief 10.37 item 10)

Press one **black cap M-F05** (a disc dia 6.6 x 1.0 mm with three crush ribs) into each of the four pockets by thumb,
**flush with the drum's underside** (brief 10.42 item 2). A knife tip in its chamfer groove takes it out when the drum is
opened. Four are fitted; eight are ordered. **Check:** seen from below, nothing bright shows in the pockets; a cap does not come out when you run a
finger over it. (The release model carries the four caps.)

---

## Part 4. The head

![The head opened: what goes in, in order](img/head_exploded.png)
*The head's parts from the model, pulled apart along the axis, from the bottom: the four collar screws and the floor's
thin silicone ring (they sit inside the base), the base with its brass post inserts, latch bolt and the battery pack,
the white board, the light tray with its pads and screws, the white window segments, the cap, the button.*

| Step | Do | Fasteners, key | Check |
|---|---|---|---|
| H0 | Inserts are in the collar (I2) and the posts (I3). **Latch bolt M-G09** into its guide on the base from above; push it in with a finger and let go: it springs out | - | It slides freely; if not, sand its sides lightly |
| H1 | **Foil disc** dia 70 from the foil tape under the base's floor, cut open over the two slots (it must not show under the foot) | knife | - |
| H2 | **Base M-G01 onto the collar**: supply wires up the back slot, head cable up the front slot. At each of the four floor bosses: a **steel spacer M-S02** dropped in (it stands on the collar's insert), a two-layer **silicone washer** (0.5 sheet), a **steel washer 93475A210**, then **M3 x 8 socket head 91292A112** | 4 screws, **2.5 key**, short-end grip | The base does not rock |
| H3 | **Sponge disc** dia 53 (0.8 mm silicone sponge, replaces r3's aerogel) into the floor's recess, the silicone ring round it, the **spreader plate M-G05** on top, tape side up (both are cut back at the bolt's guide). Sponge plugs round the wires in both slots | scissors | The plate lies flat |
| H4 | **Board M-E01 (white):** with the marker, blacken a **strip 10 mm wide on the board's underside right beside the USB socket** (x -5 to +5 mm, the strip that shows as two hairlines in the open port; brief 10.40 item 8) and the board's edge 8 mm wide over the socket. Hold the board beside the head on its cables. **Supply wires into head J3 (FAN): red into +, black into −. Head cable into head J5** from below. Meter: head J3 + beeps to fan J2 +. **Battery, USB-C unplugged:** meter its wires once more (red = +); pack into its pocket with its foam spacers, wire end to the left; **red into head J2 +, black into −** (J2 PACK), 8 mm stripped (thinner than 24 AWG: strip 16 mm, fold back double, twist) | marker, meter, screwdriver | Tug tests. The board's lights may run their start pattern |
| H5 | Wire slack folded into the spaces beside the posts, inside the rim wall. **Lower the board 1.2 mm towards the cook onto the four posts, then slide it back until it stops** (its edge meets the USB shroud; the socket's nose comes down behind the brow, then slides into its frame). **Light tray M-G06** (white PETG) on the board. **4 x M2 x 6 flat head 92125A052** through the tray's lugs and the board into the post inserts | **1.3 key: flush, then stop** | Run a finger round the board's edge: no wire outside the rim wall |
| H6 | **The cap, on the bench, upside down:** (a) stick three foil strips (4 x 46 mm, cut from the foil tape) under the top plate over the three light slots; (b) press the three **window segments M-G08** into their slots from inside until they stop (they go in one way only; no glue; crush ribs hold them); (c) **button M-G03**: a thin film of RTV108 in the cap's cone seat, then press the TPU button in **from above** until its retaining bead snaps under the plate's hole (brief 10.40 item 2); (d) **USB cover M-G07**: flange in through the opening, strap into its notch, tongue flush | - | Segments do not fall out when the cap is shaken; the button needs a deliberate fingernail pull to come out and sits flush all round |
| H7 | **Cap on (brief 10.31 item 2):** hold it **12 degrees clockwise of home** (the USB opening about 8 mm to the left of the socket, seen from the back), lower it straight down over the board, then **turn it counter-clockwise until it clicks** (the bolt snaps into its pocket). No cable may be plugged in while the cap is turned | - | It turns home with a firm, easy turn and clicks; no tick when the lid is shaken; it does not turn back; **one even 0.5 mm shadow line** all round over the foot |
| H8 | **If the cap ticks or will not turn home** (R4_head 9 step H7, as a remedy): the light tray as modelled has one pad height (pad tops 0.20 mm under the cap's plate). If the cap ticks or lifts, print the tray with pads 0.2 mm taller; if it will not turn home, 0.2 mm lower (ten-minute prints). Button: it should click at a light press and come back; if it is held down, sand its centre pad's underside lightly | 1.3 key, pinhole tool | As H7; the button clicks at a light press (about 3 N, est.) and comes back |
| H9 | USB cover in: it goes in flush; a fingernail in its scallop pulls it out (it hangs on its strap) | - | Flush |

**First fitting of the cap:** four small crush lands on the base centre the locked cap (no side play); the cap's four pads
ride onto them only in the last 2 degrees of the turn, so it tightens at the end. **If the cap is stiff in its last 2
degrees, take a few strokes of a fine file off each of the four lands on the base** (brief 10.46 item 1): a land that is
too tight can be mended, one that is too loose cannot.

**How even the light is:** about 1.5 to 2.5 to 1 between the brightest and the darkest place along each side segment and
about 3 to 1 along the front segment (est., from a light model, brief 10.48 item 6). The first print of the bench test
(order guide, gate L) is the graded front segment; keep whichever segments look most even.

![The head from above](img/head_top.png)
*The closed head from above: one black unit, the small recessed button, the three white chamfer segments (right, left,
front). No screw, no slit on top.*

![The head's left side: the release pinhole](img/head_left_pinhole.png)
*The head from the cook's left, close up (the cap is drawn light grey here so that the hole shows; the real cap is
black): the dia 2.0 mm pinhole in the cap's side wall, in a plain disc in the ring of raised grip ribs. Push the 1.3 mm key in here to open the
cap.*

---

## Part 5. First fitting, first power-on

### F1. Upper lid onto the lower lid (R4_joint 13.3, 13.4)

1. Hold the upper lid by the head. Find the **small triangle** on the drum's top edge; hold it over the **wide block** of
   the hub.
2. **Set it down level**, then turn. It drops in. (Without looking: set it down anywhere and turn clockwise until it
   drops level.)
3. **Turn clockwise** (seen from above), about three finger widths at the drum's edge (about 30 degrees), until it
   **clacks and stops**. LOCK faces the cook.

**First-fit checks (no measuring tool):**
1. The drum drops in at **one place only**. Try it at other places: it must stay high.
2. It turns to a clack and a stop.
3. Locked, press down on the drum's edge all round and push the head sideways: no knock, no shift you can see.
4. Lift the whole lid by the head, tip it, shake it lightly: nothing moves.
5. Twist it off and on five times. If the twist is too stiff for one dry hand: a drop of PTFE grease on each of the three
   lug undersides.
6. Look through the fresh-air gap at eye level, all round: an even black base, nothing pale, no screw.
7. Look at the whole lid from below through the glass, and from the side: **no screw head anywhere.**
8. **After the first two cooks, and then twice a year:** check 3 again. A knock means the nylon has settled: open the
   drum (the four caps out with a knife tip, four low-head screws out with the 2.0 key), plug out, that plunger a sixteenth of a turn in, try on
   the hub as in U13, plug in with RTV108, fresh RTV108 under the sleeve flanges, screws and caps in.

### F2. First power-on (only once the firmware is flashed; the firmware is not written yet)

1. Pull the USB cover out (it hangs on its strap). Plug in a 5 V USB-C charger. **The light shows charging:** the
   segments fill one after another (front, front + right, all three), then start again. Fully charged: all three steady
   and dim.
2. Unplug. **Hold the button 0.6 s:** the front segment fades up while you hold, then the fan starts.
3. Short presses step the speed: one, two, three segments lit = Low, Medium, High.
4. **Fan direction:** with the upper lid lifted off and held upside down, look up through the inlet guard with the torch
   at Low: seen from below the wheel turns **clockwise** (counter-clockwise seen from above). If not: swap any two motor
   leads in fan J1 (fan off, battery out first: open the head as in "Changing the battery" below; or set the driver's
   direction bit in the firmware).
5. Upper lid on (F1). Hold a strip of tissue under the basket's slots: it is pulled in. Air comes out of the seam round
   the drum.
6. **Hold the button 2 s:** off.
7. **Before the first cook:** the cartridges' hot seal test (`FILTER_CARTRIDGE.md` 3.11), then one warm run without food.

![The finished lid](img/lid_finished.png)
*The finished lid r4 from the cook's side.*

---

## Using it

### Fitting and taking off the upper lid (the twist-lock)

- **On:** hold it by the head, triangle over the wide block, **set it down level, then turn clockwise** until it clacks
  and stops (about 30 degrees).
- **Off:** lift the lid off the pan. Let it cool 10 to 15 minutes, or hold the rim with a dry cloth. Hold the rim or the
  basket with one hand, turn the head **anti-clockwise** until it runs free, lift it off.
- **Lift the lid by the head only.** The rim, the seat ring and the glass are hot bare metal and glass after cooking.

### The button (one small recessed button in the middle of the head)

| You do | It does |
|---|---|
| **Hold 0.6 s** (fan off) | The front segment fades up while you hold; then the fan starts at Low |
| **Short press** (fan on) | Next speed: Low, Medium, High, then Low again (one, two, three segments lit). A short press never switches off |
| **Hold 2 s** (fan on) | Off |
| Nothing for **45 minutes** | The fan switches itself off (so a lid started by accident in a drawer cannot empty its battery) |
| Button held for more than 5 s (something lying on it) | Fan off; the button is ignored until it is released |
| **Hold 10 s with the charger plugged in** | Resets the filter counter (only after a new cartridge is in) |

The button is set 0.5 mm into a shallow dish and needs a 0.6 s hold, so a utensil in a drawer cannot start it.

### The light (white only: brief 10.35 item 2)

The light is a lit chamfer round the head's top edge in three segments: front, right, left (the back stays dark).

| State | What you see |
|---|---|
| Low / Medium / High | one / two / three segments steady (front, then right, then left); brighter for 5 s after a press, then dimmer |
| Charging (USB in) | the segments fill one after the other (front, front + right, all three), then all off, repeat |
| Charged | all three steady and dim |
| Battery low | the front segment blinks twice every few seconds, over whatever else is lit |
| Battery hot (over 45 C) | the right and the left segment blink in turn, once a second: lift the lid off the pan and let it cool |
| **Change filter** | all three pulse slowly for 10 s when you switch on |
| Fault | all three blink fast (about four times a second), nothing else lit. Switch off, lift the lid off the pan, let it cool; if it comes back, open the head and check the plugs |

The exact timings are first values for the firmware (`firmware/REQUIREMENTS_r4.md`); they are tuned on the first board.

### The filter cartridge

- It lasts about **20 hours of fan running** (est.; High wears it faster than Low). When the light shows **change filter**,
  change it (`FILTER_CARTRIDGE.md` section 2), then plug in the charger and hold the button 10 s.
- **Each time the basket is off, look:** the cream filter must be there. A black hole means no cartridge: never run the
  lid without one.
- Switch the fan on **before** the lid goes on the pan, and leave it on until the lid is off the pan (otherwise steam
  and fumes rise into the hub's air passage).

### Charging

![USB-C cover out](img/usb_open.png)
*The USB-C port with the cover out: only black nylon and the socket's mouth.*

- Any 5 V USB-C phone charger. Pull the USB cover out by its scallop; it hangs on its strap. Push it back in flush after.
- **The fan never runs while USB-C is plugged in.** Charging waits by itself while the battery is too hot or too cold.
- A full charge takes about 2 to 3 hours (est.).

### Opening the head (only to change the battery pack: brief 10.38)

1. Unplug the USB cable. Upper lid off, set on a towel.
2. Push the short end of the **1.3 mm hex key** (or an opened paper clip) **straight into the pinhole in the cap's left
   side wall** (the cook's left), straight in, about 3 mm (est.), until it stops: its tip has pushed the latch bolt in.
3. With the key still in, **turn the cap clockwise** (seen from above) about 12 degrees (8 mm at its edge); the key
   turns with the cap. Lift the cap off. The cover, the segments and the button stay in it.
4. Four M2 screws out (1.3 key), tray off. **Slide the board 1.2 mm towards the cook, then lift it** on its cables (lifted
   straight up, the socket would pry on the shroud).
5. Pack wires out of J2 (press the terminal's button), pack out. New pack: meter first (red = +), wires in, pack in.
6. Board lowered 1.2 mm forward, slid back; tray; four screws flush, then stop. Finger round the edge for wires. Cap on as
   H7.

### Do not

- **Never on a gas flame, and never on a high flame of any kind:** the filter and the printed frame soften at the
  160 to 166 C a gas flame gives (est.).
- **Food cooked under this prototype is not eaten.**
- **The upper lid (drum and head) never goes in water or under the tap:** it holds the motor, the boards and the battery.
  Wipe it only.
- No anodised part (rim, hub, nut, cap, basket) in the dishwasher. See `CLEANING.md`.
- Do not lift the lid by the rim or the glass.
- Do not connect the battery with USB-C plugged in, and always check its polarity first (red = +): the board's reverse
  protection does not work while USB-C is plugged in.
- Do not reset the filter counter without changing the cartridge.
- After washing, hold the lower lid upside down for **five seconds**: water in the rim's hollow band runs out of its
  twelve small vents.

---

## How the order was checked (for the lead and for a later session)

- The steps follow the assembly steps the r4 model gives each part (`asm_step` in the modules: rim L4, L7, L7b, L7c;
  cartridge L14; drum D1, D4a to D5; head H0 to H7; fan A2 to A4, B4) and the packages' assembly sweeps, all 0 mm3 of
  overlap: the twist-lock (J5, 74 positions, `docs/r4/HANDOVER_joint.md`), the rim's top ring lowered onto the band
  (RIM-A1, RIM-09b), the cartridge's turning and lift-out sweeps (`HANDOVER_cart.md`), and the head's cap lowered and
  turned home (HEAD-M04, `HANDOVER_head.md`).
- The fasteners come from the packages' hand-over notes and `bought/fasteners.py`. `cad/p1/out/fasteners_r4.csv` (the
  integration's count) did not exist when this page was written; compare the table above with it when it does.
- The pictures were made from the model with `cad/p1/review/r4_tools.picture` (list in `img/README.md`).
