# P1 order guide (release r4, 1 December 2026)

This page tells you what to order where, in which order, and what to check before you pay. Everything you upload is in
`proto/order/`, one folder per supplier; every made part has its order sheet beside its files (`*_order-sheet.md`) with the
same text as its row below. The bought parts are in `PURCHASE_LIST.md`. The checks before paying are in `../VERIFICATION.md`.
**[unconfirmed]** = a field or option on JLC's forms that the research (R1, R9) could not confirm: look for it on the form; if it
is not there, write it in the remarks or ask by message. (est.) = estimate. UNCONFIRMED = nobody has confirmed it.

**Nothing of r4 has been built.** Every number here comes from the model and its checks (`../docs/r4/RELEASE_r4.md`), not
from parts in hand. That is why the gates below exist: each one tests the cheapest thing first, before the expensive order.

## What is in the tree

<!-- BEGIN tree (written by cad/p1/review/sync_order_tree.py) -->
| Folder | What | Files |
|---|---|---|
| `JLCPCB/head_board/` | Gerber archive, parts lists (**r4 list `_bom_jlc_r4.csv` to upload**, all 18 LEDs white; the released `_bom_jlc.csv` with amber and red is the alternative), placement file (CPL), full parts list | 5 |
| `JLCPCB/fan_board/` | the same for the fan board | 4 |
| `JLCPCB/SIMPLIFIED_BUILD.md` | what is placed, what plugs where, the board checklist | 1 |
| `JLCCNC/` | 13 machined parts: STEP + drawing PDF + order sheet each | 39 |
| `JLC3DP/` | 15 printed parts: STEP + order sheet each | 30 |
| `sheet_metal/` | 9 laser-cut parts: DXF + drawing PDF + STEP + order sheet each | 36 |
| `home_print/` | 6 parts you print at home: STEP + order sheet (settings) each | 12 |
| `glass_dome/` | the dome M-D01: drawing, DXF, quote request (released, unchanged) | 4 |
| `PURCHASE_LIST.md`, `purchase_list.csv` | the bought parts (written together by `make_purchase_list.py`) | - |

Counted against `cad/p1/PART_LIST.md` by `cad/p1/review/sync_order_tree.py`: 43 made parts and assembly aids in the four folders, plus the glass dome and the two boards. Changed or new in r4 (27 part numbers, upload their `_r4` files): M-C01, M-C10, M-C11, M-D02, M-D05, M-F02, M-F04, M-F05, M-FW01, M-G01, M-G02, M-G03, M-G05, M-G06, M-G07, M-G08, M-G09, M-H01, M-K01, M-S01, M-T01, M-X01, M-X02c, M-X06a, M-X08, M-X09, M-X10. Deleted in r4 and gone from the tree: the filter frame M-C04, the printed inlet sleeve, the button cap, the light arcs, the coring jig M-X04a/b. `old/` and `resin_dome/` are kept for the record and are not ordered.
<!-- END tree -->

## What changed since r3, in plain words

- **No screw head shows anywhere.** The twelve rim screws now come from below (McMaster-Carr 92125A128) into blind threads in
  the top ring, under the red pan silicone. The head has no screws on top: its cap twists on and is held by a small sliding
  bolt that you push back with the 1.3 mm hex key through a pinhole in the cap's left side. The four drum screws sit under
  four small black caps (M-F05, new part).
- **No nuts in printed parts.** Every thread in nylon is a brass heat-set insert, pressed in with a soldering iron (see
  "Heat-set inserts" below). The screw kits and nuts are gone from the purchase list; every screw is one McMaster-Carr part
  number, with two stated exceptions (purchase lines 6a to 6c).
- **A stiffer twist-lock.** The hub (M-H01) has three solid blocks with 3 mm lugs; the drum (M-FW01) has three closed claws;
  three ball spring plungers (McMaster-Carr 85015A46) give the click; a new turned aluminium pilot sleeve (M-F02) centres the
  drum. The printed inlet sleeve is gone.
- **Glass-free filter in a replaceable cartridge.** The aluminium filter frame M-C04 is gone. A printed frame M-C10 with a
  top grid M-C11 holds the pleated media (cut from a Filtrete MPR 1900 furnace filter: polypropylene, no glass fibre) and a
  honeycomb carbon disc. You make three cartridges (`../guide/FILTER_CARTRIDGE.md`). The basket M-K01 has a hook band for
  your fingernail; the cap M-C01 has a lead-in on its chimney.
- **The light is a lit chamfer.** The old light arcs are gone. A white light tray M-G06 and three white window segments M-G08
  (home prints in white PETG) form the lit edge; all eighteen LEDs on the head board are white (new parts list, no new board).
  **The head board is ordered with white solder mask.**
- **The button** M-G03 is a soft black TPU insert (home print, or JLC3DP if a flexible material is offered). **The USB-C
  cover** M-G07 is reshaped. The head base M-G01 and cap M-G02 are new designs; two head bases are ordered (one spare).
- **New small parts:** plunger plugs M-F04, screw caps M-F05, latch bolt M-G09, practice block M-X10 (for practising the
  inserts), lip template M-X08 and potting stand M-X09 (home prints for the cartridge). The disc guide M-X01 is now a home
  print. The carbon coring jig M-X04a/b is gone (the honeycomb comes cut).
- **What hiding the twelve rim heads costs on P1** (brief 10.30 item 5): about USD 70 to 100 (est.) more on the two rim rings
  (threads in bosses, countersinks from below, the tighter pair of screw circles).
- **Re-order only r4 parts.** Column "Rev" says which files changed: r4 files end in `_r4`. If you ordered anything of r3, it
  is not usable for the r4 parts.

## Order of actions and the gates

1. **Day 1 (no gate):**
   - Send the glass dome quote request (`glass_dome/P1_glass_dome_RFQ.md`), if not already sent.
   - Buy purchase lines **1** (two Flash 2004 motors; or line **1b**, the four-pack, only if you accept its checks), **2**
     (battery), **3** and **3b** (cables).
   - Send the two sample requests: **18b** (product-grade filter media) and **19b** (honeycomb carbon discs dia 64.0 x 15.5).
   - Open every McMaster-Carr page of the purchase list (lines 5a to 5k, 8) and compare it with the line (VERIFICATION.md,
     list A); then order them in one McMaster-Carr order, with the Accu / Aspen lines 6a to 6c. Buy the rest of the purchase
     list (silicone, filter, carbon pad, sealants, filament, the hex key set and the iron if you need them).
2. **Gate C, the cable (when lines 3 and 3b arrive):** beep the six-wire cable with the meter (VERIFICATION.md, list C). Then do
   the board checks of section 5 and order the two boards. The head board: **white solder mask**, black print, the **r4 parts
   list** `JLCPCB/head_board/P1_M-E01_head-board_bom_jlc_r4.csv`.
3. **Gate L, the light (a day after the PETG arrives):** print the light tray M-G06 and the three window segments M-G08 at home
   and do the phone-torch bench test of `../docs/r4/R4_head_light_port.md` section A6 (a foil-covered phone torch with a 1.5 mm
   hole stands in for one LED; look for points of light, glow lines and leaks). The head cap M-G02 is ordered only after this
   test, because its window slots and shadow lines are what the test judges (brief 10.31 item 8). Step 4 of that test puts a
   cap over the tray: before the real cap exists, use a home print of `JLC3DP/P1_M-G02_head-cap_r4.step` in black filament
   (brief 10.47 item 2). **The first print of the test is the graded front segment** (brief 10.48 item 6): the front is the
   weakest segment (about 3 to 1, est.). **Gate L also holds the button's wobble test** (brief 10.48 item 5;
   `../docs/r4/R4_head.md` section 5, "Wobble"): home-print the TPU button M-G03 and set it in the home-printed cap over a
   head board once it is in hand (the boards are ordered before this gate); press 3 mm off centre with a fingertip: it must click, its far edge must stay below the head's top and the
   face must not feel spongy before the click. If it fails, print the variant named there (face dia 14); if both fail, the
   fallback of that section (a hard button on a three-arm flexure) is used. The cap is ordered only when both tests pass.
4. **Gate P, the plunger page:** open the McMaster page of the ball plunger 85015A46 and read its force, travel, body length
   and which end has the slot (VERIFICATION.md, list A). Only then pay for the printed parts: the drum's plunger holes are drawn
   for it.
5. **Printed parts (JLC3DP), after gates L and P:** every part in `JLC3DP/` except the wheel M-FW02 (gate M). Section 2.
6. **Machined and sheet parts without a gate, now:** basket M-K01, clamp ring M-FW05, column sleeves M-S01, floor spacers M-S02,
   pilot sleeve M-F02, and every sheet part. Sections 3 and 4.
7. **Gate M, the motor (when the motors arrive):** ruler checks (VERIFICATION.md, list B). Flash 2004: two **opposite** base
   holes 12 mm apart centre to centre (a square pattern of 12 mm sides: stop and tell the lead); the two bell-face holes about
   5 mm apart. Four-pack (line 1b): all three checks of brief 10.25. Then order the hat M-T02, the hub cup M-FW03 and the wheel
   M-FW02.
8. **Gate G, the glass (when a glass factory confirms the dome's section in writing):** seat ring M-D02, top ring M-D05, hub
   M-H01, clamp nut M-H02, cap M-C01, nozzle ring M-C02. These are the expensive parts that the dome's shape decides.

Spares are in the quantities (2 of most parts; see each row). Nothing is ordered twice by mistake if you upload only the files
named in the rows.

## Heat-set inserts and the soldering iron

Threads in the printed nylon parts are small brass inserts (McMaster-Carr 94459A130 for M3, 94459A120 for M2) that you press
into a printed hole with a hot soldering iron: the brass melts the nylon round its knurl and locks in when it cools. This is the
one tool added in r4 (brief 10.18 item 3). You need a plain 40 W iron whose tip socket takes a 1/4 in (6.35 mm) shank and the
two McMaster-Carr insert tips **92160A227 (M3)** and **92160A311 (M2)** (purchase lines 5j, 5k). If you have no iron: line 31
(an iron), or its alternate (an iron kit with its own insert tips; then you do not buy 5j and 5k). Practise first on the two
practice blocks M-X10 (ordered with the printed parts; four extra inserts of each size are counted in the packs). The guide's
steps I0 to I3 say how (`../guide/ASSEMBLY.md`). No soldering of wires anywhere.

## Home printing (your FDM printer)

| Part | Material | Purchase line | Notes |
|---|---|---|---|
| Light tray M-G06 (1 + 1 spare) | plain white PETG, opaque | 30 | not PLA (the head reaches about 64 C); floor sheet on the bed, no supports; its order sheet has the settings |
| Window segments M-G08 (3 + 3 spare) | plain white PETG | 30 | lying on the long flat inner face; ten-minute prints: the evenness is tuned with them (brief 10.35 item 3) |
| Button M-G03 (3: one of each pad length) | black TPU 95A | 29 | home print is the first way; JLC3DP only if it offers a flexible material with an even matt face (brief 10.31 item 3) |
| USB-C cover M-G07 (3) | black TPU 95A | 29 | or order it from JLC3DP in FDM TPU 95A (its row) |
| Disc guide M-X01, lip template M-X08, potting stand M-X09 | any filament (PLA or PETG) | 29 or 30 | the cartridge's tools (`../guide/FILTER_CARTRIDGE.md`) |
| **Not at home:** cartridge frame M-C10 and top grid M-C11 | MJF PA12 natural grey, from JLC3DP | - | PLA and PETG soften below 80 C, ABS and ASA at about 95 to 100 C; the cartridge sees about 104 C (R4_cartridge 7) |

The STEP files of the home prints are in `home_print/`, each with its order sheet (settings, orientation, fit).

## Questions to send with the quotes (answers in writing)

Each is a wall or a tolerance under the process rule or at its edge that a ruling accepted on condition that the shop confirms
it (brief 10.45 item 5 lists them). The same text is in the part's remarks.

**JLCCNC (machining):**
1. **Cap M-C01: the roof over the cartridge is 0.60 mm** (a turned ledge 0.65 wide, r 68.55 to 69.2): can you turn it? (brief 10.41)
2. Seat ring M-D02: web 1.2 over dia 329; two walls 1.2 x 8.48 high with twelve pockets 5.3 wide: can you hold them?
3. Top ring M-D05: least wall 0.80 round each blind M3 thread; thread milled or bottoming tap (no taper or plug taps).
4. Seat ring and top ring: both screw circles dia 296.30 +-0.05 (a pair; if not held, measure both and send the values).
5. Hub M-H01: lugs 3.00 +-0.05; register dia 72.50 0/-0.05; can you thread-mill M87.6 x 1.5 (also the nut M-H02)?
6. Pilot sleeve M-F02: walls 0.80; fit on the hub's register 0.05 to 0.10 mm radial: what do you hold (brief 10.32 item 2)?
7. Do you tap M2 (hub cup M-FW03)? If not, do not order M-FW03 and tell the lead.
8. Do you mask threads and fits during anodising? Do you supply a dimensional report, at what price?

**JLC3DP (printing):**
1. **Head cap M-G02: skins of 0.80 mm outside the four pockets and the bolt's slot, two lips of 0.55 mm above and below the lit
   band, and 113 raised grip ribs 0.40 mm proud x 0.80 mm wide on the side wall** (brief 10.31 item 1, 10.45 item 4, 10.48
   item 4): can you print them in MJF PA12, the ribs crisp and not faint?
2. Head base M-G01: a 0.75 mm band over the USB-C socket and 0.82 mm of nylon beside the M2 insert holes (brief 10.31 items 6, 9).
3. Lower drum M-FW01: one place of the bellmouth 0.95 mm (MJF rule 1.0; brief 10.45 item 4); keep the crush ribs in the holes.
4. Is natural (undyed) grey PA12 offered (cartridge frame M-C10, grid M-C11)? Is a flexible material offered for the button M-G03?

## 1. Every made part

<!-- BEGIN parts table (written by cad/p1/review/sync_order_tree.py) -->
| No. | Rev | Name | Service | Process | Material | Colour | Finish | Qty | Files (in `proto/order/`) | Remarks to paste (and gate) |
|---|---|---|---|---|---|---|---|---|---|---|
| M-D01 | r2 | Glass dome dia 281, 3.0 mm tempered, centre hole 92.0 | pan-lid glass factory | factory mould, tempered | soda-lime glass, tempered | clear | edge ground, flat within 0.5 | per the quote request (samples first) | `glass_dome/P1_glass_dome_RFQ.md`, `glass_dome/P1_M-D01_glass_dome.pdf`, `.dxf` | released: the quote request as it stands (already sent) |
| M-E01 | r4 | Head board (assembled) | JLCPCB | 4 layers, ENIG, assembled both sides | FR-4 | **white mask, black print** | - | 5 bare, 2 assembled | `JLCPCB/head_board/` (gerbers, **`_bom_jlc_r4.csv`**, CPL) | section 5 |
| M-E02 | r4 | Fan board (assembled) | JLCPCB | 4 layers, ENIG, assembled both sides | FR-4 TG170 | green mask | - | 5 bare, 2 assembled | `JLCPCB/fan_board/` (gerbers, BOM, CPL) | section 5 |
| M-C01 | r4 | Cartridge cap with chimney (1.0 x 30 deg lead-in on its top outer edge), 3 ears, 3 plug stops, cord groove, 3 keys, engraved marks and LOCK | JLCCNC | CNC turning and milling, four set-ups | aluminium 6061-T6 bar dia 155 x 40 (or plate) | black | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-C01_cap_r4.step`, `JLCCNC/P1_M-C01_cap_r4.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Engraving (3 lines, LOCK, arrow): single passes of a dia 0.5 cutter, 0.3 deep, before anodising; the cutter paths are in the STEP. Round r4 (drawing issue C, 30 Nov 2026): chimney top outer edge chamfer 1.0 along the axis x 30 deg to the axis; chimney bore dia 67.50 +0.10/0, turned in the same set-up as the chimney's outside dia 70.50 0/-0.05; body outer face under the flat dia 143.0 +-0.05 (R0.5 to the pad ledge). Thin ring, intended: the roof over the cartridge is 0.60 thick (between the flat z -20.4 and the roof z -21.0, r 68.55 to 69.2): please confirm you can turn it. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| M-C02 | r3 | Nozzle ring 2.0 mm, acetal, 12 ribs | JLCCNC | CNC turning and milling (plastic) | acetal copolymer POM-C | black (or natural) | as machined | 2 (1 used, 1 spare) | `JLCCNC/P1_M-C02_nozzle-ring_r3.step`, `JLCCNC/P1_M-C02_nozzle-ring_r3.pdf` | Material POM-C (acetal copolymer). Rib height above the lip crest 2.00 +-0.05 on all 12 ribs: please include it in an inspection report if you offer one. Thin section, intended: the lip's root is 1.13 mm thick (the nose tip thinner); the nose is the nozzle's exit edge: machine it as drawn, do not thicken it, confirm you can hold it. Untoleranced sizes ISO 2768-m. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| M-D02 | r4 | Seat ring: web 1.2, gland wall and outer wall (one closed band dia 304), 12 pockets, 12 bays with pads and stop webs between them, 12 holes dia 3.4 countersunk from below (no thread) | JLCCNC | CNC milling, two set-ups | aluminium 6061-T651 plate 340 x 340 x 12 | clear | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-D02_seat-ring_r4.step`, `JLCCNC/P1_M-D02_seat-ring_r4.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: clear. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). NO THREADS in this part (drawing issue C, R4_rim rev B). 12 x dia 3.4 +0.1/0 THRU on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05 of its true position, same set-up as the channel and the 12 bays; 12 x countersink 90 +-1 deg to dia 6.8 +0.1/0 from the underside, each concentric with its hole within 0.05 (pick the part up on the holes after turning it over). Channel faces dia 291.00 and dia 301.60, each +-0.05, concentric with the outside dia 304.00 within 0.05. 12 bays: floor (pad) 1.25 0/-0.10 above the web top, round end R2.65 centred 1.10 before each hole, TOP EDGES OF EACH BAY 0.5 x 45 +0.1/0; 12 stop webs 2.5 +-0.2, the bay face's top edge 0.7 x 45 +0.1/0 at its middle, running out to the bay's 0.5 at 80 deg either side. Deburr: break the pad steps and the hole mouths on the pads 0.1 to 0.2. This part and M-D05 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values with the parts); before shipping, M-D05 must drop into the channel with its 12 bosses and turn to the stop. Please add one anodised offcut about 40 x 40 from the same batch. Web 1.2 over dia 329: please confirm before machining. Underside flat within 0.3 when pressed down (ISO 10579-NR). Two walls 1.2 thick x 8.48 high with 12 pockets 5.3 wide between them (ends R2.65, cutter dia 5 or less): please confirm. The tops of both walls and of the 12 stop webs are ONE plane, 8.48 +-0.05 above the web. Band outside dia 304.00 +-0.05: it must be flush with the top ring M-D05. The 12 breather slots 3.0 x 0.3 across the outer wall's top are intended: please keep them (drawing issue C, round r4, 30 Nov 2026). **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| M-D05 | r4 | Rim top ring: bore dia 278.0, outside dia 304.00 flush with the seat ring's band, unbroken top face, 12 stadium bosses with blind M3-6H underneath | JLCCNC | CNC milling | aluminium 6061-T651 plate 320 x 320 x 10 | clear | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-D05_top-ring_r4.step`, `JLCCNC/P1_M-D05_top-ring_r4.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: clear. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). TOP FACE IS THE SEEN FACE: no holes, no marks, no witness of the blind holes below; even finish Ra 1.6 (drawing issue C, R4_rim rev B). 12 bosses underneath, slot shape 4.80 0/-0.05 x 7.00 +-0.10, round ends R2.40, 7.00 0/-0.10 high, on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05, ROOT RADIUS R0.5 +0.1/0 ALL ROUND, end chamfer 0.3 x 45. 12 x M3-6H blind at the centre of each boss: FULL THREAD 6.5 MIN; tap drill dia 2.5 118 deg, its full diameter 0.30 MAX past the plate's underside, or flat-bottomed dia 2.5 0.90 MAX; 0.85 MIN of solid metal under the top face; thread mill or bottoming tap, TAPER AND PLUG TAPS NOT ACCEPTABLE; lead-in 0.4 x 45; please confirm the method in the quote, and that the least wall of 0.80 round the thread (boss 4.75, thread major dia 3.10) is fine. This part and M-D02 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values). Rinse the blind holes after anodising; gauge the threads after anodising: an M3 x 8 flat-head screw runs in by hand until its head touches the boss end, at every boss. Outside dia 304.00 +-0.05: flush with the band of the seat ring M-D02; lower outer edge 0.3 x 45. Rough both faces before finishing either. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| M-F02 | r4 | Pilot sleeve (r4, turned): bore dia 72.60 +0.05/0, flange with a 0.8 rim, 3 notches | JLCCNC | CNC turning and milling (three notches) | aluminium 6061-T6 bar | black | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-F02_pilot-sleeve_r4.step`, `JLCCNC/P1_M-F02_pilot-sleeve_r4.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Bore dia 72.60 +0.05/0 Ra 1.6, dimensions after anodising, concentric with the flange within 0.05; walls 0.80 (skirt over the bore and the rim): please confirm you can hold them. Three notches 6.6 wide to r 38.0 with R1.0 inside corners. Two ordered. |
| M-FW03 | r3 | Hub cup: bore 1.50 H7, flange with 3 x M2 through | JLCCNC | CNC turning and milling | aluminium 6061-T6 bar dia 40 | black | Type II anodise, NO bead blasting; bore and threads masked | 2 (1 used, 1 spare) | `JLCCNC/P1_M-FW03_hub-cup_r3.step`, `JLCCNC/P1_M-FW03_hub-cup_r3.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Black so that no bright metal shows through the exhaust seam (drawing issue B, 29 Nov 2026). The recess dia 9 x 0.3 in the floor's top reaches the bore (no thin collar): the H7 length is the 0.9 of floor under it. Webs of 0.65 between the bore and the two dia 2.2 holes are intended (motor maker's screw spacing 5.0 and shaft 1.5). Mask the dia 1.50 H7 bore and the M2 threads. M2 tapping is required: if JLCCNC does not offer M2, do not order this part and tell the lead (an M2 nut does not fit under the flange: its flat meets the cup wall at r 15.0) [REVIEW R-6]. **Gate: Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.** |
| M-FW05 | r3 | Wheel clamp ring with 3 solid pins and 3 countersinks | JLCCNC | CNC milling | aluminium 6061-T6 plate 2 mm or bar | black | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-FW05_clamp-ring_r3.step`, `JLCCNC/P1_M-FW05_clamp-ring_r3.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Bore dia 28.4. The countersinks leave a 0.3 land to the outside edge: intended, please do not change (drawing issue B, 29 Nov 2026). |
| M-H01 | r4 | Hub (r4): flange with 3 solid twist-lock blocks (lugs 3.0 thick, ball ramps, detent flanks), sleeve with the M87.6 x 1.5 thread, 12 lock notches, well rim turned to dia 72.50 (pilot register) | JLCCNC | CNC turning and 3-axis milling (thread milled; dia 6 ball-nose for the R3.0 rounds) | aluminium 6061-T6 bar dia 120 x 17 | black | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-H01_hub_r4.step`, `JLCCNC/P1_M-H01_hub_r4.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). THE STEP FILE IS THE ORDER FILE (r4): every edge and round as modelled. Custom thread M87.6 x 1.5 external 6g, pitch diameter reduced by 0.10 before anodising (see drawing); please confirm you can thread-mill it. Fitted pair with M-H02: the nut must run on by hand over the full thread after anodising. Critical: three lugs 3.00 +-0.05 thick, their undersides 1.60 +-0.05 above the hub top (z 3.70); register dia 72.50 0/-0.05 concentric with the thread within 0.05; ball track r 46.3-48.9 Ra 0.8; detent flank 15 +-1 deg. The R3.0 rounds at the blocks' feet are what a dia 6 ball-nose leaves; all other inside corners R0.5 or more; lug flank edges R0.3. The six windows between the ribs have corner radius R1.5 (cutter dia 3 or less, 10.7 deep). The spring groove under the flange is turned from below with a face-grooving tool. Please confirm in the quote that you can hold the lug thickness and the register. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| M-H02 | r3 | Clamp nut: M87.6 x 1.5 internal, 3 L-slots, 3 lumps M3, 6 posts | JLCCNC | CNC turning, milling from below, keyseat cutter | aluminium 6061-T6 bar | black | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-H02_clamp-nut_r3.step`, `JLCCNC/P1_M-H02_clamp-nut_r3.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Custom thread M87.6 x 1.5 internal 6H plus 0.10 (see drawing). The three L-slots are modelled as the cutters leave them: entry legs with an R1.1 end mill from below, horizontal legs and the dip with a dia 6 x 1.6 keyseat cutter through the entry legs (cutter axis on r 33.60; the passes are in the drawing's table; slot ends are the cutter's own R3): please confirm, and do not square the ends. 3 x M3-6H in the lumps from below, to the depth drawn (drawing issue B, 29 Nov 2026). **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| M-K01 | r4 | Basket: cone with 116 slots, bead arcs, key notches, turned hook band on the rim (r4) | JLCCNC | CNC turning, slots milled from above | aluminium 6061-T6 | clear | Type II anodise, NO bead blasting | 2 (1 used, 1 spare) | `JLCCNC/P1_M-K01_basket_r4.step`, `JLCCNC/P1_M-K01_basket_r4.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: clear. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Round r4 (drawing issue C, 30 Nov 2026): a hook band on the rim's outside, dia 150.60 0/-0.1, 2.0 wide (z -25.2 to -27.2), turned in the same set-up as the rim; upper edge broken 0.1, lower edge 0.2. Nothing else changes. |
| M-S01 | r4 | Column sleeve (r4, flanged): barrel dia 5.00 0/-0.05 x 2.90, flange dia 6.6 x 0.80, bore 3.2, overall 3.70 +-0.03 | JLCCNC | CNC turning | stainless steel SUS304 (A2) | metal | none (as machined) | 6 (4 used, 2 spare) | `JLCCNC/P1_M-S01_column-sleeve_r4.step`, `JLCCNC/P1_M-S01_column-sleeve_r4.pdf` | Stainless steel SUS304, no finish (as machined, clean, deburred; no plating, no blasting). Untoleranced sizes ISO 2768-m; length +-0.05 as drawn. Plain bore, no thread. Barrel dia 5.00 0/-0.05, flange 0.80 +-0.03 thick, overall length 3.70 +-0.03, both ends square to the bore. Six ordered, four used. |
| M-S02 | r2 | Head-floor spacer dia 5.0 x 2.95, bore 3.2 | JLCCNC | CNC turning | stainless steel SUS304 (A2) | metal | none (as machined) | 6 (4 used, 2 spare) | `JLCCNC/P1_M-S02_floor-spacer_r2.step`, `JLCCNC/P1_M-S02_floor-spacer_r2.pdf` | Stainless steel SUS304, no finish (as machined, clean, deburred; no plating, no blasting). Untoleranced sizes ISO 2768-m; length +-0.05 as drawn. Plain bore, no thread. |
| M-T02 | r3 | Hat: motor pocket, 3 posts M3 blind, lead slot (one file, published motor height) | JLCCNC | CNC turning and milling | aluminium 6061-T6 bar dia 55 | black | Type II anodise, NO bead blasting; seat, post tops and threads masked | 2 (1 used, 1 spare) | `JLCCNC/P1_M-T02_hat_r3.step`, `JLCCNC/P1_M-T02_hat_r3.pdf` | Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: black. Coating 8 to 15 um. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). Mask before anodising: motor seat, post tops, all threads. 3 x M3-6H BLIND: tap drill 2.5 flat-bottomed 4.2 deep, full thread 3.7 deep; 0.9 of metal must stay under the hole (do not drill through the flange) (drawing issue B, 29 Nov 2026). **Gate: Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.** |
| M-C10 | r4 | Replacement filter cartridge frame: ring with flange, lip ribs, three webs and spokes, cup with floor grid, two hook tabs | JLC3DP | MJF | PA12 (PA12-HP or PA12S-HP) | natural grey, UNDYED (black accepted only if the form offers no natural) | as printed | 4 (3 cartridges + 1 to practise on) | `JLC3DP/P1_M-C10_cartridge-frame_r4.step` | MJF PA12, natural grey, NOT dyed (it is near food; brief 10.29 item 10); standard finish as printed (no polishing, no painting, no coating). Keep every slot and opening open as modelled (cup floor grid, notches, the 0.9 lip groove); do not add drain holes. Tolerance +-0.3 as standard (round r4, R4_cartridge.md rev B, 30 Nov 2026). Quantity 4: three cartridges and one to practise on. |
| M-C11 | r4 | Cartridge top grid dia 64.0 x 1.2: rings, hub, three bars, three tabs (bonded on the cup when the cartridge is made) | JLC3DP | MJF | PA12 (PA12-HP or PA12S-HP) | natural grey, UNDYED | as printed | 4 (3 cartridges + 1 to practise on) | `JLC3DP/P1_M-C11_cartridge-top-grid_r4.step` | MJF PA12, natural grey, NOT dyed; as printed. Small flat part 64 x 64 x 1.2: keep it flat (lay it flat in the build). Order together with M-C10 (round r4, 30 Nov 2026). |
| M-F04 | r4 | Plunger plugs (r4, new): pin dia 3.4 with 3 crush ribs to dia 4.2, head dia 5.2 x 1.0 | JLC3DP | MJF | PA12 | black | as printed | 6 (3 used, 3 spare) | `JLC3DP/P1_M-F04_plunger-plugs_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Small parts (six pieces): the three ribs on each pin are intended. |
| M-F05 | r4 | Screw caps (r4, new): disc dia 6.6 x 1.0 with three crush ribs to dia 7.4 and a chamfer groove for a knife tip; they close the four column screw pockets under the lower drum's deck (brief 10.37 item 10, 10.42 item 2) | JLC3DP | MJF | PA12 | black | as printed | 8 (4 used, 4 spare) | `JLC3DP/P1_M-F05_screw-caps_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Small parts (eight pieces, one file holds one cap): the three ribs on the rim are intended (press fit): please do not remove or sand them. The flat face is the seen face (under the deck): no support marks on it. |
| M-FW01 | r4 | Lower drum (r4): skirt, deck, bellmouth, ring beam, 3 claws (feet 3.0, stop blocks, thick walls), 3 plunger bosses, 3 catches, guard recess, 4 column stubs with ribbed barrel holes | JLC3DP | MJF | PA12 | black | as printed | 2 (1 used, 1 spare) | `JLC3DP/P1_M-FW01_lower-drum_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. The three foot top faces (inside the skirt, under the claws) are functional: no support marks, no filler, please keep them flat. Holes dia 3.5 and dia 5.6 and the pockets dia 7.0 free of powder; the small ribs inside the dia 5.6 holes are intended (crush ribs): please do not remove or sand them. |
| M-FW02 | r3 | Fan wheel: 11 backward-curved blades with shroud | JLC3DP | MJF | PA12 | black | as printed (printed on its back plate) | 2 (1 used, 1 spare) | `JLC3DP/P1_M-FW02_wheel_r3.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Print standing on its back plate. Thin blades 1.2: please do not remove or thicken. **Gate: Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.** |
| M-G01 | r4 | Head base (hidden but for its foot): foot dia 80 x 2.0 with a 0.5 capillary groove, rim wall, four keys with coned undersides, four small crush lands behind the keys, the latch bolt's guide with its printed spring tongue, four posts with M2 insert holes, pack ribs and stops, the USB-C port's closed shroud | JLC3DP | MJF | PA12 | black | as printed | 2 (1 used, 1 spare: brief 10.35 item 7) | `JLC3DP/P1_M-G01_head-base_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. The spring tongue (1.2 x 8 x 20) stands 0.6 from the guide block ON PURPOSE: please keep that slit open (no fused powder). The band over the USB-C socket is 0.75 thick (ruled, brief 10.31 item 9); the posts leave 0.82 of nylon beside their insert holes: please confirm you can print both. The four small lands (1.0 x 0.40) on the inner wall behind the keys press on the cap ON PURPOSE: please print them as drawn. Round r4 (R4_head rev B with the corrections of 30 Nov and 1 Dec 2026). |
| M-G02 | r4 | Head cap: the whole visible head: top plate with the button's conical hole, 45 deg chamfer with three window slots, side wall with an even ring of raised grip ribs (0.40 proud x 0.80 wide, every 3 deg; brief 10.48 item 4), four pads with coned helical pockets, the latch pad with the bolt's slot and the dia 2.0 release pinhole, USB-C opening with strap notch and anchor recess | JLC3DP | MJF | PA12 | black | as printed | 2 (1 used, 1 spare) | `JLC3DP/P1_M-G02_head-cap_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. The skin outside the four pockets and the bolt's slot is 0.8 thick ON PURPOSE (brief 10.31 item 1): please confirm you can print it. Keep the three window slots and the dia 2.0 pinhole open and the 113 grip ribs whole (0.40 mm proud, 0.80 wide: please confirm they come out crisp, not faint). The top face, the chamfer and the side wall are the product's face: please do not make them the down-skin. Round r4 (30 Nov 2026). **Gate: Order only after the phone-torch bench test with the home-printed light tray and window segments has passed (brief 10.31 item 8; docs/r4/R4_head_light_port.md A6).** |
| M-G07 | r4 | USB-C cover: a soft plug for the port, flush with the head's side, tethered by a strap to a flange behind the cap's wall | JLC3DP | FDM TPU 95A (or print at home, below) | TPU 95A flexible filament | black | as printed | 3 (1 used, 2 spare) | `JLC3DP/P1_M-G07_usb-cover_r4.step` | FDM TPU 95A, black. Print as the file lies (closed shape, the face that shows outward on the side away from the bed); no supports. Strap 0.6, flange 0.45 ON PURPOSE: please do not thicken them. |
| M-G09 | r4 | Latch bolt 5.0 wide x 9.5 high x 6.0 long with a stop lug under its inner end and a chamfered tip (the cap's hard stop) | JLC3DP | MJF | PA12 | black | as printed | 2 (1 used, 1 spare) | `JLC3DP/P1_M-G09_latch-bolt_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Small part (0.3 g): please keep its chamfers and the lug. |
| M-T01 | r4 | Drum top (r4) with the neck, a clean collar ring with two lobes (4 holes for M3 heat-set inserts), 4 round columns with insert holes, pilasters; engraved LOCK, arrow and index triangle | JLC3DP | MJF | PA12 | black | as printed | 2 (1 used, 1 spare) | `JLC3DP/P1_M-T01_drum-top_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Eight blind holes dia 4.0 x 5.0 (four in the column ends, four from the collar's top) for heat-set inserts: free of powder, please do not ream. LOCK, the arrow and the small triangle are engraved 0.4-0.45 deep: please keep them. |
| M-X02a | r2 | Pleating press, female comb (assembly aid) | JLC3DP | MJF | PA12 | black | as printed | 1 (1 used, 0 spare) | `JLC3DP/P1_M-X02a_press-female_r2.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. |
| M-X02b | r2 | Pleating press, male comb (assembly aid) | JLC3DP | MJF | PA12 | black | as printed | 1 (1 used, 0 spare) | `JLC3DP/P1_M-X02b_press-male_r2.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. |
| M-X02c | r4 | Pleating press, holding comb for the cartridge frame M-C10 (r4: ring on the flange, cut-outs round the two tabs, two stencil slots) (assembly aid) | JLC3DP | MJF | PA12 | black | as printed | 1 (1 used, 0 spare) | `JLC3DP/P1_M-X02c_press-holding-comb_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. |
| M-X10 | r4 | Practice block (r4, new): 20 x 15 x 10 with 2 M3 and 2 M2 insert holes and a plunger hole | JLC3DP | MJF | PA12 | black | as printed | 2 (practice blocks: both are used up in practice) | `JLC3DP/P1_M-X10_practice-block_r4.step` | MJF PA12 (PA12-HP or PA12S-HP), colour black (dyed), standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Print with the drum parts; holes free of powder. |
| M-F01 | r2 | Inlet guard dia 73.3 x 0.5 with 511 holes dia 2.4 | JLCCNC sheet | laser cut | stainless 304, 0.5 mm | metal | deburred | 3 (1 used, 2 spare) | `sheet_metal/P1_M-F01_inlet-guard_r2.dxf`, `sheet_metal/P1_M-F01_inlet-guard_r2.pdf`, `sheet_metal/P1_M-F01_inlet-guard_r2.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-G05 | r4 | Spreader plate: a strip 34.8 wide of a dia 72.4 disc, 0.5 thick, cut back to x -30.5 at the latch bolt's guide, with two end-stop notches | JLCCNC sheet | laser cut | aluminium 5052, 0.5 mm | bright | deburred | 2 (1 used, 1 spare) | `sheet_metal/P1_M-G05_spreader-plate_r4.dxf`, `sheet_metal/P1_M-G05_spreader-plate_r4.pdf`, `sheet_metal/P1_M-G05_spreader-plate_r4.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. Drawing issue C (round r4, 30 Nov 2026). |
| M-X03A | r2 | Template A (pan silicone S1) (assembly aid) | JLCCNC sheet | laser cut | aluminium 5052, 1.5 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X03A_template-A_r2.dxf`, `sheet_metal/P1_M-X03A_template-A_r2.pdf`, `sheet_metal/P1_M-X03A_template-A_r2.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-X03B | r2 | Template B (seat gasket S2 and its shim ring) (assembly aid) | JLCCNC sheet | laser cut | aluminium 5052, 1.5 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X03B_template-B_r2.dxf`, `sheet_metal/P1_M-X03B_template-B_r2.pdf`, `sheet_metal/P1_M-X03B_template-B_r2.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-X03C | r3 | Template C (hub gasket G1), a plain ring without pin holes (assembly aid) | JLCCNC sheet | laser cut | aluminium 5052, 1.5 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X03C_template-C_r3.dxf`, `sheet_metal/P1_M-X03C_template-C_r3.pdf`, `sheet_metal/P1_M-X03C_template-C_r3.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-X03D | r2 | Template D (nut gasket G2) (assembly aid) | JLCCNC sheet | laser cut | aluminium 5052, 1.5 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X03D_template-D_r2.dxf`, `sheet_metal/P1_M-X03D_template-D_r2.pdf`, `sheet_metal/P1_M-X03D_template-D_r2.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-X03E | r2 | Template E (mesh sleeve development) (assembly aid) | JLCCNC sheet | laser cut | aluminium 5052, 1.5 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X03E_template-E_r2.dxf`, `sheet_metal/P1_M-X03E_template-E_r2.pdf`, `sheet_metal/P1_M-X03E_template-E_r2.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-X06a | r4 | Hub spanner (assembly aid) | JLCCNC sheet | laser cut | stainless 304, 2.0 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X06a_hub-spanner_r4.dxf`, `sheet_metal/P1_M-X06a_hub-spanner_r4.pdf`, `sheet_metal/P1_M-X06a_hub-spanner_r4.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| M-X06b | r2 | Nut key (one bend 50 deg) (assembly aid) | JLCCNC sheet | laser cut, one bend | stainless 304, 2.0 mm | metal | deburred | 1 (1 used, 0 spare) | `sheet_metal/P1_M-X06b_nut-key_r2.dxf`, `sheet_metal/P1_M-X06b_nut-key_r2.pdf`, `sheet_metal/P1_M-X06b_nut-key_r2.step` | Laser cut to +-0.1, deburr all edges. Flat part, no countersinks, no bends, except M-X06b: one bend of 50 deg at the disc's edge, inside radius 2.0 (please bend it: the assembly needs no vice). Material and thickness as listed. |
| M-G03 | r4 | Button: sealed black TPU insert, face dia 12 (0.5 under the head's top), flexing ring 0.45, skirt with a retaining bead that snaps under the cap's hole | home print | FDM TPU 95A | TPU 95A flexible filament | black | as printed, the seen face smooth | 3 (one of each pad length, R4_head 5) | `home_print/P1_M-G03_button_r4.step` | Flexible TPU 95A, black, matt. The ring is 0.45 thick and the bead 0.4 proud ON PURPOSE: please do not thicken them. |
| M-G06 | r4 | Light tray: white PETG on the head board: hoop, chamber walls, a baffle before each of the 18 LEDs, a perforated floor sheet 0.4 with 112 pads that stop the cap's plate, four countersunk lugs | home print | FDM, any 0.4 nozzle printer | PETG, white, opaque | white | as printed (floor sheet on the bed, no supports) | 1 (+1 spare) | `home_print/P1_M-G06_light-tray_r4.step` | Home print; see the printing notes below. |
| M-G08 | r4 | Three identical window segments: white PETG bars that form the lit 45 deg chamfer in the cap's three slots, with crush ribs on their ends | home print | FDM, any 0.4 nozzle printer | PETG, white, opaque | white | as printed | 6 (3 used, 3 spare) | `home_print/P1_M-G08_window-segments_r4.step` | Home print; see the printing notes below. |
| M-X01 | r4 | Filter-disc cutting guide (assembly aid): disc dia 134 x 3, three notches 9 x 3 with arc bottoms, two sight grooves | home print | FDM, any 0.4 nozzle printer | PLA or PETG | any | as printed | 1 (1 used, 0 spare) | `home_print/P1_M-X01_disc-guide_r4.step` | Not ordered: print it at home, flat on the bed, grooves up; 0.2 layers, 3 walls, 20 % infill (est.). Round r4: replaces the r3 laser-cut aluminium guide dia 138. |
| M-X08 | r4 | Lip template (assembly aid): ring 134.0 / 140.5 x 3 for cutting the lip seal G11 | home print | FDM, any 0.4 nozzle printer | PLA or PETG | any | as printed | 1 (1 used, 0 spare) | `home_print/P1_M-X08_lip-template_r4.step` | Not ordered: print it at home, flat; 0.2 layers, 3 walls (est.). The knife runs round both edges on the 0.8 silicone sheet. |
| M-X09 | r4 | Potting stand (assembly aid): tube r 67.3 to 68.3, 32 tall, on a base dia 160: carries the frame by its ring while the pack is potted | home print | FDM, any 0.4 nozzle printer | PLA or PETG | any | as printed | 1 (1 used, 0 spare) | `home_print/P1_M-X09_potting-stand_r4.step` | Not ordered: print it at home, base on the bed; 0.2 layers, 3 walls, 15 % infill (est.). |
<!-- END parts table -->

## 2. Printed parts (JLC3DP)

1. jlc3dp.com, 3D printing quote; upload the STEP files from `JLC3DP/`.
2. Every part except M-G07: technology **MJF**; material **PA12-HP** (or PA12S-HP, offered in black [R1 1.2, web]); colour
   **black** (dyed) [unconfirmed]; finish standard, as printed; quantity from the table. **Exception: the cartridge frame M-C10
   and its grid M-C11 in natural (undyed) grey**, not dyed: they sit in the air path over the food (brief 10.29 item 10).
3. **M-G07 USB-C cover:** technology **FDM**, **TPU 95A** black, quantity 3 (or print it at home). The button M-G03 is a home
   print (folder `home_print/`) unless JLC3DP offers a flexible material.
4. Paste each part's remarks into the remarks field [unconfirmed that the field exists; if not, send them by message after
   ordering]. Small parts (plugs M-F04, caps M-F05, bolt M-G09): one file holds one piece; set the quantity.
5. The wheel M-FW02 waits for gate M. The head cap M-G02 waits for gate L. Everything waits for gate P.

## 3. Machined parts (JLCCNC)

1. jlccnc.com, CNC machining quote; upload each part's STEP from `JLCCNC/` and its drawing PDF as the 2D drawing [R9: a 2D
   drawing is required for threads and tolerances; **the upload button was not seen: unconfirmed**]. The drawings carry the
   r4 title block (release r4, drawing issue C for the changed parts).
2. Material: aluminium 6061 (all metal parts except M-S01, M-S02), stainless SUS304 (M-S01, M-S02), POM (M-C02) [R9 1]. Write
   "POM-C (acetal copolymer)" in the remarks.
3. Threads: tick the threads option for every part whose drawing lists a thread: M-D05 (12 blind M3), M-H01 and M-H02 (M87.6 x
   1.5), M-H02 (3 x M3), M-T02 (3 x M3), M-FW03 (M2). **M-D02 has no threads in r4.**
4. Finish: anodising Type II, colour from the table. **Anodising adds bead blasting by default (mesh 120): the remarks say NO
   bead blasting** [R9 0.2]. M-S01, M-S02, M-C02: no finish.
5. Tolerance: untoleranced = ISO 2768-m; the tight ones are on the drawings and in the remarks.
6. Paste the remarks, and send the questions above.

## 4. Sheet parts (JLCCNC sheet metal)

1. jlccnc.com, sheet metal quote; upload the DXF from `sheet_metal/` (the STEP is there if the form asks for 3D).
2. Material and thickness from the table: aluminium 5052 0.5 mm (M-G05), 1.5 mm (templates M-X03A to E); stainless 304 0.5 mm
   (M-F01), 2.0 mm (M-X06a, M-X06b). That 1.5 and 2.0 are offered steps is **unconfirmed** [R1 8 item 14].
3. Laser cut, +-0.1; deburring [unconfirmed option: write it in the remarks]. M-X06b nut key has one 50 deg bend: ask JLCCNC to
   bend it (you have no vice).
4. Paste the remarks.

## 5. Boards (JLCPCB): the checklist of `SIMPLIFIED_BUILD.md` section 6

**Before you pay (each one stops the order if it fails):**
1. Beep the six-wire cable Molex 0151340601 with the meter, cavity 1 to cavity 1 ... 6 to 6. If 1 beeps to 6 it is the reversed kind: re-pin plug B with a needle (`SIMPLIFIED_BUILD.md` section 5). The boards stay as they are.
2. Open every LCSC number of the two parts lists you upload (head board `P1_M-E01_head-board_bom_jlc_r4.csv`, fan board `P1_M-E02_fan-board_bom_jlc.csv`) on jlcpcb.com/parts. The part shown must match the MPN in `*_bom_full.csv` and be **in stock today**. None is confirmed from here.
3. Datasheet checks (open the maker's PDF, read one table each):
   - F3/D3: fan C24 (Murata GRM155R70J105KA12D) gives at least 0.7 uF at 3.3 V. If not: change its LCSC number in `pcb/fan_board/make_schematic.py` to a 1 uF 0402 X7R 10 V part and re-run the release (only the parts list changes).
   - **F4/D4: e-fuse TPS259621 with pin 8 (OVCSEL) open must not clamp below 9.5 V. If it does, stop.**
   - D1, D1b, D1c: driver pins, settings, exact variant MCF8316A1VRGFR. D2: driver logic pins when unpowered. D6: step-up converter. D7: charger tables.
   - **D8: transistor pinouts. If this fails, stop.**
   - D12: ESP32-C3-MINI-1-H4X (the 105 C version). D13: LED driver ports at power-up.
   - F5, D9, D10, D11 no longer apply.
   - Head board LEDs (round r4): the forward-voltage headroom check of `pcb/head_board/R4_PARTS_LIST_CHANGE.md` section 7 item 4 (UNCONFIRMED; if it fails, the firmware runs the 5 s boost lower: no part change).
4. Head board (round r4): **white solder mask** (black print) chosen on the order form, and the **r4 parts list** uploaded (form step 4 below).

**On the form, head board M-E01** (`JLCPCB/head_board/`):
1. Upload `P1_M-E01_head-board_gerbers.zip`.
2. Layers 4; thickness 1.0 mm; material FR-4 TG155 [unconfirmed option]; surface ENIG; **solder mask white, silkscreen black** (round r4, brief 10.31 item 7; if JLC's review cannot hold the thin white mask strips between fine-pitch pads, accept its default openings); vias tented; default stack-up; outer copper 1 oz; Remove mark; Confirm production file: Yes; PCB quantity 5.
3. PCB Assembly on: **Standard** (Economic places one side only; these boards have parts on both sides [R1 4, web]); **both sides**; assembly quantity 2 (JLC's minimum [R1 4, web]); tooling holes added by JLC; Confirm parts placement: Yes.
4. BOM: **`P1_M-E01_head-board_bom_jlc_r4.csv`** (round r4: all 18 LEDs white, 121 parts, 38 lines; record and checks in `pcb/head_board/R4_PARTS_LIST_CHANGE.md` and `R4_PARTS_LIST_CHECK.md`). CPL: `P1_M-E01_head-board_cpl_jlc.csv` (121 rows), the same for both lists. The released `P1_M-E01_head-board_bom_jlc.csv` (41 lines, 12 white, 3 amber, 3 red LEDs) is the alternative: upload one list, never both. After matching, the parts page must show 18 x C2290 and 18 x C23140, and no C72038, C2286 or C27592.

**On the form, fan board M-E02** (`JLCPCB/fan_board/`): the same, with `P1_M-E02_fan-board_*`, thickness 1.0 mm, **FR-4 TG170** or the highest offered [unconfirmed option], ENIG, solder mask green (JLC's default; the white mask is for the head board only), vias tented, PCB quantity 5, Standard, both sides, quantity 2. BOM 59 parts, 33 lines (SIMPLIFIED_BUILD.md says 32); CPL 59 rows.

**Placement preview (do not skip):** look above all at fan U1 MCF8316A (pin-1 dot at the lower right), head U1 (module outline and antenna end as drawn), every LED's cathode, the gate pin of Q1 to Q13, the mouths of J4 and J5 on both boards. **No part may sit on the pads of parts left out** (head U6, U7, BZ1, D21, Q9, J1; fan U5, U6). A turned part: set its `JLC_Rotation` field and re-run the release; never edit the CSV.

Fees seen in R1 (re-check): Standard two-sided set-up about USD 51; about USD 3 per extended part (16 + 16 extended parts, so about USD 96) [web, may have changed]. Keep the uploaded files, `pcb/*/reports/fab_report.md` and `SIMPLIFIED_BUILD.md` with the order confirmation.

**On arrival:** count 2 assembled + 3 bare of each; by eye, no part on the bare pads listed above; LEDs and U1 as in the preview; nothing cracked. Do not power the boards before the firmware exists (see `VERIFICATION.md`).

## 6. When the parts arrive (eye, ruler, and trying parts together by hand)

General: count the pieces; anodised parts satin, **not grey and blasted**; nothing bent or cracked; threads clean. Then per part:

<!-- BEGIN arrival (written by cad/p1/review/sync_order_tree.py) -->
**Machined (JLCCNC)**

- **M-C01 cap** (r4): Look: three ears and three keys present; three engraved lines, and beside the line at 180 deg the word LOCK with an arrow, on the flat ring outside where the nut's lip will be. Fill the lines, the word and the arrow with a white paint marker or nail varnish and wipe the face: black on black they hardly show through the glass. Ruler: skirt about 146 across. Look (r4): a narrow bright-edged bevel all round the chimney's top outer edge (the drum's pilot sleeve finds it). Try: the chimney slides into the hub's well; in the bare nut the ears drop into the detent and the three lines meet the nut's three notches.
- **M-C02 nozzle-ring** (r3): Look: 12 ribs all the same, lip edge unbroken all round; read the inspection report's rib heights (2.00 +-0.05). Try: it snaps over the cap's land and turns freely.
- **M-D02 seat-ring** (r4): Look: bright satin anodise, not grey-blasted; web not bent or dished. The band is closed all round on the outside: no posts, no openings, only 12 small breather slots (3 mm wide) at its top edge. Root to the brim rounded, brim edge rounded. Ruler: outside about 329 across; the band about 304 across and 8.5 high above the brim. Try (dry fit, R4_rim 6.1 checks 4 to 8): top ring M-D05 face down on a towel, lower this ring onto it walls down, turn it clockwise until it stops; fit the twelve flat-head screws 92125A128 by hand: each runs in freely and ends in the middle of its countersink; a strip of printer paper does not enter the joint line; the long edge of a bank card laid over each head does not rock and shows no light.
- **M-D05 top-ring** (r4): Look: flat, no blasting; the top face has no hole, no mark, no dimple over the twelve bosses; a small even chamfer on the lower outer edge. Ruler: bore about 278, outside about 304; bosses about 7 high. Try: one rim screw 92125A128 (only this flat-head screw) runs by hand into each of the twelve bosses until its head touches the boss end; a gap under the head means a short thread: the part goes back. A stiff screw: run it in and out twice with a trace of grease BP-51; never force it. On the seat ring M-D02 its outside is level with the band's all round (fingernail across the joint).
- **M-F02 pilot-sleeve** (r4): Look: a thin black ring with a flange, a low rim on the flange and three notches; bore smooth. Ruler: about 79 across the flange. Try: it slides over the hub's turned well rim with no shake you can feel.
- **M-FW03 hub-cup** (r3): Look: bore clean and round; six vents open. Try: it slides onto the motor's shaft stub and sits flat on the bell face.
- **M-FW05 clamp-ring** (r3): Look: three pins under the ring, three countersinks on top; flat on the table. Try: the pins drop into the wheel's notches.
- **M-H01 hub** (r4): Look: black anodise, thread clean and unbruised, 12 notches deburred; three solid blocks (one wider: the key at 90 deg), each with a lug, a sloping ramp and a small detent flank on its top; rounded feet; no burr on the lugs' edges. Ruler: lugs about 3 thick, about 117 across the lug ends. Try: the nut M-H02 runs on by hand over the whole thread; the pilot sleeve M-F02 slides over the turned well rim with no shake you can feel.
- **M-H02 clamp-nut** (r3): Look: three L-slots open and deburred; six posts straight; three sight notches on the lip. Try: runs onto the hub by hand; the M3 x 6 set screw runs into each lump by hand.
- **M-K01 basket** (r4): Look: 116 slots all open and even; three bead arcs; three key notches; a narrow raised band round the outside of the rim, 3 mm under its top. Ruler: about 149 across (151 over the band). Try: a fingernail catches under the band's upper edge.
- **M-S01 column-sleeve** (r4): Look: a short flanged tube, ends square and free of burrs; six pieces the same. Ruler: about 3.7 long, about 5 across the barrel. Try: an M3 screw passes through the bore; pressed into the lower drum's column hole it is held by the three ribs (it does not drop out).
- **M-S02 floor-spacer** (r2): Look: ends flat and free of burrs; six pieces the same. Ruler: about 3 long, about 5 across. Try: it drops into a head-floor boss and sits just below the boss top (run a fingernail across: you feel the boss edge, not the spacer).
- **M-T02 hat** (r3): Look: three posts with clean threads; motor seat bare (masked); lead slot open. Try: the motor sits in the pocket and the four M2 x 4 screws draw it up; an M3 x 5 runs into each post by hand.

**Printed (JLC3DP)**

- **M-C10 cartridge-frame** (r4): Look: one piece; three spokes and the cup whole; the two hook tabs whole, their edges rounded; the lip groove open all round. Try: it lies on the basket's ledge inside the basket without touching the wall; the cup enters the cap's chimney from below.
- **M-C11 cartridge-top-grid** (r4): Look: flat (lies on the table without rocking); three tabs whole. Try: it drops into the top of M-C10's cup with its tabs in the three notches.
- **M-F04 plunger-plugs** (r4): Look: six small black plugs, each a disc with a short ribbed pin. Try: one presses into a plunger hole of the lower drum and needs a pick to come out.
- **M-F05 screw-caps** (r4): Look: eight small black discs, each with three thin ribs on its rim and a small groove at its edge. Try (after the column screws are in): one presses into a column pocket of the lower drum with a thumb, sits flush with the deck's underside (a fingernail across it feels no step) and does not fall out when the drum is turned over; a knife tip in the groove lifts it out.
- **M-FW01 lower-drum** (r4): Look: three claws inside the skirt, each with a flat foot, a solid stop block and a thick wall; three plunger bosses with their holes open; three small catches near the centre; four column holes with three thin ribs each; the lower seam lip rounded and unbroken all round. Ruler: about 123 across. Try: a column sleeve M-S01 pressed into each hole is held by the ribs.
- **M-FW02 wheel** (r3): Look: 11 blades all whole; shroud lip round and unbroken; six notches in the hub ring. Ruler: about 80 across.
- **M-G01 head-base** (r4): Look: one piece; the spring tongue moves when pushed with a toothpick and springs back; four posts with clean holes; four keys whole; the foot's groove even all round; the USB-C window clean, no fringe at its top edge; four small lands on the stepped inner wall, one after each key. Ruler: about 80 across the foot. Try: the latch bolt M-G09 drops into its guide from above and slides freely; pushed in with a finger, it springs back out to its stop.
- **M-G02 head-cap** (r4): Look: one piece; three window slots open (light through each); the dia 2.0 pinhole in the side wall open (a paper clip passes); the four pockets inside the wall whole, none broken through to the outside; the grip ribs even all round, none broken, a plain disc round the pinhole; no button lips under the top (deleted). Ruler: about 80.8 across the ribs. Try (with the base, bolt, board and tray fitted): the cap drops on in one position only and turns 12 deg counter-clockwise, tightens in the last 2 deg (the crush lands) and the bolt clicks into its slot; locked, it does not rock sideways; the 1.3 mm hex key pushed into the pinhole lets it turn back.
- **M-G07 usb-cover** (r4): Look: stopper, tongue, strap and flange in one piece; the small scallop at the stopper's top edge. Try: pushed into the head's USB-C opening with a thumb it goes in flush and stays; a fingernail in the scallop pulls it out; it hangs below the port on its strap and a USB-C cable goes into the socket.
- **M-G09 latch-bolt** (r4): Look: a small block with a step under one end and a chamfer on the other. Try: it slides in the base's guide without play you can feel and without sticking (sand its two long sides on fine paper laid flat if it sticks).
- **M-T01 drum-top** (r4): Look: top skin smooth and unbroken; LOCK and the arrow engraved, reading the right way from the side opposite the USB port; a small triangle near the edge; the collar a clean ring with two smooth lobes; four round columns underneath, each with a clean hole in its end; three crush ribs in the opening. Try: a heat-set insert 94459A130 sits loosely on each of the eight holes before it is set (it must not drop in). If the paint marker is to hand, fill LOCK and the arrow and wipe the face.
- **M-X02a press-female** (r2): Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table).
- **M-X02b press-male** (r2): Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table).
- **M-X02c press-holding-comb** (r4): Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table).
- **M-X10 practice-block** (r4): Look: a small block with four blind holes on top and one through hole. Try: first M3 and M2 heat-set inserts set with the soldering iron; one ball plunger screwed into the through hole with a flat screwdriver.

**Sheet (JLCCNC)**

- **M-F01 inlet-guard** (r2): Look: every hole cut through, no slag; flat on the table. Ruler: about 73 across.
- **M-G05 spreader-plate** (r4): Look: flat; the notches clean, corners rounded; one end cut straight across where the bolt's guide stands. Try: it drops between the head base's pocket ribs, the notches round the end stops, the straight end clear of the bolt's guide.
- **M-X03A template-A** (r2): Look: edges deburred, flat, holes cut through. Ruler: the overall size matches the drawing's outline within about 1 mm.
- **M-X03B template-B** (r2): Look: edges deburred, flat, holes cut through. Ruler: the overall size matches the drawing's outline within about 1 mm.
- **M-X03C template-C** (r3): Look: edges deburred, flat. Ruler: the overall size matches the drawing's outline within about 1 mm.
- **M-X03D template-D** (r2): Look: edges deburred, flat, holes cut through. Ruler: the overall size matches the drawing's outline within about 1 mm.
- **M-X03E template-E** (r2): Look: edges deburred, flat, holes cut through. Ruler: the overall size matches the drawing's outline within about 1 mm.
- **M-X06a hub-spanner** (r4): Look: edges deburred, flat, holes cut through. Ruler: the overall size matches the drawing's outline within about 1 mm.
- **M-X06b nut-key** (r2): Look: edges deburred, flat, holes cut through. Ruler: the overall size matches the drawing's outline within about 1 mm.

**Home prints**

- **M-G03 button** (r4): Look: the face flat and smooth; the bead even all round under the rim. Try: pressed into the cap's hole from above it snaps in and sits 0.5 under the top (a ruler across the top does not touch it); it takes a deliberate pull with a fingernail to come out (est. 3 to 8 N); pressed, it clicks once.
- **M-G06 light-tray** (r4): Look: one piece; every window in the floor sheet open; 112 small pads standing; the baffles whole. Try: it lies flat on the head board with nothing of the board touching it; the four M2 flat-head screws sit flush in its lugs.
- **M-G08 window-segments** (r4): Look: three bars, each with two small ribs at each end. Try: each presses into a slot of the cap from inside, sits 0.1 under the chamfer's face and stays when the cap is turned over.
- **M-X01 disc-guide** (r4): Ruler: 134 across; three notches 9 wide.
- **M-X08 lip-template** (r4): Ruler: 140.5 outside, 134 inside.
- **M-X09 potting-stand** (r4): Try: the frame M-C10 stands on the tube upside down on its ring's top face; the cup and spokes are free inside.
<!-- END arrival -->

**Glass dome:** follow the on-arrival list in `glass_dome/P1_glass_dome_RFQ.md`.
**Bought parts:** the last column of `PURCHASE_LIST.md`.
