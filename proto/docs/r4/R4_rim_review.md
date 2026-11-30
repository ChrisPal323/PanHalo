# Review of R4_rim.md: the rim with its twelve screws hidden (first round, independent)

Review of `proto/docs/r4/R4_rim.md` and its scripts `lid/rim_r4_check.py`, `lid/r4_lid_lib.py`, before anything is modelled.
**30 November 2026.** Written by an engineer who did not write the definition. My job is to find what is wrong, missing or
cannot be built.

Tags: **(est.)** an estimate; **UNCONFIRMED** nobody has checked it. Frame as the definition: z = 0 at the glass's outer
surface at r 46.0, seat plane z -73.0, mm.

---

## In plain words

The idea is good and the geometry is right: screws from below into twelve bosses under the top ring, a raised pad under
each countersink, a stop web so the ring finds its place. I rebuilt every key number and they hold. Four things must be
fixed first:

1. **The pan silicone you would buy is clear.** You would see all twelve screw heads (and twelve white paper squares)
   through it from below. That breaks the "no visible screws" rule. Buy an opaque sheet (red or black).
2. **That sheet gives one ring, not four.** Opening the rim later tears the ring, so buy two sheets.
3. **The boss's root radius is 0.2 mm; the brief asks 0.5 mm for every loaded corner.** It can be 0.5 if the walls' top
   edges facing the boss get a 0.6 mm chamfer at the twelve screw places (hidden inside the band).
4. **The drawings do not locate the channel or the holes tightly enough.** With the general tolerance a boss can touch a
   wall and the ring may not drop in. Three tolerance lines on the drawings fix it.

The rest are small corrections to the assembly steps and the drawing notes.

---

## 1. How I checked

| What | How | Where |
|---|---|---|
| Read | HANDOFF.md section 1; brief 10.12 to 10.26; R4_rim.md; both scripts; `rim_r4_numbers.json`; `lid_rim.py`, `params.py`, `bought/fasteners.py`; R1 sections 2.1 and 6.3; R9 sections 1 and 2; R13 2.3 and 3; PURCHASE_LIST.md lines 9 to 12; P1_r2_lid_group.md 4.1 and 11 | - |
| Every key number again, by my own arithmetic (no code of the definition used) | `python3 proto/docs/r4/review/R4_rim/recompute.py` (1 s) | `review/R4_rim/recompute.out` |
| The definition's r4 rings and the bought screw against the r3 model | `python3 proto/docs/r4/review/R4_rim/solids_check.py` (builds the six lower-lid modules, the definition's two rings, and 92125A128 from `bought/fasteners.py`; seats the screw by bisection; distances and common volumes to every lower-lid part; hex-key path) | `review/R4_rim/solids_check.out` |
| The definition's own script | Not re-run (2 min); its JSON read: 45 rows, 38 ok, 0 failed, 7 information, as the text says | - |
| Rulings | Line by line, section 3 below | - |
| Steps | Walked through 6.1, 6.2 and 6.3 as the founder would do them, with the bowl stand, a 2.0 mm L-key and a ruler | Findings 8 to 12 |

Not checked: the drop of the whole lid on its rim (the strength lens review `review/rim_physics/` does it); the cartridge
definition (not mine).

---

## 2. Findings

### F1. BLOCKER: the pan silicone on the purchase list is transparent, so the heads show from below

- **Evidence.** `proto/order/PURCHASE_LIST.md` line 12 is now "Amazon **Transparent** Silicone Rubber Sheet Food Grade
  500 x 500 mm, B0F3WNLBFZ, select 500 x 500 x 2 mm". The definition (In plain words, line 14) says "the **red** pan
  silicone covers them". Brief 10.18 item 1 lists "under the rim" as a direction from which no head may be seen; the cook
  sees the underside every time the lid comes off the pan. Through clear silicone one sees twelve shiny heads in their
  countersinks, twelve white 12 mm paper squares and twelve RTV dots, on the circle where a 12 in pan sits.
- **Fix.** The definition states: "S1 is opaque (red or black), solid, food grade, 2.0 mm, 200 C or more". The purchase
  list's line 12 changes to an opaque sheet (the listed alternate, SOFIALXC red B0812YRSVZ, is "not stated food grade", so
  it is not a drop-in; the purchase-list job finds one). Black hides an oily ring best; the definition already calls it red.
  (The hands lens review found the same; I confirmed it from the list itself.)

### F2. MAJOR: one 500 x 500 sheet gives one S1 ring, not four; opening the rim needs a second sheet

- **Evidence.** S1 is 326 mm across, its hole 249 mm (no second ring fits inside). 500 // 326 = 1 per side: **1 ring**.
  The "four rings from the 36 x 36 in sheet" in 6.3 step 6 and question 6 is r3's Zoro sheet (914 mm), which the
  purchase list dropped (USD 247). Opening the rim tears S1 (6.3 step 2), so with one sheet there is no spare. Lead
  note C2 ("one spare ring must be in the sheet that is bought; check the sheet size") is therefore not met.
- **Fix.** Buy **two** sheets (or one of at least 330 x 660 mm). Section 6.3 step 6 reads "cut from the second sheet".

### F3. MAJOR: the boss root radius R0.2 does not meet brief 10.15 (R0.5 or more on every loaded corner)

- **Evidence.** The boss root carries the whole screw tension into the 2.0 mm plate. Net section at the root plane (the
  tap's lead is there, up to dia 3.0): 11.0 mm2. Tension 800 N at 0.6 N m (K 0.25, est.), about 1,200 N hot (+0.35 kN
  at +150 K, my estimate, as the definition's +0.4 kN), 2,000 N if over-tightened at 1.5 N m:

  | Screw tension | Nominal stress | Peak at R0.2 (Kt 2.6, est.) | Peak at R0.5 (Kt 1.9, est.) |
  |---|---|---|---|
  | 800 N | 73 MPa | 189 MPa | 138 MPa |
  | 1,200 N | 109 MPa | **283 MPa** (6061-T651 yield 276) | 207 MPa |
  | 2,000 N | 181 MPa | 472 MPa | 345 MPa |

  The definition limits the root to R0.2 because a larger radius would ride on the walls' 0.2 mm top-edge breaks. My
  check: root R0.5 with the 0.2 break interferes by 0.04 mm; the definition's R0.2 clears by 0.18.
- **Fix (proposed numbers).** Boss root **R0.5**. At the 12 bays only, the walls' channel-side top edges get a **0.6 x 45**
  break instead of 0.2 (the bay's own tool flare, about 9 mm long per bay). Root fillet to wall edge: **0.25 nominal**
  (R0.2 today: 0.18). Wall land left at the bays: gland wall 0.4, outer wall 0.3 (the joint's V takes 0.3 outside);
  everywhere else unchanged, so the hard stop still closes on the stop webs and the walls. All inside the closed band:
  never seen. Check row 8 of 8.3 becomes "root R0.5 to the 0.6 breaks: 0.15 or more". Or the lead rules R0.2 accepted
  with a torque limit (finding F11) and says so.

### F4. MAJOR: channel faces, hole circle and boss circle are not located on the drawings

- **Evidence.** Section 5 gets 0.10 mm of least room per side by taking the walls at +-0.05. The drawing notes of
  section 7 give only the gland wall's inner face (dia 288.6 +-0.1), the band's outside (dia 304.00 +-0.05) and, in the
  3.1 table, the channel width 5.30 +-0.10. The channel faces (dia 291.0 and 301.6) then come from a wall thickness of
  1.2 under ISO 2768-m (+-0.1): the gland wall's outer face is good to +-0.15 on r. Worst per side: 0.25 - 0.15 (wall)
  - 0.05 (boss circle on r) - 0.05 (boss place) = **0.00**: a boss touches the wall, and with a worse day the ring does
  not drop in. The hole circle dia 296.30 carries no position tolerance at all (2768-m reads +-0.5 at that size), and
  neither does the boss circle relative to the top ring's outside, which sets the step in the joint's V (it hides 0.1).
- **Fix.** Seat ring drawing: "channel faces dia 291.00 +-0.05 and dia 301.60 +-0.05; 12 holes dia 3.4 and the 12 bays'
  round ends: position dia 0.1 to datum A (band outside dia 304.00)". Top ring drawing: "12 bosses: position dia 0.1 to
  datum A (outside dia 304.00)". Then the least room is 0.10 per side, and the two rings are concentric within 0.1.

### F5. MINOR: model the screw from `bought/fasteners.py`; its `csk_seat()` must not size this countersink

- **Evidence.** Brief 10.23: `fasteners.py` is the only source of fastener geometry. The definition's script draws its
  own screw (socket 1.2 deep; the module's is 1.1). Seating the module's own 92125A128 in the definition's countersink
  by bisection on the solids gives the head top **0.20 mm** under the face (the definition: 0.20): the countersink
  is right. But `fasteners.csk_seat("92125A128", 0.2)` returns **6.40**, because it ignores the head's 0.2 mm
  cylindrical band that the module's own solid draws: in dia 6.4 that head sits **flush (0.00)**, and an ISO-largest
  head 0.16 proud.
- **Fix.** Parameter block: `screw = F.solid("92125A128", ...)`; countersink dia **6.8 written as a number**, not from
  `csk_seat()`. The lead has the owner of `fasteners.py` correct `csk_seat()` to `head_d + 2 * (u + band)`, because any
  other flat-head countersink sized with it comes out 0.2 mm too shallow.

### F6. MINOR: the head-height stack leaves out the offset between countersink and thread

- **Evidence.** A 90 degree head pushed off its countersink's axis by e rides up by e. After the ring has found its best
  place, holes (+-0.1 today) and bosses (+-0.05 plus circle) leave up to about 0.15 per screw (est.). McMaster head:
  0.20 under becomes 0.05 under (fine). ISO-largest head: 0.04 under becomes **0.11 proud**. Also, at the stop the boss
  axis is 0.25 past the hole's axis, more than the screw's 0.20 of play in dia 3.4: the first screws must drag the ring
  0.25 counter-clockwise (that way is free).
- **Fix.** With F4's position tolerances e stays at 0.1 or less: McMaster head 0.10 under at worst. Section 4.1 adds
  the row; step 7b says "do not hold the ring against the stop while tightening: it moves a little as the screws pull in".

### F7. MINOR: the blind thread has little room; a plug or taper tap is not acceptable

- **Evidence.** The screw's tip, at worst (long screw, small head, long boss, low ring), needs **6.16 mm** of full thread
  from the boss end (5.52 nominal). Drill 7.3 to full diameter: a bottoming tap with a 1.5-pitch lead leaves 6.55 of
  full thread (margin 0.39); with a 2-pitch lead 6.30 (0.14); a plug tap (4 pitches) 5.30, and the screw jams 0.86 mm
  before its head seats. The 0.95 mm over the drill point does not allow a deeper drill.
- **Fix.** Drawing note 4 adds "Taper or plug tap NOT acceptable". The dry fit (6.1) catches a short thread: the joint
  stays open at that screw (light shows) or the head stands proud. Fallback stays as risk 1 (one M3 x 6, 92125A126,
  2.6 mm engaged, at that boss only).

### F8. MINOR: the ruler check cannot see a proud head

- **Evidence.** The two lips stand 1.0 mm proud of the recess floor (z -72.0 against -71.0). A ruler laid across rests
  on the lips, **1.20 mm** above the McMaster head's top (solids check). A head 1 mm proud passes. The recess is only
  39.1 mm wide (r 124.2 to 163.3), so a card does not fit flat either.
- **Fix.** 6.1 and 7b: "slide a coin (20 to 25 mm) flat across each head on the recess floor: it must not catch or rock;
  then a fingernail across each head". No tool.

### F9. MINOR: step 7b's tube and glass checks cannot be made upside down

- **Evidence.** Upside down the tube lies under the top ring and behind the seat ring's web; the slit between the ring's
  bore and the glass (0.67 to 2.6 mm) faces the bowl.
- **Fix.** Move "torch at the slit: the tube is in place all round; ring to glass even" into step 7, before the tape,
  with the lid the right way up (as r3 step 7 did). Step 7b keeps the joint-line and head checks.

### F10. MINOR: turning the ring up to 30 degrees after the tube is in can roll the tube

- **Evidence.** The tube has 0.9 mm of room under the ring (lid 4.1; the model's r3 nominal glass: 0.96 mm), but the lid
  definition allows it to rise and lean on the ring at up to 0.2 N/mm: 178 N all round. Sliding the ring 70 to 78 mm over
  it at r 141 then takes 12 to 25 N m (mu 0.5 to 1.0, est.) and drags or twists the tube out of its place.
- **Fix.** In the dry fit (6.1), once the ring has stopped, draw one pencil tick across the joint on the band's outside
  (it wipes off). Step 7: lay the ring on with the ticks lined up and turn only the last 1 to 2 mm to the stop.

### F11. MINOR: "firm with the long arm of the key" can reach 1.5 N m

- **Evidence.** A 2.0 mm L-key's long arm is about 50 mm; 30 N of finger force gives 1.5 N m: 2,000 N in the screw,
  398 MPa (A2-70 proof 450), boss root 181 MPa nominal (F3 table). The definition wants about 0.6 N m.
- **Fix.** "Long arm in the screw, turn by the short arm between thumb and finger until it is firm" (about 13 mm x 40 N
  = 0.5 N m, est.).

### F12. MINOR: water from the band can reach the unbonded strip under S1 and stay there

- **Evidence.** The channel is vented by 12 breather slots and gets dish water (risk 6). Each dia 3.4 hole round an M3
  leaves a 2.0 mm2 annulus straight down to the countersink, under S1. The RTV beads run at r 129, 138 and 158: the
  20 mm strip between r 138 and 158, where the heads and paper squares are, is unbonded and has no way out. Brief
  10.16 item 6: what gets dirty must be cleanable.
- **Fix.** Step 7c: in place of the middle bead, a closed ring of RTV108 round each paper square, 2 to 3 mm outside its
  edges (about 0.3 g each, about 4 g in all, in place of the middle bead's 3 g); the beads at r 129 and 158 stay. Then a leak through a screw hole
  ends in its own sealed countersink.

### F13. MINOR: the definition does not answer all of lead note C1

Boss tension, boss bending and a drop are not computed (only hoop stress, root shear and thread strip). My figures:
root tension in F3; a boss as a 7 mm cantilever yields at about 730 N sideways (section modulus 9.2 mm3, est.); the
clamp's friction holds 2.9 kN before any boss is loaded (12 x 800 N x 0.3, est.). The drop is in the physics lens
review. The closing revision should quote these with C1.

---

## 3. The rulings, line by line

| Ruling | Met? | Evidence |
|---|---|---|
| 10.15 height 127.6 unchanged | met | Top face stays z -59.32 (definition B; no part above it) |
| 10.15 glass dome and drawing unchanged | met | Glass clearances as r3 (2.049 to the top ring, definition B; solids check: 2.049 with r4) |
| 10.15 basic hand tools, no soldering | met | 2.0 mm key, tape, paper, RTV; no new tool |
| 10.15 R0.5 or more on loaded corners | **not met** | Boss root R0.2 MAX (F3) |
| 10.15 no wall under the process minimum | met | Boss wall 0.90 round M3, 1.13 / 1.44 / 2.68 round the countersink; R1 6.3 says 0.8 |
| 10.15 every part needed; deleted parts listed | met | Pads, stop webs, bosses each have a job; "deleted: none" is stated |
| 10.15 method: definition before model | met | - |
| 10.16 item 6 cleaning of the rim | partly | No cleaning note; wet strip under S1 (F12) |
| 10.18 item 1 no head visible: above, side | met | Top face one face, one inner wire (definition B); band unchanged |
| 10.18 item 1 no head visible: under the rim | **not met** | S1 bought clear (F1) |
| 10.18 item 2 from below into blind threads of top-ring bosses; heads flush under S1; top face unbroken; metal on metal; glass, tube, pan sizes kept | met | Boss to pad 0.18 to 0.48; seat ring outside the changed zone identical (0.000 mm3); heads 0.04 to 0.50 under |
| 10.18 item 3 inserts in nylon | n/a | No printed part |
| 10.18 item 4 exact part in the STEP | partly | Right part number and head; script draws its own screw; `csk_seat()` wrong (F5) |
| 10.18 item 5 few kinds; stainless where wet | met | One screw kind, 18-8 |
| 10.21 items 1 and 3 purchase list follows r4 | partly | Line 12: clear, one ring per sheet (F1, F2) |
| 10.23 item 2 screw from the families | met | 92125A128 |
| 10.23 item 3 stainless where wet or hot | met | - |
| 10.23 item 5 head 6.0 x 1.7, 0 to 0.3 under | met (partly with offset) | 0.20 nominal, 0.25 at dia 6.9; 0.05 with 0.15 offset (F6) |
| 10.23 item 6 founder opens each page | stated | UNCONFIRMED 1 of the definition |
| 10.12 item 5 no calipers, gauges; makers' sizes with clearance | met, but | The ruler check does not work (F8) |
| 10.14 item 4 one band, sizes kept, 40 g at most | met | -1.4 g (I get -4.2 seat, +4.0 top, -1.1 screws) |
| 10.9 rim: Type II, NO bead blasting; flat 0.3 restrained; threads to gauge after coating; bore 278.0 | met | Drawing notes 7.1 and 7.6 |
| 10.8 item 4 drawing facts (tap drill modelled, threads stated, 2768-m) | met | Section 7 |
| 10.22 part numbers kept | met | M-D02, M-D05, BP-17 |

---

## 4. Manufacturing and fasteners

- **JLCCNC (R1 2.1, 6.3; R9).** Both rings fit the 3-axis envelope; channel 8.48 deep by 5.3 wide (1.6 x, rule 4 to
  6 x); round ends R2.65 for a dia 5 cutter; no undercut; two set-ups each. Concentric countersink to hole within 0.1
  across a flip needs datum A on the drawing (F4). The blind M3 is a normal tapped hole only with a bottoming tap or a
  thread mill (F7); JLCCNC states nothing about masking threads for anodising (R9): "re-tap" is the shop's job, the
  dry fit is the founder's check. The top ring from 10 mm plate uses 2.4 % of a 2.8 kg blank: the USD 90 to 190 for two
  (est.) is UNCONFIRMED; ask for the quote of both rings before the order.
- **Fastener (R13 2.3, `fasteners.py`).** 92125A128: M3 x 8 overall, head 6.0 x 1.7, 2.0 key, pack of 100, 18-8. The
  numbers in the definition agree with the module. R13 proposed 10 mm; the definition is right that a 10 mm tip would end
  at z -60.80, inside the 2.0 mm ring (my figure). Its page is UNCONFIRMED (search snippet only).

---

## 5. The definition's questions for the lead: my view

| Q | Definition recommends | Review |
|---|---|---|
| 1 | M3 x 8, not 10 | Agree (10 ends 1.48 under the seen face) |
| 2 | Countersink 6.8 +0.1 / 0 | Agree; add F6's offset row |
| 3 | Screw circle dia 296.30 | Agree, with the position tolerance of F4 |
| 4 | Stop webs | Agree; add F10's ticks so the turn is short |
| 5 | Tape for the turn-over | Agree (if the tape slips, the ring drops about 2 mm onto the glass and its bosses stay 5 mm in the channel) |
| 6 | S1 a consumable | Agree, with two opaque sheets (F1, F2) |
| 7 | Baking paper squares | Agree, with the sealed rings of F12 |
| 8 | Purchase list: one line changes | No: lines BP-17 **and** 12 change (F1, F2) |

---

## 6. Confirmed by recomputation

All by `review/R4_rim/recompute.py` unless marked.

- Channel mid circle r 148.15, width 5.30; boss to each wall 0.25 nominal.
- Head under the seat ring's face, countersink 6.8: McMaster 0.20, ISO-largest 0.04, small head 0.45 (0.50 at 6.9).
  Solids: the module's own screw seats 0.20 under, tip at z -62.80, thread overlap 11.1 mm3 (definition 10.7).
- Metal under the head 2.45 = cone 1.70 + plain hole 0.75.
- Boss end to pad 0.23 nominal, 0.18 to 0.48.
- Thread engaged 4.62 nominal, 4.02 least; tip to full-thread end 0.98 nominal, 0.34 least.
- Metal over the drill 1.70 (full diameter) and 0.95 (point).
- Thread strip 6,860 N against 3,520 N to break the screw.
- Masses: seat ring -4.2 g, top ring +4.0 g (analytic); with the definition's screws -1.1 g, rim -1.4 g.
- Clamp gets tighter hot: about +0.35 kN at +150 K (est.; definition +0.4).
- A 2 mm sheet over a 6.8 mm hollow under 0.015 N/mm of lid on the pan: no sag that matters (risk 8 agreed).
- Solids check: no lower-lid part overlaps the r4 rings or the screws (4 parts reach the rim zone: S1, S2, S3 and the glass; none overlaps; the gaskets sit at their modelled 0.03); tube to top ring 0.96, glass to top ring 2.049, both as r3; a hex key reaches all 12 heads from below with nothing in the way; a ruler across the lips stands 1.20 above a head.

---

## 7. Verdict

**Ready to model after the listed fixes.** Before the model: F3 (root R0.5 with the 0.6 breaks, or the lead's ruling)
and F4 (three tolerance lines) go into the definition and its parameter block; F5 (screw from `fasteners.py`, 6.8 as a
number). Before the order: F1 and F2 (opaque S1, two sheets) in the purchase list. F6 to F13 are text corrections to
sections 4, 6 and 7 of the definition and to the guide. No redesign is needed.

---

## 8. Files

| File | What |
|---|---|
| `proto/docs/r4/R4_rim_review.md` | This review |
| `proto/docs/r4/review/R4_rim/recompute.py`, `.out` | Arithmetic recomputation of every key number |
| `proto/docs/r4/review/R4_rim/solids_check.py`, `.out` | The definition's rings and the bought screw against the r3 lower lid |
