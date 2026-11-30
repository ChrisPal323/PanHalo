# Round r4: the replacement cartridge, reviewed from the founder's eye and the user's hands (30 November 2026)

Reviewed: `R4_cartridge.md` (the part) and `R4_cartridge_use.md` (making, changing, life, cleaning, product), both written
from `R4_cartridge_baseline.md`. I did not write them. The general review is `R4_cart_review.md`; this one looks only
at what a person sees and does. Classes: **BLOCKER** (the founder's complaint is not answered, or a person cannot do
the step), **MAJOR**, **MINOR**. (est.) = estimate; UNCONFIRMED = nobody has confirmed it.

How I checked:
- `review/cart_hands/ch_pictures.py` builds the frame M-C10 and grid M-C11 with the definition's own mock-up functions
  (`lid/cart_mockup.py`, imported unchanged), adds what the founder will hold: the pack (dia 134, cut from the r3 pack
  model), the potting ring, the two pitch beads, the carbon, the lip, all in the ordered colours (frame natural grey);
  puts it into the r3 lower lid (glass, rim, hub, nut, cap, nozzle ring, cord) and cuts the 8.0 tell-tale notch into
  the r3 basket. Pictures `ch_01` to `ch_06` in that folder; I looked at each one.
- `review/cart_hands/ch_numbers.py` (`ch_numbers.out`): the hand numbers (drawer effect of the cup, spoke stress under a
  hand, pinch forces, lip cut tolerance, centring the cup, items per cartridge).

## 1. Verdict in short

The cartridge answers the founder's main wish well: one throw-away unit, no glass fibre, no tool and no sealant at a
change, wrong way up impossible, carbon closed in for good, cheaper than r3's machined frame. From the dirty side, in
the upturned lid, it looks like an orderly panel filter (`ch_01`). What a person sees and does with it has four real
problems: the tell-tale notch is a cut in a finished metal part, seen through the glass from the side with the red
cord in it, for a weak signal (F4, the one BLOCKER: the founder rejected r3 for exactly this kind of look); the cup
wedges if the cartridge is pulled out by one tab (F2); the spokes break under the most natural hand action, pressing
the middle (F3); and the first step of every change, pulling the basket off, needs a grip a greasy hand does not have
(F5). The two files still give the founder two different cartridges to make (F6). None of the changes needs the cap
to change.

## 2. The founder's sentences, one by one

| Founder's words | Would the founder say "yes, that is what I meant"? | Findings |
|---|---|---|
| "cannot have glass fiber near food ... filters need to be reasonably safe" | **Yes.** Every material is named, the Filtrete media gets a lighter test, the carbon is closed by wire cloth on both faces and sits after the pack, the whole cartridge is behind the basket's mesh. Nothing on the dirty face can fall: the pitch beads and potting are cured silicone above the mesh | - |
| "we can make replacement filter cartridges and what that looks like" | **Half.** How to make one is written in full. What it looks like is not shown: the only pictures are the bare frame, rendered black although it is ordered grey; nothing shows the finished cartridge or the product cartridge | F1, F6 |
| "the parts that get dirty are cleanable" | **Mostly.** The cartridge is not washed (right). The basket is hand-wash only, although every cook knows the grease filter of a hood as the dishwasher part; the lower lid is "wipe only" although it holds no electronics | F10, F11 |
| "parts are structurally sound and actually required" | **Not yet.** The spokes look thin and are at the limit at 10 N on the cup; the flange rim and the basket notch exist only for the tell-tale and the rim closes the old fingernail slot | F3, F4, F12 |

## 3. Findings

**F1 MAJOR. The founder has never seen the cartridge.** `R4_cartridge.md` shows the frame alone (`cart_frame_top.png`,
`cart_frame_below.png`) in near black; the part is ordered **natural grey** (2) and the use file still says black
(2.1, 8.1). The founder will meet a grey ring with a cream pack in the STEP for the first time. `ch_02` and `ch_03` are
what it will look like (pack, potting, beads, lip, carbon). What the founder will see in the hand: from the dirty side
an orderly panel filter (good); from the clean side a 19 mm tower on three 2 mm bars whose outer ends stop square in
the air at r 66.6 (the web that joins them to the ring is hidden in the potting) (`ch_03`). *Change:* the closing
revision shows the finished cartridge from both sides in the ordered colours, and one picture or sketch of the
product cartridge (PBT, moulded lip); one colour in both files (see F4).

**F2 MAJOR. Pulled out by one tab, the cup wedges in the chimney.** The cup slides in the chimney with 0.5 mm a side
over 18.7 mm. A pull that is off the axis by more than L / (2 mu) jams it like a drawer: 31 mm dry (mu 0.3, est.),
62 mm greasy (mu 0.15), less as the cup comes out (8 to 17 mm at 5 mm engaged). A tab is 68.5 mm off the axis: **a
one-tab pull always wedges** (rigid-body friction model, est.) once the cartridge has tilted 3.1 degrees (one tab 7.3 mm higher than the other). The
lip lets go after 3 mm (1.3 degrees), so a one-handed lift reaches the wedge every time. The cook then yanks, and the
yank goes through the spokes (F3). *Change:* (a) the guide says "a thumb and finger on each tab, both hands, lift
straight"; (b) a 0.5 x 45 degree chamfer on the cup's outer top edge (wall 1.0 keeps 0.5 flat) so a tilted cup slides
instead of digging in; (c) if the cap's drawing is still open, a 0.5 x 45 degree edge break at the chimney's mouth (a
deburr, not a change of function; it is also the lead-in of F7).

**F3 MAJOR. The spokes fail under the natural hand action.** To push a disc home, people press its middle. With the
lid upside down that is the pack's centre, which rests on the spokes. The definition's own number is 12.9 MPa at the
web end for 10 N on the cup (8.1), already over the 12 MPa shock limit of 10.15. Scaled: 26 MPa at a 20 N thumb push,
39 MPa at 30 N, 95 MPa if the basket (36 to 74 N) is pushed on over a cocked cup; PA12 breaks at about 48 MPa cold
(est.). The founder looking at `ch_03` will also say the bars look thin: this is exactly the "tabs that will break"
complaint of the joint. *Change:* (a) spoke 3.0 wide at the cup end (cup-end stress 9.8 to 6.5 MPa at 10 N) and
8.0 wide at the web end (12.9 to 8.1 MPa; a 20 N thumb then gives 16 MPa, a third of the break); the outside-cup entry
then loses 0.36 instead of 0.24 cm2, -1.5 % against r3, inside the 2 % rule (est., to be measured on the mock-up);
the spokes' feet inside the cup stay 2.0, so the -3.9 % row does not move; (b) the steps say "drop it in, do not press
the middle; the basket pushes it home" (the definition already allows this, 3).

**F4 BLOCKER. The tell-tale notch looks like a fault, is seen from outside, and tells little.** An 8.0 x 8.5 mm slot through the 1.0 wall of
an otherwise round machined basket, at one place only, is the "orphan or cut-off feature" of brief 10.14 item 5.
**It is seen from outside:** `ch_04` looks at the lid on a pan from the side, 12 degrees above level, through the
glass (the basket's rim at z -22.5 to -31 is 40 mm above the pan's rim, so nothing hides it): a dark square gap in the
light basket rim with a **red stripe** (the cord S5) and a grey patch in it, right under the cap. The founder will see
it in the STEP at once and read it as a damaged part. **And it hardly tells anything:** the grey band sits 2.15 mm
behind the basket's outside, so it shows only to a look near level. Seen through the notch: 3.5 mm of grey at 0
degrees, 2.3 mm at 30, 1.35 mm at 45, 0.4 mm at 55, nothing beyond 59 degrees (`ch_numbers.out` item 7). A cook
looking down into an upturned lid in a bowl looks at 45 to 70 degrees: `ch_05` (cartridge in) and `ch_06` (none) look
the same apart from a 0.4 mm grey line. It costs a change to M-K01 (if the r3 basket has been ordered, a
re-machine) and it needs the flange rim, which closes the old fingernail slot to 0.5 mm (F12). Meanwhile the real
signal is already there: with the basket off, a cream 134 mm pleated disc (`ch_01`) against a black cap and a 67 mm
hole. *Change:* delete the notch and the flange rim; the basket stays exactly r3; the frame may then be dyed black like
every other printed part. The guide's step reads "basket off: you see the cream filter; never put the basket on over a
black hole". Say plainly that "cannot be left out unnoticed" is then met by sight at every basket-off only; the fan
load check (definition 10.7 item 7) goes to the product list. **The lead must rule** (question 7 of the definition).

**F5 MAJOR. The first step of every change and every clean is the hardest one: the basket.** In the upturned lid the
basket is a smooth anodised dish 149 mm across; the only grip is its 14 mm high plain rim, whose edge sits 0.3 mm
under the cap's shoulder, so there is nothing to hook. It needs 36 to 74 N (r3). By friction only, a hand must squeeze
F / mu: 120 N dry at 36 N, 250 to 490 N greasy at 36 to 74 N (mu 0.15, est.). Two greasy hands will slip. This is
r3's basket, but the cartridge's definition makes the cook do it at every change. The 36 to 74 N is not a
requirement: it is what three 10 mm bead arcs at 0.4 mm squeeze give (lid definition 7.5, A-08), against a greasy
basket of 1.1 N. *Change, the lead to rule:* (a) a pull-off of 15 to 30 N (still 14 to 27 times the basket's weight),
for instance a 0.3 mm squeeze, recomputed with the r3 script; or (b) a hook edge: a band 2 mm wide and 0.65 mm proud
on the rim's outside, 3 mm away from the cap's shoulder, turned in the same set-up (it reads as a design line), so a
fingernail pulls against an edge instead of by friction; its clearance to the nut and the nozzle ring to be checked on
the model.

**F6 MAJOR. The two files describe two different cartridges, and the founder will make the one in the use file.** The
use file is the procedure (it becomes `FILTER_CARTRIDGE.md`), and it still says: frame black, pack dia 138 with 46
pleats on a 940 strip, two bands of 221 mm, a cup template of dia 66.7 to cut the pad discs (they would not go into a
64.5 bore), six discs, a grid ring that "snaps in until it clicks", "the key at its mark". Followed as written, a 138
disc does not enter a 134.4 ring and the cartridge cannot be made. The definition's 10.6 lists most of these; the
closing revision must merge them **before** the guide is written, and add the steps the r4 frame needs that neither
file has: cut the three web notches (F8), fit the lip G11, lay the pitch beads.

**F7 MINOR. Putting it in is blind for the first 15 mm.** The cup enters the chimney 18.7 mm before seating; the lip
meets the skirt only 3.5 mm before. So the cook must centre the cup within 0.5 mm a side on a hole the cartridge itself
hides. The eye can use the flange (dia 145.0) against the skirt's outside (dia 146.0) to about 1 mm (est.), so the cup
usually lands on the chimney's rim first and is wiggled in. Not dangerous (the cartridge then stands 15 mm proud and
the basket cannot go on), only clumsy. *Change:* the two chamfers of F2 (c) give a lead-in of 1.0 mm a side, which the
eye can hit.

**F8 MINOR. Three notches in a pleated pack, by eye.** The pack needs three 6 x 3 notches at 120 degrees for the webs.
Cut by eye, 5 degrees off is 5.8 mm at r 67: the web then lands on media and the ring will not go over the pack, or
the founder cuts again and makes a gap for the sealant to fill. *Change:* the disc guide M-X01 (dia 134 now; the r3
guide at dia 138 cannot be used) gets three 6 x 3 notch tabs, so disc and notches are cut in one pass round the guide.

**F9 MINOR. The lip, cut with a knife.** The squeeze budget is 0.95 mm. Print small (0.21), ring out of round (0.4)
and a knife cut of 0.5 instead of 0.3 leave **-0.16 mm: no contact on the narrow side** (root-sum-square still 0.28
touching). *Change:* add a ruler check after cutting: outside 143.6, read across in two directions, 143.3 to 143.9; re-
cut otherwise. M-X07 as a printed disc dia 136.8 plus a printed ring bore 143.6, the sheet clamped between them
(cutting along an edge on both sides is easier than round a single ring).

**F10 MINOR. Dishwasher.** The basket is the part every cook knows as "the grease filter that goes in the dishwasher".
Clear anodise in dishwasher detergent turns chalky in a few runs (est.); the stainless mesh and the RTV108 bond survive
(est.). Not dangerous, only ugly. *Change:* P1: the guide's first line on cleaning, plus a small "HAND WASH" engraved
on the inside of the basket's dish (not seen when assembled). Product list: basket in 304 stainless, dishwasher-safe.
The cartridge in a dishwasher is ruined (wet media, wet carbon); the bag and the carton say "never wet".

**F11 MINOR. The lower lid is "wipe only, not under the tap"** (use 6), but it holds no electronics once the upper
lid is off. A cook will rinse it. *Change, the lead to rule with the rim job:* allow a rinse of the lower lid with the
upper lid, basket and cartridge off, then stand it on its edge for 30 minutes, if the rim channel's twelve 3.0 x 0.3
breather slots drain (they are narrow enough to hold water by capillarity, est.; `R4_rim.md`); the chimney and cap
must be dry before a cartridge goes back.

**F12 MINOR. The fingernail slot is gone.** The definition (10.6 item 3) says it remains; the flange rim (top z -27.5)
leaves 0.5 mm under the skirt's end (z -27.0). With F4's change (no rim) the 2.5 mm slot comes back as the second grip.

**F13 MINOR. The tabs: where the fingers go (lead's note C4).** A tab is 14 x 4.3 x 2.0. A fingertip needs 4 to 6 mm
of pad to hold it, so the inner finger rests on the pack's greasy face. Pinch force per tab at a 12 N pull: 10 N dry,
20 N greasy; 40 N greasy if the lip turns over (definition 10.5 item 2) (adult fingertip pinch about 40 to 70 N, est.).
*Change:* give each tab a 1.2 mm inward lip at its free end, 1.2 thick, over the potted band (r 66.3 to 67.5, no air
passes there): the inner finger's nail hooks under it (3.1 mm room) and the pull no longer depends on friction.

**F14 MINOR. Re-fitting a used cartridge.** The lip folds toward the dirty side, so on the way out it leads and may
turn over (definition 10.5 item 2). The monthly deep clean (use 6.2 item 2) and the founder's fit check (10.6 item 11)
put the same cartridge back: a turned-over lip then leads into the bore and can tuck under. *Change:* take the
cartridge out only at a change (20 h is about a month of cooking at 4 h a week anyway): merge "deep clean" with
"change"; the fit check is done once on the practice frame, not on the cartridges that go into use.

**F15 MINOR. Pitch beads by hand.** Two beads of DOWSIL 748 across the dirty face replace r3's comb bars. In the STEP
(if drawn) and in `ch_01` they read like the old bars, which is good; laid freehand from a 2 mm nozzle they will wave
and slump into the folds. *Change:* two stencil slots 2.5 wide at y = +-30 in the holding comb M-X02c, so the bead is
laid along a straight edge; draw the beads in the STEP so the founder judges them before the first cartridge exists.

**F16 MINOR. Honeycomb "lightly sanded to 15.5" (definition 6.2).** Sanding activated carbon at a kitchen table makes
black dust everywhere and a face that is not flat. *Change:* order the sample as dia 64 x 15.5 (or 15.0), or use the
0.2 scrims that give 16.1 of height; no sanding step.

**F17 MINOR. Clean-face potting is easier than the use file says.** The use file asks for the clean-face fillet flush
with the fold tops because in r3 the cap was 0.06 mm above the pack at r 68. In r4 the pack ends at r 67.0, where the
cap's underside is 2.9 mm above it (r 64.5: 3.2 mm). *Change:* allow the fillet to stand up to 1.0 mm proud; it is
quicker and seals better.

Pictures, looked at: `ch_01` upturned lid, basket off (the dirty face reads as an orderly filter; the tabs read as two
small stubs; the red cord shows all round as in r3); `ch_02`, `ch_03` the cartridge in the hand; `ch_04` the notch
through the glass; `ch_05`, `ch_06` the notch upside down, with and without a cartridge. In the mock-up the pitch beads
are drawn as neat 2.5 mm strips and the clean-face potting is not drawn.

## 4. Walk-throughs, first person

**Changing it with greasy hands.** I lift the lid by the head and lay it upside down in the bowl. I grip the basket's
rim with both hands and pull: 36 to 74 N on a smooth greasy rim, it slips (F5); I dry my hands and try again. I see the
cream filter in a grey ring and two small tabs. With one hand I pinch one tab and lift: the near side comes up, then it
stops dead (F2). I take both tabs, one per hand, and it comes out level, dirty face up, the cup last; nothing falls on
the lid. Into a bag. I wipe the cap's inside and the chimney. The new cartridge: I lower it cup first; the cup lands on
the chimney's rim; I wiggle until it drops (F7). It sits on its lip 3 mm proud. I am tempted to press the middle (F3);
the guide says let the basket push it. Basket on, it clicks, the cartridge seats. USB in, hold 5 s.

**Wrong way up.** The flange (dia 145.0) is larger than the skirt's bore (141.7): it cannot go in; it sits on the
skirt with the cup pointing at me and the basket will not go on. Plain and safe. **Turned to any angle:** right at
every angle. **Left out:** with F4's change I see a black hole where the cream filter should be every time the basket
is off; with the basket on I see nothing either way.

**A basket pushed on crooked.** One bead arc clicks, the other rides on the cord: a step of several mm shows at the
cap's shoulder. The ledge pushes one side of the cartridge onto its up stop (0.4 mm); the ring takes 74 N at 0.2 MPa.
No harm; I see it and push again. If the cup was cocked (F2, F7) the same push goes through the spokes (F3).

**Washing.** Basket: sink, hot soapy water, brush through the slots; grease between the two mesh layers comes out only
with a 15 minute soak (use 6). Dishwasher by mistake: F10. Glass and rim: wiped in place; under the tap by habit: F11.
The cartridge: never wet.

**Making a cartridge (founder).** Scissors, knife and ruler cut the strip; the press folds it; the knife cuts the disc
round M-X01 (dia 134) and, with F8, the three notches. Ring over the pack from the flange side, turn over, holding comb
on. Bead of 748 at the wall, toothpick into each fold end, pitch beads through the comb's slots (F15). 30 min, turn,
clean-face fillet (F17). Lip G11 round M-X07, ruler check (F9), stretched into its groove. Carbon: one mesh disc, five
pad discs cut round M-C11, one mesh disc, M-C11 on three dabs. 48 h, bake 2 h at 60 to 80 C (many ovens start at
77 C, 170 F; PA12 and the media take it). The oven check of the media at 110 C is a separate offcut. Easy mistakes, and
whether they show: a mesh disc forgotten (grid sits low: shows, lay a ruler across the cup); carbon too high (grid
proud of the cup: shows, same ruler); pack in from the wrong side (impossible: the spokes stop it); a gap in the
potting (the lamp check shows a bright point; fill and cure again); a lip cut small (F9: shows only with the ruler).

## 5. Assembly at home (definition 10.4)

| Step | What the hand does | Easy mistake | Seen? Undone? |
|---|---|---|---|
| L12 (carbon plug) | deleted | - | - |
| Make three cartridges | as section 4 | as section 4; F6 | mostly seen; a bad cartridge is thrown away |
| L16, L17 cap on the nut | as r3 | as r3 | as r3 |
| Cartridge in | drop in, cup first | press the middle (F3); cup on the rim (F7) | a cracked spoke is not seen until the cartridge comes out |
| Basket on | push until it clicks | crooked | seen (step at the shoulder); push again |
| Tell-tale | look into the notch | not looked for | (F4) |

The soldering iron, multimeter and FDM printer are not needed for the cartridge. Nothing needs a tool that is not in
the house.

## 6. Cost and part count against r3

| | r3 | r4 |
|---|---|---|
| Frame, four pieces | M-C04 machined 6061, comb bars, anodised: about USD 25 to 45 each (est.) | M-C10 MJF PA12, 16 g: about USD 4 to 8 each (est.) |
| Other made parts | - | M-C11 grid (about USD 1 to 2 each, est.); tool M-X07 (USD 2 to 4, est.); M-X01 again at dia 134 (USD 5 to 15 if the r3 guide was already bought) |
| Basket | r3 | one notch (one milling step; a re-machine if already ordered) |
| Bought | 2 bands G7 + wrap G8 per cartridge | lip G11 from the same sheet; second tube of 748 (USD 18) |
| Items per cartridge | 6 | 8 (frame, grid, lip, pack with notches, five carbon discs, two mesh discs, three dabs, two pitch beads) |

The cartridge costs less than r3 (about USD 60 to 140 less for four frames, est.): "shouldn't cost extra" holds. Parts
that exist only to show or hide something: the flange rim and the basket notch (F4). Everything else has a job: the
grid closes the carbon, the webs carry the spokes, the beads on the ring's bore lock the potting, the pitch beads hold
the folds, M-X07 cuts the lip.

## 7. Good: keep through the corrections

1. One unit, carbon bonded in for good; a cartridge cannot be fitted without its carbon (lead's note C3 answered).
2. Wrong way up is impossible and obvious; every angle is right; no key to hunt for with greasy fingers.
3. No tool, no sealant, no adhesive at a change; the lip stays on the cartridge and goes in the bin with it.
4. The basket may push the cartridge home: keep that sentence and make it the instruction (F3).
5. The cap does not change; the pack enters from the flange side and its clean face rests on the spokes.
6. From the dirty side it reads as a real panel filter (`ch_01`, `ch_02`).
7. The cartridge comes out dirty face up with the carbon closed on both faces: nothing falls onto the lid.
8. The printed frame is cheaper than r3's machined one, and the smaller pack (dia 134) is the honest answer to the
   nylon's growth.

## 8. For the lead to rule

1. F4: delete the notch and the flange rim (basket stays r3; frame black or grey), or keep them.
2. F5: lower the basket's pull-off to 20 to 35 N, or add the hook edge, or keep 36 to 74 N.
3. F3: spokes 3.0 wide at the cup and 8.0 at the web (flow -1.5 %, est.), and "do not press the middle".
4. F11: may the lower lid be rinsed under the tap with the upper lid and the cartridge off (with the rim job).
