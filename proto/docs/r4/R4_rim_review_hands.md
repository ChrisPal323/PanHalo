# Review of R4_rim.md: the founder's eye and the user's hands

Independent review, 30 November 2026. Reviewed: `proto/docs/r4/R4_rim.md` as committed in 9da79c8, its script
`lid/rim_r4_check.py` and `lid/r4_lid_lib.py`. I did not write the definition. I look only at what a person sees and does.

**How I checked.**
- I built the r4 seat ring, top ring and twelve screws with the definition's own builders (imported, not changed), with the r3
  glass, S1, S2 and tube from the model modules.
- I rendered six close-ups with `review/r4_tools.picture` and looked at each one.
- I re-computed the hand numbers with my own script: straight edges over a head, rings per sheet, screw reach in a bare boss,
  thread strip, torque and lever.
- Script: `proto/docs/r4/review/rim_hands/rim_hands_mockup.py`. Run it from `proto/cad/p1`; it takes about 2 minutes.
- Pictures are in the same folder (`rh_*.png`).
- I read the purchase list (line 12), `part_style.py` (the colour of S1), `bought/fasteners.py` and the r3 assembly steps
  [lid 11.2].

Classes: **BLOCKER** means the founder's complaint is not answered, or a person cannot do the step. **MAJOR** and **MINOR** as usual.
(est.) means an estimate. UNCONFIRMED means nobody has checked it.

---

## 1. The founder's sentences, one by one

| Founder's sentence | Would the founder say "yes, that is what I meant"? |
|---|---|
| "remove the visible bolt heads especially around the rim" | **In the STEP: yes.** From above, the top face is unbroken (`rh_above.png`). From the side, the band and its V-line look as in r3 (`rh_side_low.png`). From below, the red S1 covers everything (`rh_below_red.png`). **On the real lid: no, as the lid is bought today.** Purchase line 12 is a *transparent* sheet. Through it, the twelve heads, the twelve paper squares and three squashed sealant beads would show (`rh_below_clear.png`; finding 1). |
| "model the exact bolt you use" | Yes. McMaster 92125A128 from `bought/fasteners.py` (head 6.0 x 1.7, 2.0 hex, 1.1 deep socket), named by its part number. The page was never opened: UNCONFIRMED [R13]. In the STEP the screws show only if S1 is hidden (`rh_below_bare.png`): twelve neat countersunk heads, which is right. |
| "parts structurally sound and actually required" | Yes, with one correction to the margin (section 4, C1). No new part number. The pads, stop webs and bosses each do a job. Nothing exists only to hide or to hold something. |
| "This may require some redesign!" / cost | The redesign stays inside the hidden channel. It adds cost, but no extra part (section 5). |

**What the founder sees, view by view (mock-up pictures, looked at):**
- **From above:** one unbroken anodised face from the bore to the outside. No hole, no mark, no witness over the blind holes
  (0.95 mm of solid metal over each drill point).
- **From the side and from a low angle:** one band 12.7 mm tall, with one even V-line 2 mm below its top.
  - The twelve breather slots (3.0 x 0.3 mm, at 0 + 30k deg) show as faint dashes inside the V-line. They were there in r3 and
    read as part of the line.
  - The top ring and the band are centred on each other by the twelve screws (pattern +-0.1). A step of up to about 0.15 mm on
    one side stays inside the 0.6 mm V (est.).
- **From below:** two thin metal lips with a red ring between them, as in r3.
- **Seams, gaps, thin parts, things that look like a fix:** none on the outside.
  - Inside, a section through a boss shows 0.9 mm of wall round the M3 thread. It is enough (section 4). It will look slim to
    an eye that cuts the STEP open.

---

## 2. Findings

### 1. BLOCKER: the pan silicone on the purchase list is transparent, so the heads show from below

**What I saw.**
- Line 12 buys "Transparent Silicone Rubber Sheet Food Grade 500 x 500 mm" (B0F3WNLBFZ).
- The model draws S1 red and opaque. The `part_style.py` comment still names a Zoro red sheet that line 12 no longer buys.
- Through 2 mm of clear silicone pressed onto the metal, these will show:
  - the twelve 12 mm paper squares (and baking paper is translucent, so the dark hex heads show through the squares);
  - the three RTV beads, as wavy lines.
- When is this seen? Whenever the lid is lifted, and from table height on a 10 in pan: the pan's rim is at about r 127 mm, so the
  ring of heads at r 148 lies outside it.
- The result looks like a repair, not a design. It breaks brief 10.18 item 1 ("under the rim").
- It also breaks 10.14 item 5: the STEP shows a different part from the one that is bought.

**Change.**
- Line 12 must be an **opaque** 2 mm food-grade solid silicone sheet: red as modelled, or black. At least 350 x 350 mm, rated
  200 C or more.
- **Buy two** (finding 2).
- The red alternate on line 12 (SOFIALXC B0812YRSVZ) does not say food grade, so it cannot simply take the main place.
- Finding an opaque food-grade listing is UNCONFIRMED: no web search was possible here. The purchase-list engineer finds it.
- `part_style.py` then names the item actually bought, in its true colour.

### 2. MAJOR: one sheet of 500 x 500 mm gives one ring, not four. Buy two sheets.

**Numbers.**
- S1 is 326 mm across. Two rings side by side need 652 mm.
- On the diagonal of a 500 mm square, two circles' centres can be only 246 mm apart, but 326 mm is needed.
- So one 500 x 500 sheet gives **1 ring**. A 500 x 1000 sheet would give 3 rings, a 36 x 36 in sheet 4.
- The inner disc (dia 249) cannot make another S1. Its corners give the 30 mm test offcut.

**Change.**
- Purchase line 12: **2 sheets** (one S1 for the build, one spare). That is +USD 30 (est.).
- The definition says "four rings" or "three spare" in four places: "In plain words" item 8, 6.3 step 6, risk 3, and 8.6 item 6.
  All four become "one spare ring: the second sheet".
- The guide says: "The second 2 mm sheet is the spare pan ring. Keep it flat in its bag and cut nothing else from it."
- This answers LEAD_NOTES C2 with numbers.

### 3. MAJOR: the ruler check over the heads cannot see a proud head

**What I walked through.**
- Steps 6.1 and 7b say "lay the ruler's edge across each head". But the recess for S1 is 39.1 mm wide, between two lips that
  stand 1.0 mm higher.
- A ruler laid across the recess rests on the two lips.
- A ruler laid along the circle over a head rests on the outer lip once it is longer than **137.4 mm** (a tangent at r 148.15
  leaves the recess at r 163.3).
- Either way the ruler sits 1.0 mm above the face. It cannot see a head that is 0.1 to 0.5 mm proud. This is the exact fault
  that would put a bump in S1 on the 12 in pan's seal line.

**Change.**
- Use **the long edge of a bank card (85.6 mm)**, laid along the screw circle over each head, with a torch behind it.
- The card's ends are at r 154.2, clear of the lip at r 163.3, so the card lies on the face.
- Pass: the card does not rock, and no light shows under it on either side of the head. Then a fingernail across the head:
  it does not catch.
- Make this change in 6.1 and in 7b. The card is a household item, not a tool.

### 4. MAJOR: the step 7b checks of the tube and the glass cannot be done upside down

**What I walked through.**
- In 7b the lid lies dome-down in the bowl. The tube, and the gap between the top ring and the glass, sit behind the seat ring's
  web (a solid plate from r 123 to 164.5 mm). A torch shows nothing.
- "The glass does not move when pushed sideways" just slides the whole lid in the bowl.
- Suppose the tube came out of its groove during the turn-over and got pinched. The first moment anyone could see it is after
  S1 is bonded. Fixing it then costs the spare S1 and 72 h.

**Change.**
- Add step **7b+**, after the screws and before S1:
  1. Turn the closed rim right way up onto the table. It is screwed now, so nothing is loose.
  2. Do the torch check: the tube lies evenly under the ring, and the ring's edge is 1 to 2.5 mm from the glass all round.
  3. Do the sideways push on the glass.
  4. Turn it back into the bowl for 7c.
- That is two extra turn-overs of a closed rim, about 1 minute.

### 5. MAJOR: "firm with the long arm of the key" can break a screw inside a hidden blind boss

**Numbers (est.).**
- If the long arm is used as the lever, 25 N at its end (55 mm) gives 1.4 N m.
- With greased threads (K 0.15 to 0.20) that is 2.3 to 3.1 kN of screw tension.
- An 18-8 M3 yields at about 1.6 kN and breaks at about 2.4 kN if it is the 70 ksi grade (UNCONFIRMED). An A2-70 yields at
  2.3 kN and breaks at 3.5 kN.
- The socket is only 1.1 mm deep and rounds out at a similar torque.
- A stainless screw broken in a blind aluminium boss cannot be removed at home. That boss stays empty for good, or the top ring
  is made again (about USD 45 to 95, est.).

**Change: a grip that limits itself.**
- "Put the **long arm in the screw** and turn by the **short arm** with thumb and forefinger. Stop when a firm thumb push on the
  short arm no longer turns it."
- That is 25 to 40 N on a 15 mm lever: 0.4 to 0.6 N m, 0.7 to 1.3 kN of clamp. It is the definition's own target.
- With the lid upside down, the long arm stands upright in the socket, so this grip is the natural one.
- Write the same grip in 6.1 ("tighten gently" = two fingertips on the short arm).

### 6. MINOR: the dry fit (6.1) does not say how to hold two bare rings for screws from below; do it upside down

**Change.**
1. Lay the **top ring face down on a towel**, bosses up.
2. Lower the seat ring onto it, walls down, so that the bosses drop into the channel.
3. Turn the **upper ring clockwise as you look down on it** until it stops. I checked the directions: this is the same rule as
   in step 7. Whichever ring is on top, clockwise as seen from above closes it.
4. Put the screws in from above.

The guide can then teach one rule for both cases: "the ring on top, clockwise as you look at it, to the stop".

### 7. MINOR: catch a short thread as a visible gap, not as 0.1 mm of proud head

**Add to the arrival check, top ring alone:**
- Run one rim screw by hand into each bare boss until its head touches the boss end.
- With the thread as drawn, the tip is then 6.45 mm deep (6.74 mm for a long screw), and the screw's point chamfer is 0.4 mm.
  It stays inside the 6.5 mm of full thread, so it cannot bottom.
- If a screw stops with a gap under its head, that thread is short. Use M3 x 6 (92125A126; 2.6 mm engaged, est. enough for the
  rim's small loads) at that boss, or send the part back.
- So that this check is safe, the drawing also needs a **minimum** drill depth: "tap drill full diameter 6.9 to 7.3".

### 8. MINOR: never put a socket-head M3 x 8 in the top ring's bosses

- 91290A113 and 91292A112 are in the order for other parts.
- Their tip reaches 8.0 mm deep. That is past the drill's full diameter (7.3 max) and onto the 0.95 mm roof under the seen face.
- A firm turn there can push a bump into the unbroken top face. The punch-through area is about 7.5 mm², which gives way at
  about 1.2 kN (est.). The bump cannot be undone.
- Guide note: "Only the flat-head rim screws go into the top ring."

### 9. MINOR: "re-tap" is not a home step

- The founder has no tap (brief 10.12 item 5).
- At home: run the rim screw in and out twice with grease BP-51. If it still binds, the part goes back to the shop: drawing note 5
  makes the threads the shop's job.
- Do not chase a thread with a hardened screw (finding 8).
- The order guide puts the twelve thread checks into the shop's complaint window.

### 10. MINOR: opening the rim (6.3) assumes a whole dome in the bowl

- **With a broken tempered dome:** gloves on.
  1. Lay the rim **face down on a folded towel** (top ring down).
  2. Peel S1, pick off the squares, undo the screws.
  3. Lift the seat ring **up and off**.
  4. Pick out the edge pieces and the tube. Vacuum the groove.
- 6.3 must also say that the **hub and nut come off first** (the reverse of [lid 11.2] steps 8 to 11) when the glass or S2 is
  changed.
- To change only the tube, the glass can stay in place.

### 11. MINOR: the band can no longer be opened for cleaning; say how it drains

- r3's rim note says the vented pockets are cleaned by taking the top ring off. In r4 that means peeling S1.
- The channel is now a closed cell that can only drain, through the twelve slots in the joint line. Upside down, those slots
  are at its lowest point.
- Cook's page: "After washing, hold the lid upside down for five seconds: water runs out of the twelve small vents in the joint
  line."
- The cell is outside the food zone, so this is not a food-safety issue.

### 12. MINOR: bonding pressure and the board

- 2 kg on a board over S1 (34,800 mm²) is 0.6 kPa, or about 1.5 kPa on the beads. A non-slump sealant flattens slowly under
  that, so S1 can stand unevenly over the beads (est.).
- Before the board goes on, roll S1 down along each bead with a bottle.
- Use 4 to 5 kg (the r3 tool list allows 2 to 5 kg). The load goes through the rim and the glass into the bowl, which is fine
  for a 3 mm tempered dome (est.).
- The board must be **at least 340 mm across in every direction**. A 300 mm wide board leaves about 13 mm of the ring
  unpressed on two sides.

### 13. MINOR: the 30 mm test offcut "on scrap aluminium" does not test the real surface

- A drinks can is lacquered. Bare scrap is not anodised.
- Ask JLCCNC for one anodised offcut coupon from the same batch with the order (est. cost nil to small), and bond the test
  offcut to it.
- This is UNCONFIRMED 4 of the definition, made testable.

### 14. MINOR: turning the wrong way also ends at a stop

- Counter-clockwise, the ring runs up to 27 deg and stops against the back of the next web, 7.6 mm before a screw axis. It
  feels exactly like the right stop.
- Nothing is damaged: after the turn-over no screw starts, and you turn the lid back over. That costs about 5 minutes.
- The guide says "clockwise, like closing a jar, as you look down on it". The 7a torch look through one hole ("the thread is
  in the middle") then confirms it before any screw goes in.

---

## 3. The walk-throughs (first person, short)

**Closing the rim alone at a kitchen table** (lid about 0.82 kg: glass 471 g, seat ring 185 g, top ring 66 g, S2 and tube).
1. Glass, S2 and tube in as in r3. I lower the top ring over the dome. It rests on its bosses until it sits concentric within
   about 0.75 mm (0.25 of play plus the 0.3 and 0.2 chamfers). My fingertips feel the outer edges flush all round, and it drops
   7 mm onto the band.
2. I turn it clockwise. It slides on bare metal and stops firmly within 27 deg (all twelve bosses against their webs).
3. Four strips of tape. Hands at 3 and 9 o'clock, 33 cm apart, thumbs on the ring, fingertips under the 12.5 mm brim. I turn it
   over like a pizza tray and set the dome into the towel in the bowl.
   - What can go wrong: the dome knocks the bowl's edge (the towel is there for that), or the ring creeps back a little under
     the tape (the 7a torch look catches it).
4. I start each screw by hand. The 3.4 hole and the 3.8 mouth of the thread guide the tip.
   - What can go wrong: a screw that will not start means the ring has crept or was turned the wrong way. I turn the lid back
     over and turn the ring to the stop again.
   - A screw cannot fall into the channel: the head stays in its countersink.
5. Tighten as in finding 5, then 7b+, then S1 (findings 1, 3 and 12).

**A screw that bottoms, or a thread that is tight after anodising.**
- Both feel like "it stops".
- A bottomed screw stops hard, with its head proud (the card shows it: finding 3). The bare-ring check (finding 7) shows it
  earlier, as a gap under the head.
- A tight thread is stiff from the first turns. Stop and follow finding 9.
- Neither can be fixed with force: a stainless screw galls in an anodised thread.

**Bonding S1 over twelve heads and waiting 72 h.**
- Squares and dots are easy with the heads facing up. S1 drops between the lips (0.3 mm of play each side).
- The weight comes off after 24 h. No heat for 72 h.
- What can go wrong: a square slides off its head (the dot of RTV108 holds it to S1 once S1 is down); sealant squeezes out over
  a lip (wipe it before it skins).
- An opaque S1 hides all of this (finding 1).

**Opening after a broken glass:** finding 10. Then one new ring from the second sheet (finding 2), 72 h again.

**Student assembly with home tools (2.0 key, knife, card, torch, bowl, towel, board, weight).**
- Every step can be done.
- Mistakes that can be seen and undone:
  - wrong turning direction (finding 14);
  - a forgotten paper square (pick the sealant out of the socket with a pin);
  - sealant on a lip (wipe it off).
- Mistakes that cannot be undone, and so need a sentence in the guide:
  - a screw broken by over-torque (finding 5);
  - a socket-head screw in a bare boss (finding 8);
  - a pinched tube found only after S1 (finding 4).

---

## 4. LEAD_NOTES section C, points 1 and 2

**C1: the bosses.**
- Strip load of the boss thread, at the least engagement of 4.02 mm: about **4.6 kN**.
  - Method: standard internal-thread shear area, 22.3 mm², times 207 MPa, for M3-6H with a 6g screw.
  - The definition's 6.9 kN is optimistic. At 4.62 mm of engagement it is 5.3 kN.
- The screw breaks at 2.4 kN (18-8 at 70 ksi, UNCONFIRMED) to 3.5 kN (A2-70). **The screw still fails first, by 1.3 to 1.9
  times, not 1.9 to 2.**
- At the screw's break load of 2.4 kN:
  - shear round the boss's root in the 2.0 mm plate: 80 MPa (area 30 mm²), against about 160 MPa shear yield;
  - hoop stress in the boss wall: 35 MPa at 1 kN (the definition's figure).
- In a drop the boss is not a free cantilever. After 0.25 mm it bears on a wall along its whole 7 mm length. In-plane shock goes
  into the band.
- A larger round boss does not fit (channel 5.3 mm, boss 4.8 mm, 0.25 mm each side), and the numbers do not need one.
- **Keep dia 4.8.**
- **Tapping:**
  - The runout of 0.8 mm (7.3 - 6.5) is 1.6 pitches. It needs a bottoming tap (1 to 2 pitch chamfer) or a thread mill.
  - That is ordinary work for a CNC shop at 2.2 times the diameter deep, but it is not their default plug tap.
  - Keep note 4 ("confirm in the quote") and add the minimum drill depth (finding 7).

**C2: opening the rim later.** Findings 2 and 10: two sheets on line 12, and the guide says the second one is the spare ring.

---

## 5. Cost and part count against r3

| Item | r3 | r4 | Change (est.) |
|---|---|---|---|
| Top ring | 2 mm part, about USD 60 to 130 for two (with the seat ring) | from 10 mm plate, USD 90 to 190 | **+30 to +60, UNCONFIRMED until quoted** |
| Seat ring | 12 tapped holes | 12 countersinks, pads, stop webs | about 0 |
| Rim screws | M3 x 10 from the kit | 1 pack of 100 x 92125A128 | about +10 (est.) |
| Pan silicone sheet | (r3 sheet gave 4 rings) | **2 sheets** for one spare ring (finding 2) | **+30** |
| New parts | - | none | 0 |

**In total, about +USD 70 to 100 for P1 (est.) to hide twelve heads.**
- The founder's "shouldn't cost extra" was said about the light. For the bolts the founder wrote "this may require some
  redesign!", and the standing wish is quality first.
- The order guide should still state this cost in one line.
- Nothing is left that only exists to hide or hold something. Tape, paper squares and the card are household items used during
  assembly, not parts.

---

## 6. What is good: later corrections should not change it

1. Screws from below into blind bosses of the top ring, inside the hidden channel. The top face stays unbroken, and the outside
   of the band is the r3 solid.
2. The **stop webs**: blind threads found by turning to a stop. The wrong way cannot be finished.
3. **Countersink dia 6.8**, sized for the largest ISO head. No head can stand proud with the thread as drawn.
4. **One-sided tolerances** on the boss and the pad (0.18 to 0.48 mm of air). The clamp always closes metal on metal at the walls.
5. **M3 x 8, not 10.** The seen face keeps 0.95 mm of metal, and a person cannot strip a boss before the screw gives.
6. The **dry fit before anything is bonded** (6.1).
7. **Paper squares**, so that the sockets stay clean for opening years later. Grease on the threads, none on the heads.
8. The turn-over with the dome lying in the bowl: the glass carries nothing new.
9. No new part number and no new tool.

## 7. Files

| File | What |
|---|---|
| `proto/docs/r4/R4_rim_review_hands.md` | This review |
| `proto/docs/r4/review/rim_hands/rim_hands_mockup.py` | Mock-up solids, pictures and the numbers above |
| `proto/docs/r4/review/rim_hands/rh_side_low.png`, `rh_above.png` | Band from the side (8 deg) and from 35 deg above |
| `proto/docs/r4/review/rim_hands/rh_below_red.png`, `rh_below_clear.png`, `rh_below_bare.png` | From below: S1 red as modelled, S1 transparent as bought, S1 off |
| `proto/docs/r4/review/rim_hands/rh_top_ring_under.png` | Top ring upside down: bosses |
