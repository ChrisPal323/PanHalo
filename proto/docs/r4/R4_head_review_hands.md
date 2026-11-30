# Round r4: the head. Lens review from the founder's eye and the user's hands (30 November 2026)

Reviewed: `R4_head.md` (mechanics) and `R4_head_light_port.md` (light and USB port), both from `R4_head_baseline.md`.
I did not write them. Only what a person sees and does is reviewed here; strength and optics numbers are the other
reviews' work. Brief rulings used: 10.15, 10.19, 10.26, 10.28. Lead's notes: `LEAD_NOTES.md` section B.
**Brief 10.31 (the lead's rulings on both definitions) was published while I wrote.** Where it changes what a person
sees or does, the finding says so: the base's full-diameter foot with a 0.5 mm shadow line (10.31.1: findings 3, 8 and
"good" 1), the white solder mask (10.31.7: finding 1, section 5), the 45 min auto-off (10.31.4: drawer walk-through).
None of my findings is closed by it.

**How I checked.** (1) Mock-up solids of the head built only from the definitions' numbers (cap with the 2.2 chamfer,
the three window segments, the TPU button's exact section, the USB opening with strap notch, the cover, the shroud with
brow and socket shell), set on the r3 drum and drum top, rendered with `r4_tools.picture`, and looked at:
`review/head_hands/hh_mockup.py` (pictures `hh_01` to `hh_07`, log `hh_mockup.log`); `hh_context.py` writes the r3
context. A second variant (band 2.6 on a 3.0 chamfer, one ring with 4 degree gaps, like the V2 review) is drawn for
comparison only. (2) Hand numbers: `review/head_hands/hh_numbers.py` -> `hh_numbers.out`. (3) Every assembly and
service step of both definitions walked through in order, with the founder's tools. Nothing was printed or measured on
a real part. "(est.)" = estimate; "UNCONFIRMED" = nobody has checked it.

## 1. In plain words

- The head now looks like one black puck: no screws on top, no seam on the side, the button is a small sealed disc.
  That answers the founder's notes on bolt heads and on the wobbly button's look. Keep it.
- **The light will look much thinner than in the V2 picture.** Unlit, the STEP shows three white stripes 2.0 mm wide
  (1.4 mm seen from above) over 58 % of the ring. The V2 halo was 4.95 mm wide (3.5 seen from above) over 97 % of the
  ring: the r4 stripe is 0.40 of its width. The head's height (2.7 mm above the board) does not allow V2's chamfer.
  The founder should see this picture before the cap is ordered (finding 1).
- **The soft button can rock.** Pressed 2 to 4 mm off centre it tilts about 2 to 10 degrees (est.): the founder's
  "wobble" may come back in the hand, not in the eye. A home print decides it, with a pass/fail rule (finding 2).
- **Two things a student can get wrong and not undo:** a wire loop pinched by the cap (no wall holds the slack any more)
  and lifting the board straight up against the port's thin brow. Both are fixed at no cost (findings 3, 4).
- The USB port shows only black plastic and the socket's mouth. The cover's strap notch makes a small "keyhole" under
  the stadium; a flush tongue on the cover closes it (finding 7).

## 2. The founder's sentences, one by one

| Founder's words | Would the founder say "yes, that is what I meant"? | Finding |
|---|---|---|
| Button "easy to press ... in a drawer ... make it smaller" | Yes for the size: visible disc dia 24.8 (r3 cap 47.4), face dia 12 sunk 0.5. Flat things and handles cannot press it. A ball, a whisk or the back of any spoon bowl still can (dips 1.2 to 5.8 mm into the dish, `hh_numbers.out` 2); the firmware's drawer rule limits that to 1.4 s of fan | good; 6 |
| "make sure the button feels good ... would wobble around" | Looks right: no gap, no loose cap. Feel UNCONFIRMED: a soft ring on a 4 mm centre pad rocks under an off-centre press | 2 |
| "LEDs ... like that light-up chamfer instead of flat on top ... premium ... shouldn't cost extra" | Half. It is a lit chamfer, not flat on top: yes. "Like V2": no, the stripe is 0.40 of V2's width and covers 58 % of the ring, and the back quarter is black (`hh_01`, `hh_02` against `page/assets/hero.webp`, `top.webp`). Cost: per lid yes, cash for one build no (a new spool) | 1, 11 |
| "hide bolt heads" | Yes. Nothing on top or on the side. From below only the latch tab through its nail groove, by design | good; 5 |
| USB-C: "when it's removed you can see inside the PCB and stuff too much" | Yes (`hh_03`): a black frame round the socket's mouth, 0.15 slits beside the shell; the definition's ray-cast meets the board's black underside on 54 of 92 750 lines, from below only | good; 7 |
| "parts structurally sound and actually required" | Mostly. New parts each have a job (tray, three segments, TPU insert). The base lost the wall that kept wires in (finding 3); the port's brow is 0.75 thick and is broken by one wrong lift (finding 4) | 3, 4, 11 |

## 3. Findings

**1. MAJOR: the lit band is a thin stripe, not the V2 halo; the founder has not been told.** (The white solder mask
of 10.31.7 helps the evenness, not the width.)
Seen: `hh_01_r4_cook_30deg.png` and `hh_02_r4_top.png`. From the cook's place the front arc is a fine white line on the
edge of a large black top; from above three thin arcs and a black back of 110 degrees; from the back (`hh_04`) two
short white ends. V2 (`cad/PARAMS_v4.md`: halo_w 3.5, halo_gap 0.6, segment gaps 4 degrees) showed a bold ring.
Numbers: r4 stripe 2.0 on a 3.11 slant (black lines 0.55 and 0.56), 47.5 mm per arc, 58 % of the ring; V2 4.95 slant,
97 % of the ring. A wider chamfer is not free: at 3.0 x 45 degrees the chamfer reaches r 38.2 at z 53.4, inside the
port shroud's band (top z 53.3) at the back, and the window would cut into the baffles' keep-out (r 37.8).
The comparison picture `hh_05_proposed_cook_30deg.png` (one white ring, 4 degree gaps) looks closer to V2 unlit, but
lit it would glow only over the 60 degrees of each LED group and fade into about 20 degrees of unlit white at each end
(the definition's decay length): I agree with the definition that unlit white where no light reaches looks broken.
Proposed: (a) keep three arcs and the black back (lead's note B6: decided black, both shown here); (b) the light
engineer checks a band of **2.4** (black lines 0.35 each) inside the same 2.2 chamfer: +20 % width, the stripe fills
77 % of the chamfer instead of 64 % (light leak through the thinner upper lip: bench test step 5 decides);
(c) **the founder gets `hh_01`, `hh_02` and the V2 hero side by side, with one sentence: "the stripe is 2 mm because
the head may not grow; V2's ring was 5 mm"**, before the cap is ordered. Lead to rule.

**2. MAJOR: the TPU button rocks under an off-centre press (est.); its feel is the founder's main wish.**
Walked through: I press with a fingertip 3 mm off centre. The face first sinks 0.15 on the soft ring (0.6 N), the pad
meets the switch's plunger, and from there the face pivots on the plunger. Ring stiffness 4.2 N/mm (definition 5) gives
a tilt stiffness of about 76 to 151 N mm/rad (est.); at 3.2 N and 2 to 4 mm off centre the face tilts 2.4 to 9.7
degrees and its edge moves 0.25 to 1.0 mm (`hh_numbers.out` 3): at the high end the far edge comes up to the head's
top. A thumb pad covering the whole face rocks little; a fingertip or a knuckle at the side will feel a soft, tilting
face before the click. Wet thumb: the 0.5 dish holds a film of water; TPU grips wet; no problem found.
Proposed: (a) the home print before ordering gets a pass/fail rule in the guide: "press 3 mm from the centre with a
fingertip: it clicks; the far edge stays below the top; the face does not feel spongy before the click"; (b) print a
second variant beside the three ring thicknesses: face dia 14 (brief allows 12 to 16), ring r 7.0 to 11.5, face
disc 0.8 thick (tilt stiffness +36 %, est.); (c) if both fail, the lead names the fallback (option B with a different
seal) before the cap is ordered, not after.

**3. MAJOR: nothing keeps the wire slack away from the cap's path; a pinched battery lead is a short.**
The r3 base had a lip r 37.1 to 38.2 up to z 39.2; it is deleted so the pads can pass. Now the folded slack (head
cable 62 mm, supply wires 44 mm, the pack's own leads to J2) lies between the floor (z 38.5) and the board (z 50.9)
with no wall outside it. Walked through H4 to H6: I press the board onto its posts and the folds bulge outward; a
loop past r 37.7 is caught by a pad's lower edge (0.3 to the floor's rim) when the cap drops, or dragged when it turns
12 degrees. With the foot of brief 10.31.1 it is worse: a loop lying on the foot is closed into the 0.5 mm shadow
line under the cap's edge, and a 1.2 to 1.6 mm wire does not fit in 0.5. I cannot see it happen (the cap hides it). If the cap drops but will not turn, I might force it.
Proposed: a printed **fence on the base**, 0.8 thick at r 36.3 to 37.1 (0.6 inside the pads' path), z 38.5 to 44.5
(under z 45, so the board's 1.2 mm slide stays free, request M-4), on every arc where no key, post, latch bar or shroud
stands (about 240 to 298, 325 to 35, 62 to 76, 104 to 120 and 142 to 176 degrees; the mechanics engineer sets the ends). Cost 0, invisible. Guide line before H6: "run a finger round the
board's edge: no wire outside it." Pack protection against a short: UNCONFIRMED (R7).

**4. MAJOR: the board must slide 1.2 mm for the port's brow, and the mechanics steps do not say so.**
`R4_head.md` H4 says "board onto the posts" and the service steps (3) and (6) "board lifted" and "board ... four
screws"; only `R4_head_light_port.md` B2 and C4 have the slide. If I lift the board straight up, the socket's shell
(under the brow by 0.5 mm) pries on a 0.75 mm band of MJF nylon. A cracked brow shows the board's edge through the port:
the founder's complaint returns, and only a new base undoes it.
Proposed: one text in both definitions and the guide: "lower the board 1.2 mm toward the cook, slide it back until it
stops (the board's edge meets the brow)"; "to lift it: slide it 1.2 mm toward the cook first". A moulded arrow and the
word SLIDE on the tray's top near the back (hidden under the cap, cost 0).

**5. MINOR: opening the head is not discoverable, and it turns the "wrong" way.**
Walked through: lid on the counter, cable out. I look for how to open the head and find no mark. With the guide: I
put my left thumb under the head at the cook's left, curl the nail 1.5 mm up into an 8 mm groove, push 2.1 mm in
(2.5 N), and with the right hand turn the cap clockwise: the opposite of every jar. Turning it the jar way pushes the
cap onto its stops (5 N m in hand by calculation): no harm, only confusion. Closing: the cover stays in the cap, so
it marks the opening; I rest the cap on the keys and turn it slowly until it drops 8 mm (one position only, 5.5 degree
asymmetry), turn it counter-clockwise until it clicks. Nothing to align by eye; good.
Proposed: the guide shows the groove in a photo-like picture from below and an arrow "open = clockwise". No mark on
the head. Check HEAD-M23 must exempt the latch tab seen through its groove from below.

**6. MINOR: the light's meanings are hard to read across a bright kitchen, and two states share one pattern.**
Walked through from 3 m: the stripe is 2.3 arcmin wide (visible), an amber or red dash 3.7 arcmin (a dot). Contrast
lit to unlit (definition A4 numbers scaled by light level, `hh_numbers.out` 1): 3.9 at 500 lux, 2.4 at 1000 lux, 1.3
by a sunny window; the amber dash only 1.9 at 1000 lux. Counting white arcs (1, 2, 3 = Low, Medium, High) works; the
dashes will be missed. "Full" (charging) and "change filter" are both "three amber dashes steady". From Off, a short
press does nothing (0.6 s hold rule) and nothing shows that the press was taken.
Proposed (firmware job): status by blinking, not by steady colour (blink is seen at low contrast): low battery = front
white arc blinks twice every 10 s; change filter = three amber dashes blink 1 Hz for 10 s; full = front arc breathes
once, then dark. During the 0.6 s hold from Off the front arc fades up, so the cook sees the press being taken.

**7. MINOR: the USB port with a cable, and the closed cover's "keyhole".**
Walked through: I plug a thick braided cable. Its overmould must enter the stadium 1.5 mm to seat (face at the bore,
y 38.5). Up to 12.35 x 6.5 it fits with 0.4 a side; a bigger plug stops 1.5 mm short and may not charge (est.); the
lid looks dead. Plugged, the cap cannot turn: good, self-locking. Cover out (`hh_03`): black frame, black brow, the
socket's metal mouth centred: what a phone port looks like. Cover in (`hh_04`): a flush stadium with a 4.4 x 2.5 notch
under it, 1.0 deep, the strap at its back: it reads as a keyhole, a detail that looks like a fix.
Proposed: (a) the cover's outer face fills the notch: one flush TPU outline (stadium plus a 4.0 x 2.3 tongue at its
foot, 0.1 under flush), the strap behind the tongue; (b) the founder prints a 1.5 mm test plate with the 13.2 x 7.3
stadium and tries his own cables before the cap is ordered; the guide says "plug body up to 13 x 7 mm".

**8. MINOR: wiping water can be drawn into the head at its bottom edge.**
As defined, the cap's bore (r 38.5) and the base's floor rim (r 38.2) leave a 0.3 mm ring gap, 1.5 tall, open
downward; with brief 10.31.1 it becomes a 0.5 mm shadow line on the side, between the cap's edge and the base's foot,
open to the wet cloth. Capillary rise is 8 to 17 mm in 0.3 mm and 5 to 10 mm in 0.5 mm for contact angles of 70 to
80 degrees (est.): water wiped into the line is drawn in and reaches the floor, whose wire slots lead to the neck.
A wider gap does not stop it (1.0 mm still draws 2.5 to 5 mm, `hh_numbers.out` 5). Proposed: a capillary break:
1.0 mm in from the outside the line opens into a groove 1.5 wide with sharp edges (the water front stops at the edge),
and the foot's top face slopes 5 degrees outward so the water runs back out (hidden, cost 0); a wipe test with
coloured water on the first print. The button's cone seal (0.1 interference against 0.16 mm print steps on the cone, est.) gets the same
test: fill the dish, wait 10 min, look at a tissue under the plate. UNCONFIRMED both.

**9. MINOR: the foil tape under the head's floor may show as a silver ring from below.**
H1 puts aluminium foil under the base's floor; the floor overhangs the collar from r 35.2 to 38.2 over the finger room.
Proposed: the foil disc dia 70 or less (inside the collar ring), and the STEP shows it so.

**10. MINOR: inserts set by a first-time iron user, with no spare base on the order.**
The M2 insert in a post with 0.82 mm of nylon at the flat is the definition's own risk 7; "set one in a spare base
first" needs a spare that is not on the order. A crooked or cracked post can only be undone with a new base (weeks).
Proposed: order 2 bases M-G01 (est. 6 to 10 USD each, UNCONFIRMED price); first practise on a home-printed block with
3.3 and 4.0 holes (cost 0).

**11. MINOR: cost against r3.**
Per lid the light costs less (about 0.15 USD of PETG against about 5 USD of resin arcs, est.) and the fixings about the
same (8 inserts and 4 screws in; 8 nuts, 4 black screws and the large button cap out). In cash for one build it costs
more: a 1 kg white PETG spool (20 to 25 USD, est.) bought for 0.4 g of parts, plus the iron and tips that brief 10.18
already added. Proposed: ask the founder whether white PETG is at home; else name a 0.5 kg spool. The "about the same"
of `R4_head.md` 10.1 should be a table with numbers (lead's note B7).

## 4. Walk-throughs (first person)

**Drawer.** The lid lies on its rim, head up, utensils on top. A spatula or a handle rests on the rim of the 23.7 mm
dish and cannot reach the face. The back of a ladle (R 30) dips 2.4 mm and presses it; the fan runs 0.6 to 2.0 s and
stops, then the button is ignored until free (firmware 10.5; brief 10.31.4 adds an auto-off after 45 min). The cap cannot open: the latch needs a nail pushed up
from under the rim plus a clockwise turn. The USB cover can be levered out by a fork tine in its top scallop: it hangs
on its strap, no harm.

**Button.** Dry or wet thumb: clicks at about 3 N (est.), sealed. Knuckle: the dish is shallow enough; works. Fingertip
off centre: finding 2.

**Light across the kitchen.** Finding 6. Low/Medium/High are clear by the number of arcs; the front arc faces me.

**Battery change.** Cable out. Nail groove, turn clockwise 8 mm, lift the cap (cover and segments stay in it). Four
M2 screws out with the 1.3 mm key, tray off. Slide the board toward me 1.2 mm, then lift it on its cables (finding 4).
Press J2's button, pack wires out, pack out. New pack: meter first, wires in, pack in, foam spacers. Board down 1.2 mm
toward me, slide back, tray, screws flush. Finger round the edge for wires (finding 3). Cap on, drop, turn, click.
What can be pinched: wires at the cap's edge (finding 3); the board's socket under the brow (finding 4).

**Lifting the hot lid by the head with a towel.** The finger room is 8 mm high; a folded towel (3 to 6 mm) leaves too
little for fingers, so I pinch the cup's sides. The base backs the wall 0.3 inside, so the pinch cannot unhook a key;
the head's side is smooth with nothing to catch the towel except the cover's nail scallop at the back.

**Every side of the STEP.** Top: flat black disc, the button's 24.8 disc with two soft steps, three stripes. Side: one
smooth cylinder 17.6 mm tall, no seam; the four 0.8 mm skins over the pockets may show faintly as patches in MJF
(definition risk 3). Back: stadium cover with the notch (finding 7). Below: the latch groove, the 0.3 ring gap, the
floor with foil (finding 9). Unlit stripes: white PETG with a textured bed face in a matte black chamfer.

## 5. Assembly by a student at home (H0 to H6 of `R4_head.md`, C4 of the light definition)

| Step | Easy mistake | Seen? Undone? |
|---|---|---|
| H0 inserts | Crooked or too deep; post flat bulges or cracks | Seen; crooked can be re-heated and pulled; a crack needs a new base (finding 10) |
| H1 base on collar | Spacer or silicone washer left out: the screw bottoms, the base is loose | Felt ("base does not rock"); undone |
| H2 sponge, ring, plate | Plate tape-side down | Not seen; small effect; the guide shows which side |
| H3 wires, pack | Pack lead end touches exposed gold pads while held | Spark seen; protection UNCONFIRMED; tape one end until it is in |
| H4 board, tray, screws | Board not slid (finding 4); screws over-tightened in PETG lugs | Slide: brow cracks, not undone. Screws: seen, reprint tray in 10 min |
| C4 segments, foil, cover | Foil strip over the window's inside; segment in upside down | Foil: seen only lit, re-stick. Segment: keyed by shape, cannot fit wrong |
| H5 button insert | Pushed in crooked, one lip not clicked | Seen (not flush); pushed out from below, undone |
| Port strip (10.31.7) | White underside strip beside the socket not blackened with the marker | Seen only from below, as two white hairlines; undone with the board out. Put the step in H3, before the board goes in |
| H6 cap | Wire loop caught (finding 3); forcing a cap that will not turn | Not seen; finger check before, sanding remedies of 10.4 after |

## 6. Cost and part count

New: tray M-G06, three window segments M-G08, TPU button M-G03, 4 M2 and 4 M3 inserts, 4 M2 flat heads, white PETG.
Gone: nylon button cap, three resin arcs, 4 black screws, 8 nuts, aerogel disc. Every new part has one job; none exists
only to hide or hold something, except the port's brow (required by brief 10.19 item 4) and the steel spacers M-S02
(carry the clamp to brass: needed). Printed head parts: 8 (cap, base, tray, three segments, button, cover) against
about 7 in r3 (est.); fasteners: 8 inserts and 4 M2 screws in, 8 nuts and 4 black screws out. The fence of finding 3
and the groove of finding 8 add no part.

## 7. Good: keep through the corrections

1. The cap as one cup over the whole side: no screw, no step; one even shadow line at the foot (brief 10.31.1), not two.
2. The inside-out closure: keys hidden in pockets, one position only, unlocking the drum pushes the cap onto its stop,
   no screw anywhere on the outside.
3. The sealed TPU button: no gap, cannot fall out or rattle, half r3's visible size, home-printable for trials.
4. Black back and black bridges where no light reaches; the front view is symmetric (left, front, right).
5. The port: closed shroud with brow, cover kept in the turning cap, a plugged cable stops the cap from turning.
6. Light parts printed at home in minutes, a bench test before anything is ordered, honest 2.5 to 1 (est.).
7. The firmware drawer rule (fan 1.4 s at most with a utensil on the button).

## 8. For the lead

Rule on: finding 1 (band 2.4 study; show the founder the stripe against V2 before ordering), finding 2 (pass/fail rule
and the dia 14 variant; name the fallback now), finding 3 (fence), finding 4 (one slide text, SLIDE arrow), finding 6
(blink patterns, to the firmware job). Lead's notes B4 to B7 are answered in findings 2, 6, 7, 8, 1 and 11.
UNCONFIRMED here: every tilt, capillary and brightness figure (estimates), the pack's short protection, MJF prices.
