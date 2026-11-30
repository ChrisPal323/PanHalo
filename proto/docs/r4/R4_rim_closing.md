# P1 round r4: closing of the rim definition (revision A to revision B)

**30 November 2026.** This file records what was decided on every finding of the three reviews of `R4_rim.md`, and what is left for the lead. The definition itself is now **revision B, closed** (`proto/docs/r4/R4_rim.md`).

- All three reviews were complete when this closing started: the general review (`R4_rim_review.md`, called **G** below, findings F1 to F13), the strength and physics audit (`R4_rim_review_physics.md`, **P**, F1 to F10) and the founder's-eye and user's-hands review (`R4_rim_review_hands.md`, **H**, 1 to 14).
- How the decisions were checked: the definition's script `lid/rim_r4_check.py` was rewritten for revision B and run: it builds both rings and the bought screw as solids, writes the rings as STEP and reads them back, and prints **66 rows: 54 ok, 0 failed, 12 for information**. The five sketches in `lid/rim_r4_sections.png` were looked at. Numbers below marked (script) come from it. (est.) = estimate.
- No web search was possible (the allowance is used up). Nothing in this file was confirmed on a shop's page.

---

## In plain words

1. **The concept stays:** screws from below into blind bosses under the top ring, heads under the pan silicone. All three reviews say so.
2. **The boss was the weak part, and it is replaced, not patched.** A round boss dia 4.8 with an M3 thread had 9.8 mm2 of metal beside the thread and a sharp root (R0.2). It is now a block 4.8 x 7.0 mm with rounded ends, the screw at its middle, root radius R0.5: 20.9 mm2, twice the bending strength, 51 MPa at the hardest tightening (yield 276 MPa).
3. **The drawings now say where things are**, to +-0.05 mm. Without that, a boss could have touched a wall, and a countersunk head could have bent a boss.
4. **The pan silicone must be opaque, and two sheets are bought.** The sheet on the purchase list today is transparent and gives one ring.
5. **The assembly checks were rewritten so that they can see the fault they are for** (bank card, paper strip, a look at the tube before the silicone is bonded), and the tightening grip can no longer break a screw.

---

## 1. Every finding and its decision

Classes as the reviews gave them. "Accepted" = the design or the text changed. Section numbers are those of `R4_rim.md` revision B.

### 1.1 Blockers and majors

| Finding (review, number, class) | Decision | What changed in the definition, or the proof |
|---|---|---|
| **G F1, H 1 (BLOCKER):** the pan silicone on the purchase list is transparent; the heads, paper squares and sealant show from below | **Accepted** | 3.4: S1 must be an **opaque** solid food-grade sheet, 2.0 mm, 200 C or more, red (as modelled) or black. 8.1, 8.3 rows 21 and 35. The purchase list is not this job's file: see "For the lead" 1 |
| **G F2, P F10, H 2 (MAJOR):** one 500 x 500 sheet gives one ring, not four | **Accepted** (also the lead's correction) | 3.4, 6.3, 8.1, 8.6 item 6: **two sheets of at least 350 x 350 mm** (or one of at least 330 x 660). Script section I: 500 // 326 = 1 ring per sheet; a 500 x 1000 sheet gives 3. All four "four rings" sentences are gone |
| **G F3, P F2 (MAJOR):** boss root R0.2 does not meet brief 10.15 (R0.5 on every loaded corner) | **Accepted** | 3.2: **root R0.5 (+0.1 / 0) all round every boss.** 3.1: **the top edges of each bay are broken 0.5 x 45 (+0.1 / 0)** so the radius clears them: 0.20 mm apart (script); worst case (R0.6, boss 0.15 out of place) 0.02 mm and still no overlap (script). Hard-stop land left beside a boss: 0.5 mm flat on the gland wall and 0.4 mm on the outer wall, plus the stop web's top; bearing 47 MPa. Break 0.5 (P) was taken, not 0.6 (G): it leaves 0.1 mm more land and clears just as surely. 8.3 rows 8, 24 to 27 |
| **P F2 (MAJOR), the lead's note C1:** the round boss cannot grow; use a stadium boss 4.8 x 7.0 | **Accepted, and taken one step further** | 3.2: **stadium boss 4.80 across x 7.00 along x 7.00 high.** The reviewer put the extra length on one side of the screw. Then the screw pulls 1.5 mm off the centre of the section and bends the boss towards its thin end. **Revision B puts the screw at the middle** (round ends 1.10 mm either side). The bay and the stop web moved 1.10 mm clockwise with it; the closing turn is unchanged (0.25 mm, script). Net area beside the thread 20.9 mm2 (was 9.8); tension 51 MPa at the largest tightening; peak at the root 89 MPa; first yield sideways 1,084 N across the channel and 1,606 N along it (round boss: 530 N). Mass +2.4 g on the top ring; rim +1.3 g against r3 (limit +15). 8.3 row 23 |
| **G F4, P F3 (MAJOR):** the channel faces are not located on the drawing; a boss can touch a wall (0.00 or -0.10 on paper) | **Accepted** | 3.1, 5, 7: channel faces **dia 291.00 +-0.05 and dia 301.60 +-0.05**, concentric with the band's outside within 0.05. Least room per side now **0.10 mm** (stack in section 5; the reviewer's 0.125 left out the place of the hole). 8.3 rows 28 and 29 |
| **P F1 (MAJOR):** countersinks and bosses lie on two circles that the drawing does not tie together; a countersunk head is a wedge and bends the boss (245 N per 0.05 mm) | **Accepted** | 3.1, 3.2, 5, 7: **both circles dia 296.30 +-0.05**; each hole, boss and bay end within dia 0.05 of its place; **each countersink concentric with its hole within 0.05, picked up on the holes after the part is turned over** (G asked 0.1: the tighter value is taken). At the 0.05 mm that is left: 245 N on each boss, 62 MPa of bending, 113 MPa with the tension, 198 MPa peak (script). Drawing note 10 asks the shop to try the two parts together. 6.1 check 5: each screw ends in the middle of its countersink |
| **H 3 (MAJOR), G F8 (minor):** the ruler cannot see a proud head (it rests on the lips, 1.2 mm above the heads) | **Accepted. The two reviews differ: H's card is taken, G's coin is not** | 6.1 check 7 and step 7b: **long edge of a bank card along the screw circle, a torch behind it, then a fingernail.** A coin has a rounded, raised rim and can slide over a step of 0.05 mm; a card's straight edge with light behind it shows it. The card's ends lie at r 154.2, inside the lip at r 163.3 (H's figure, agreed) |
| **H 4 (MAJOR), G F9 (minor):** the tube and glass checks of step 7b cannot be made upside down | **Accepted, both ways.** G wanted the check before the turn-over, H after the screws | 6.2: the torch check is in **step 7** (before the tape) **and again in the new step 7b+** (closed rim turned right way up, before S1 is bonded). The second one is the one that matters: a tube pinched during the turn-over would otherwise be found only after the silicone is on, and cost the spare ring and 72 h |
| **H 5 (MAJOR), G F11, P F5 (minor):** "firm with the long arm of the key" can reach 1.5 N m and break a screw in a blind boss | **Accepted. The reviews differ on the grip and the number** | Section 6 (the grip) and 4.3: **long arm in the screw, turn by the short arm, 0.4 to 0.6 N m, target 0.5.** P's wording (short arm in the screw, long arm with one finger, 0.4 N m) is not taken: with the long arm as the lever the limit is the cook's care; with the short arm it is the lever. P's reason for 0.4 N m was 131 MPa in the round boss on gas; the stadium boss carries 64 MPa at 0.6 N m. Screw tension 309 to 1,059 N (script); the screw breaks at 2,429 N or more |

### 1.2 Minors

| Finding (review, number, class) | Decision | What changed in the definition, or the proof |
|---|---|---|
| **G F5:** model the screw from `bought/fasteners.py`; its `csk_seat()` gives 6.40 and must not size this countersink | **Accepted** | The script now takes `fasteners.solid("92125A128")` and asserts the head against the module. Seated on the solids: 0.20 under, no overlap with the seat ring, 11.0 mm3 of thread overlap and nothing outside it. 8.2 says "6.8 written as a number"; 8.3 row 30. Correcting `csk_seat()` is not this job's file: "For the lead" 3 |
| **G F6:** the head-height stack leaves out the offset between countersink and thread; at the stop the boss is 0.25 past its place | **Accepted** | 4.1: new rows: 0.12 with the angles at their worst, **0.07 with the head 0.05 off-centre as well**; range 0.07 to 0.26. Step 7b: start all twelve screws before tightening any, and do not hold the ring against its stop |
| **P F8:** the countersink suits the bought screw, not "every head" (the largest ISO head ends proud) | **Accepted** | 4.1: the claim is withdrawn; "only 92125A128"; countersink angle 90 +-1 deg on the drawing. 8.5 risk 10 |
| **G F7, P F4, H 7:** the blind thread has little room; the drill-depth note contradicts its own floor (0.80 against 0.90); catch a short thread as a visible gap | **Accepted, with one number changed** | 3.2, 4.3, 7 (M-D05 note 5 and 6), 6.1 check 2. Depth is measured **from the plate's underside** (0.30 at most). P's own stack gives 1.95 - 0.30 - 0.751 = **0.899**, not 0.90, so the floor on the drawing is **0.85 at least** (0.95 nominal). **New: a flat-bottomed hole to 7.90 is allowed**, which gives the tap 1.40 mm of lead (2.8 pitches) instead of 0.80, with 1.05 mm or more of metal under the seen face. Plug and taper taps forbidden. Acceptance by the bought screw on the bare ring (tip 6.45 mm deep, 6.74 for a long screw: it cannot bottom in a good hole; script). H's separate "minimum drill depth 6.9" is not added: "full thread 6.5 MIN" already implies it |
| **P F4:** rinse the blind holes after anodising | **Accepted** | 7, M-D05 note 1 |
| **P F5:** on a gas flame the boss and thread creep and the clamp relaxes; the screw's strength class is unknown | **Accepted in part** | The boss part is solved by the stadium boss (64 MPa hot against 103). The thread part cannot be designed out: the engagement (4.0 to 4.6 mm) is fixed by the wall height and the 2.0 mm plate, both closed sizes. 4.3 says it plainly; 6.4 and step 7b+ give the check (paper strip after the first gas cooking); 8.5 risk 11. Strength class: 3.3 and UNCONFIRMED 1 |
| **P F6:** the boss wall is 0.75 to 0.80 at its worst | **Accepted** | 3.2, 5: boss width **4.80 0 / -0.05**, thread within dia 0.05 of the boss: least wall **0.80** (script); 1.95 along the channel. 8.3 row 17 |
| **P F7, G F13, the lead's note C1:** the drop and the boss's tension and bending are not in the definition | **Accepted** | New 4.6 and the strength table of 4.3. Side load the joint carries before the first boss yields: about 18 kN (script; round boss 10 kN; r3 25 kN). Beyond that the bosses lean on the walls after 0.25 mm |
| **P F9:** "no light between ring and band anywhere" can fail on good parts | **Accepted in part** | 6.1 check 6: a strip of printer paper (0.1 mm) must not enter; a hairline of light at the vents is normal. The drawing keeps "flat within 0.5" (closed in brief 10.9; what 0.2 costs is unknown) and gains "rough both faces before finishing either" |
| **G F10:** turning the ring up to 30 degrees over the tube can drag the tube | **Accepted, with a different mark** | 6.1 check 9 and step 7: a **tape tick** (masking tape across the joint, cut with the knife) instead of a pencil tick: pencil does not mark anodised aluminium well, and the tape is on the table anyway. The ring is laid on 1 to 3 mm from its place |
| **G F12:** water from the band reaches the unbonded strip under S1 | **Accepted** | Step 7c, 8.2 (`s1_beads`, `s1_head_ring`): the middle bead is replaced by a closed ring of sealant about 20 mm across round each paper square |
| **H 6:** the dry fit does not say how to hold two bare rings | **Accepted** | 6.1 check 4: top ring face down on a towel, seat ring lowered onto it; one rule for both cases ("the ring on top, clockwise as you look down on it"), stated at the head of section 6. The direction was checked again here: turning the lid over swaps the rings and the sense together |
| **H 8:** never put a socket-head M3 x 8 into a bare boss | **Accepted** | 3.3, 6.1 check 2, step 7b, 8.5 risk 10 |
| **H 9:** "re-tap" is not a home step | **Accepted** | 6.1 check 3; M-D05 note 6 makes the threads the shop's job |
| **H 10:** opening the rim assumes a whole dome | **Accepted** | 6.3 rewritten: broken glass (gloves, face down on a towel, lift the seat ring off), hub and nut off first, tube alone |
| **H 11:** the band cannot be opened for cleaning any more | **Accepted** | New 6.4: the five-second drain through the twelve vents |
| **H 12:** bonding pressure and the board | **Accepted** | Step 7c: roll S1 down with a bottle; board at least 340 mm across; 4 to 5 kg |
| **H 13:** the test offcut on scrap aluminium does not test the real surface | **Accepted** | 7, order remarks: ask for one anodised offcut from the same batch. If none comes: the fingernail test on S1's edge after 72 h (step 7c), which is the real surface |
| **H 14:** turning the wrong way also ends at a stop | **Accepted** | Head of section 6 ("like closing a jar"); step 7a (look through a hole before any screw); the tape tick makes it unlikely. 4.4 says it honestly |
| **G section 3:** cleaning of the rim only partly covered (brief 10.16 item 6) | **Accepted** | 6.4 |
| **H section 4, P row 5:** thread strip load is 4.5 to 4.6 kN, not 6.9 kN | **Accepted** | 4.3: 4,616 N with the standard shear area 22.3 mm2 (script). The screw still breaks first: 1.31 times (A2-70) to 1.90 times (70 ksi) |
| **P row 20:** the clamp's gain when hot is about half the definition's value | **Accepted** | 4.3: +0.2 to +0.3 kN (was +0.4) |

### 1.3 Rejected

No finding was rejected outright. Three proposals inside accepted findings were not taken, with the reason in the tables above: the coin (G F8), the one-sided stadium boss (P F2), the long-arm grip (P F5).

### 1.4 The lead's notes C1 and C2

| Note | Answer | Where |
|---|---|---|
| **C1, strength of the boss** | Thread strip 4,616 N; largest screw tension 1,059 N; what opens the joint 49 N a screw. Boss tension 51 MPa, root peak 89 MPa, bending from the worst circle mismatch 62 MPa, all against 276 MPa. Drop on the edge: about 18 kN before the first boss yields, then the walls carry | 4.3, 4.6 |
| **C1, a larger boss** | Across the channel no (5.30 wide, 0.25 each side). Along it yes: 4.8 x 7.0, screw at the middle | 3.2 |
| **C1, blind tapping** | 6.5 mm deep is ordinary. The 0.80 mm behind it needs a thread mill or a true bottoming tap; the drawing names them, forbids plug taps, and allows a flat-bottomed hole that gives 1.40 mm. Not asked of JLCCNC yet | 4.3, 7 |
| **C2, opening the rim later** | It uses up S1. One ring per 500 x 500 sheet: two sheets are bought; the guide says the second is the spare | 3.4, 6.3 |

---

## 2. For the lead

Only the points that need a ruling or an action outside this job's files.

1. **Purchase line 12: an opaque sheet, quantity 2. Which colour?**
   - What is needed: solid silicone sheet, food grade, 2.0 mm, 200 C or more, at least 350 x 350 mm, **opaque**, 2 pieces. No listing has been confirmed (the list's red alternate, B0812YRSVZ, does not say food grade).
   - *Recommendation: red, as the model and r3 show it.* No colour changes in the model, and the founder has seen the red ring. Black is as good technically and hides an oily mark better; it changes one colour in `part_style.py`.
   - Cost either way: about USD 30 more than today for the second sheet (est.).
   - If no opaque food-grade sheet is found: the transparent one fails brief 10.18 item 1. Then the lead must rule whether "food grade" may be given up for the pan seal of P1 (its food is not eaten: brief section 8, item 12), or the heads are accepted as visible from below. *I recommend the first.*
2. **The tolerances of +-0.05 mm on diameters of 291 to 304 mm, and the price.** JLCCNC states +-0.02 as possible "by geometry" [R9]; this has not been quoted.
   - *Recommendation: keep +-0.05 and ask in the quote.*
   - If the shop refuses or the price jumps: +-0.10 on the two circles doubles the wedge load on the bosses to 490 N: 124 MPa of bending, 175 MPa with the tension, about 300 MPa at the root's peak, which is over yield locally. I would then not relax the circles; I would relax the channel faces first (the least room falls from 0.10 to 0.05 mm).
3. **`bought/fasteners.py`: `csk_seat()` is 0.2 mm too small for every flat head** (it leaves out the head's 0.2 mm band; G F5). A model module, not this job's file. *Recommendation: its owner corrects it to `head_d + 2 * (under_flush + band)` and every countersink sized with it is looked at again* (the rim's is a number and is not affected).
4. **The thread in the hot aluminium on gas** (P F5). At the top of r3's gas estimate (245 C) the thread would creep and the clamp relax to about 500 N or more (est.). It cannot be designed out without changing a closed size (the 8.48 wall or the 2.0 plate).
   - *Recommendation: accept, with the check after the first gas cooking.* It costs nothing and nothing opens.
   - The other way (a thicker top ring, 3.0 mm, for 1 mm more thread) changes brief 10.9 and 10.14 item 4 and the glass's clearance to the ring: not recommended.
5. **Say the cost to the founder in one line of the order guide:** hiding the twelve heads costs about USD 70 to 100 on P1 (est., H section 5: top ring from 10 mm plate +30 to +60, one pack of screws +10, the second sheet +30).
6. **Three decisions of this closing that go beyond what the reviews asked.** They are in the definition; overrule them if you see it differently:
   - the screw at the **middle** of the stadium boss (so the bay and stop web moved 1.10 mm);
   - the **flat-bottomed hole** allowed on the drawing (to 7.90 mm from the boss end);
   - the floor under the seen face stated as **0.85 mm at least** (was 0.9; the stack gives 0.899).
7. **Work for other files** (not done here, by the task's rule): `proto/order/PURCHASE_LIST.md` lines 12 and BP-17; `part_style.py` (the name and colour of the sheet that is bought); the two JLCCNC drawings and the order remarks (section 7, including the anodised offcut); `proto/guide/ASSEMBLY.md` and `CLEANING.md` (section 6); the order guide's "check before you pay" (the McMaster page: head 6.0 x 1.7 and the tensile strength) and "complain to the shop in time" (6.1 checks 2, 3, 5, 6, 7).

---

## 3. Not confirmed by anybody

What only a page, a quote or a built part can show.

**A page or a quote:**
1. McMaster 92125A128: head dia 6.0 x 1.7, pack of 100, and its strength class (A2-70 or 70 ksi). Read from a search snippet only.
2. JLCCNC: the blind thread as drawn (thread mill, bottoming tap or flat-bottomed hole); what happens to threads in anodising; the +-0.05 tolerances; picking the seat ring up on its holes for the countersinks; the flatness of a 2.0 mm ring cut from 10 mm plate; the price (USD 90 to 190 for two top rings, est.).
3. An opaque, food-grade, 2 mm silicone sheet rated 200 C or more.

**A built part:**
4. That the seen face shows no witness over the twelve blind holes after 7 mm of plate is machined away and the part is anodised (0.95 mm of metal over each drill point).
5. That all twelve bosses drop into the channel and the ring turns to its stop (the dry fit).
6. That the heads end 0.07 to 0.26 mm under the surface (the bank card).
7. That twelve screws pull the top ring flat (the paper strip).
8. The real screw tension from the short-arm grip: the 0.3 to 1.1 kN is a calculation with assumed friction.
9. That the clamp stays closed after cooking on gas (paper strip on the cold lid).
10. That RTV108 holds S1 on the anodised recess, releases from baking paper, and that the paper squares and sealant rings stay put while S1 is laid in.
11. That S1 seals a 12 in pan over the twelve hollows (the rim leak in the air test).
12. That the tube is not dragged or pinched by the last turn and the turn-over (step 7b+).
13. The drop: an energy estimate only. No part was dropped and no finite-element run was made; the stress concentration factors are read from standard charts (est.).

---

## 4. Final key numbers (script, revision B)

| Quantity | Value |
|---|---|
| Screw | 12 x McMaster 92125A128, M3 x 8 flat head, 18-8, on dia 296.30 at 15 + 30k deg, from below |
| Countersink | 90 deg to dia 6.8 +0.1 / 0 in the seat ring's underside; head 0.20 under (0.07 to 0.26) |
| Pad / air under the boss | 1.25 0 / -0.10 / 0.23 (0.18 to 0.48) |
| Boss | Stadium 4.80 (0 / -0.05) x 7.00 x 7.00 high (0 / -0.10), root R0.5 (+0.1 / 0), screw at its middle |
| Boss to walls and to stop web | 0.25 each (0.10 least to a wall) |
| Bay | Round ends R2.65 centred 1.10 before and 6.65 after the screw's axis; top edges 0.5 x 45 |
| Stop web / pocket | 2.5 thick, 3.75 to 6.25 before the axis / round-end centres 6.65 after one screw and 8.90 before the next |
| Thread | M3-6H blind, full thread 6.5 at least; engaged 4.62 (4.02 least); screw tip 0.98 (0.34 least) short of its end |
| Metal under the seen face | 0.95 over the drill point (0.90 least; drawing 0.85 MIN) |
| Tightening | 0.5 N m (0.4 to 0.6): 309 to 1,059 N per screw |
| Thread strip / boss tension / root peak | 4,616 N / 51 MPa / 89 MPa |
| Masses | Seat ring 185.2 g, top ring 68.7 g, screws 6.7 g; rim +1.3 g against r3 |
| Unchanged against r3 | Seat ring outside the channel: 0.000 mm3; glass to top ring 2.049 mm; height; pan range |
| Pan silicone | Opaque, 2 sheets of 350 x 350 mm or more (one spare ring) |
