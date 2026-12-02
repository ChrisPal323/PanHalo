# P1 order guide (release r4, 1 December 2026; made parts from PCBWay)

This page tells you what to order where, in which order, and what to check before you pay. Everything you upload is in
`proto/order/`, one folder per supplier and service; every made part has its order sheet beside its files (`*_order-sheet.md`)
with the same text as its row below. The bought parts are in `PURCHASE_LIST.md`. The checks before paying are in
`../VERIFICATION.md`.

**The made parts are ordered from PCBWay** (your instruction of 1 December 2026; brief 10.50). They were written for JLC
before. **Only the supplier changed: no part, size, material, process, tolerance or file changed.** For each part this guide
names PCBWay's service, process, material, colour and finish in the words PCBWay's own pages use. Those words were **read in
search results; PCBWay's pages and order form could not be opened from the design machine**, so each word is UNCONFIRMED
until you see it on the form (`../VERIFICATION.md`, "PCBWay: check before you pay"). The research, with every source address,
is `../research/R14_pcbway.md`. No PCBWay price was seen: PCBWay prices by upload (an online figure first, then the official
quote after its engineer has reviewed the files).

(est.) = estimate. UNCONFIRMED = nobody has confirmed it.

**Nothing of r4 has been built.** Every number here comes from the model and its checks (`../docs/r4/RELEASE_r4.md`), not
from parts in hand. That is why the gates below exist: each one tests the cheapest thing first, before the expensive order.

## What is in the tree

<!-- BEGIN tree (written by cad/p1/review/sync_order_tree.py) -->
| Folder | What | Files |
|---|---|---|
| `JLCPCB/head_board/` | Gerber archive, parts lists (**r4 list `_bom_jlc_r4.csv` to upload**, all 18 LEDs white; the released `_bom_jlc.csv` with amber and red is the alternative), placement file (CPL), full parts list | 5 |
| `JLCPCB/fan_board/` | the same for the fan board | 4 |
| `JLCPCB/SIMPLIFIED_BUILD.md` | what is placed, what plugs where, the board checklist | 1 |
| `PCBWay_PCB/` | the boards' PCBWay option (written by the board job; how to order: `../pcb/PCBWAY_ORDER.md`); the JLCPCB files above stay the checked alternative: you choose | 2 |
| `PCBWay_CNC/` | 13 machined parts: STEP + drawing PDF + order sheet each | 39 |
| `PCBWay_3D_printing/` | 18 printed parts: STEP + order sheet each | 36 |
| `PCBWay_sheet_metal/` | 9 laser-cut parts: DXF + drawing PDF + STEP + order sheet each | 36 |
| `home_print/` | 3 parts you print at home: STEP + order sheet (settings) each | 6 |
| `glass_dome/` | the dome M-D01: drawing, DXF, quote request (released, unchanged) | 4 |
| `PURCHASE_LIST.md`, `purchase_list.csv` | the bought parts (written together by `make_purchase_list.py`) | - |

Counted against `cad/p1/PART_LIST.md` by `cad/p1/review/sync_order_tree.py`: 43 made parts and assembly aids in the four folders, plus the glass dome and the two boards. Changed or new in r4 (27 part numbers, upload their `_r4` files): M-C01, M-C10, M-C11, M-D02, M-D05, M-F02, M-F04, M-F05, M-FW01, M-G01, M-G02, M-G03, M-G05, M-G06, M-G07, M-G08, M-G09, M-H01, M-K01, M-S01, M-T01, M-X01, M-X02c, M-X06a, M-X08, M-X09, M-X10. Deleted in r4 and gone from the tree: the filter frame M-C04, the printed inlet sleeve, the button cap, the light arcs, the coring jig M-X04a/b. `old/` and `resin_dome/` are kept for the record and are not ordered. The made parts' folders were `JLCCNC/`, `JLC3DP/` and `sheet_metal/` until 1 December 2026: the supplier changed to PCBWay on your instruction (brief 10.50); the files did not change.
<!-- END tree -->

## What changed

**Since the r4 release (1 December 2026): the supplier.** The printed, machined and sheet parts go to PCBWay instead of JLC
(JLC3DP, JLCCNC), on your instruction. The folders were renamed (`JLC3DP/` is now `PCBWay_3D_printing/`, `JLCCNC/` is
`PCBWay_CNC/`, `sheet_metal/` is `PCBWay_sheet_metal/`); the files in them are the same files. The design did not change.
Things that are different at PCBWay; the lead ruled on them on 1 December (brief 10.51; research: `../research/R14_pcbway.md` section 4):
- **Black nylon:** PCBWay's MJF page shows black only as **"dark black (spray paint)"**; a dyed black was not seen, and a
  PCBWay blog post says dyeing does not apply to HP-PA-12 (search result, page not opened). **Never spray paint** (it
  would sit on the fits and ribs and wear off near food). Section 2 says exactly what to do; expect to end with natural grey.
- **Anodise thickness:** PCBWay's page gives 4 to 8 um for coloured (black) anodising and 8 to 12 um for clear. Ruling:
  PCBWay's standard film is accepted; ask it to state the thickness in the quote (section 3 says what to paste).
- **Sheet tolerance:** +-0.2 mm is accepted; only the spreader plate M-G05 gets one extra line (section 4).
The boards: the JLCPCB package stays the checked one; a PCBWay option is prepared beside it (`../pcb/PCBWAY_ORDER.md`). You
choose.

**Since r3 (the design of release r4), in plain words:**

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
- **The button** M-G03 is a soft black TPU insert (home print, or PCBWay in FDM TPU 95A if the face comes out even and matt).
  **The USB-C cover** M-G07 is reshaped. The head base M-G01 and cap M-G02 are new designs; two head bases are ordered (one
  spare).
- **New small parts:** plunger plugs M-F04, screw caps M-F05, latch bolt M-G09, practice block M-X10 (for practising the
  inserts), lip template M-X08 and potting stand M-X09 (home prints for the cartridge). The disc guide M-X01 is now a home
  print. The carbon coring jig M-X04a/b is gone (the honeycomb comes cut).
- **What hiding the twelve rim heads costs on P1** (brief 10.30 item 5): about USD 70 to 100 (est., a JLC-era estimate; no
  PCBWay price was seen) more on the two rim rings (threads in bosses, countersinks from below, the tighter pair of screw
  circles).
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
   - **Make a PCBWay account and upload every part for a quote now** (no payment): the engineer's review takes time and
     answers the questions below and the colour question of section 2 before you pay anything.
2. **Gate C, the cable (when lines 3 and 3b arrive):** beep the six-wire cable with the meter (VERIFICATION.md, list C). Then do
   the board checks of section 5 and order the two boards. The head board: **white solder mask**, black print, the **r4 parts
   list** (JLCPCB: `JLCPCB/head_board/P1_M-E01_head-board_bom_jlc_r4.csv`; PCBWay option: `../pcb/PCBWAY_ORDER.md`).
3. **Gate L, the light (a day after the PETG arrives):** print the light tray M-G06 and the three window segments M-G08 at home
   and do the phone-torch bench test of `../docs/r4/R4_head_light_port.md` section A6 (a foil-covered phone torch with a 1.5 mm
   hole stands in for one LED; look for points of light, glow lines and leaks). The head cap M-G02 is ordered only after this
   test, because its window slots and shadow lines are what the test judges (brief 10.31 item 8). Step 4 of that test puts a
   cap over the tray: before the real cap exists, use a home print of `PCBWay_3D_printing/P1_M-G02_head-cap_r4.step` in black
   filament (brief 10.47 item 2). **The first print of the test is the graded front segment** (brief 10.48 item 6): the front
   is the weakest segment (about 3 to 1, est.). **Gate L also holds the button's wobble test** (brief 10.48 item 5;
   `../docs/r4/R4_head.md` section 5, "Wobble"): home-print the TPU button M-G03 and set it in the home-printed cap over a
   head board once it is in hand (the boards are ordered before this gate); press 3 mm off centre with a fingertip: it must
   click, its far edge must stay below the head's top and the face must not feel spongy before the click. If it fails, print
   the variant named there (face dia 14); if both fail, the fallback of that section (a hard button on a three-arm flexure)
   is used. The cap is ordered only when both tests pass.
4. **Gate P, the plunger page:** open the McMaster page of the ball plunger 85015A46 and read its force, travel, body length
   and which end has the slot (VERIFICATION.md, list A). Only then pay for the printed parts: the drum's plunger holes are drawn
   for it.
5. **Printed parts (PCBWay 3D printing), after gates L and P:** every part in `PCBWay_3D_printing/` except the wheel M-FW02
   (gate M). Section 2.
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
| Button M-G03 (3: one of each pad length) | black TPU 95A | 29 | home print is the first way; PCBWay (FDM, TPU 95A HF, black) only if it gives an even matt face (brief 10.31 item 3) |
| USB-C cover M-G07 (3) | black TPU 95A | 29 | or order it from PCBWay in FDM TPU, black (its row in section 2) |
| Disc guide M-X01, lip template M-X08, potting stand M-X09 | any filament (PLA or PETG) | 29 or 30 | the cartridge's tools (`../guide/FILTER_CARTRIDGE.md`) |
| **Not at home:** cartridge frame M-C10 and top grid M-C11 | MJF HP-PA-12 natural grey, from PCBWay | - | PLA and PETG soften below 80 C, ABS and ASA at about 95 to 100 C; the cartridge sees about 104 C (R4_cartridge 7); PCBWay states 175 C heat deflection at 0.45 MPa for HP-PA-12 (search result, page not opened) |

The STEP files of the home prints are in `home_print/`, each with its order sheet (settings, orientation, fit).

## Questions to PCBWay (send them with the quotes; answers in writing)

Each is a wall or a tolerance under the process rule or at its edge that a ruling accepted on condition that the shop confirms
it (brief 10.45 item 5 lists them), or something PCBWay's pages did not say. The same text is in the part's remarks. Write
them in the notes field of each part, or send them to PCBWay's engineer when the quote is under review (the CNC FAQ names the
address 3dcnc@pcbway.com for a manual review: search result, page not opened).

**PCBWay CNC machining:**
1. **Cap M-C01: the roof over the cartridge is 0.60 mm** (a turned ledge 0.65 wide, r 68.55 to 69.2): can you turn it? (brief
   10.41; your stated smallest metal wall is 0.8 mm)
2. Seat ring M-D02: web 1.2 over dia 329; two walls 1.2 x 8.48 high with twelve pockets 5.3 wide: can you hold them?
3. Top ring M-D05: least wall 0.80 round each blind M3 thread; thread milled or bottoming tap (no taper or plug taps).
4. Seat ring and top ring: both screw circles dia 296.30 +-0.05 (a pair; if not held, measure both and send the values).
5. Hub M-H01: lugs 3.00 +-0.05; register dia 72.50 0/-0.05; can you thread-mill M87.6 x 1.5 (also the nut M-H02)?
6. Pilot sleeve M-F02: walls 0.80; fit on the hub's register 0.05 to 0.10 mm radial: what do you hold (brief 10.32 item 2)?
7. **Do you tap M2** (hub cup M-FW03)? If not, do not order M-FW03 and tell the lead.
8. Do you mask threads and fits during anodising (as the drawings mark)? Anodise: Type II, 8 to 12 um wanted; your standard
   film for the colour is accepted: state its thickness in the quote (brief 10.51 L-3). Do you supply a dimensional report,
   at what price?

**PCBWay 3D printing:**
1. **Head cap M-G02: skins of 0.80 mm outside the four pockets and the bolt's slot, two lips of 0.55 mm above and below the lit
   band, and 113 raised grip ribs 0.40 mm proud x 0.80 mm wide on the side wall** (brief 10.31 item 1, 10.45 item 4, 10.48
   item 4): can you print them in MJF HP-PA-12, the ribs crisp and not faint?
2. Head base M-G01: a 0.75 mm band over the USB-C socket and 0.82 mm of nylon beside the M2 insert holes (brief 10.31 items 6, 9).
3. Lower drum M-FW01: one place of the bellmouth 0.95 mm (rule 1.0; brief 10.45 item 4); keep the crush ribs in the holes.
   Screw caps M-F05: crush ribs 0.65 high on a 1.0 mm disc (brief 10.48 item 3).
4. Drum top M-T01: LOCK, the arrow and a triangle engraved 0.4 to 0.45 deep: will they come out readable?
5. **Can you dye MJF HP-PA-12 black (immersion dye), not spray paint?** (every black printed part)
6. Is natural (undyed) grey HP-PA-12 offered (cartridge frame M-C10, grid M-C11)? Never the glass-filled grade for these.
7. What are your smallest hole and smallest gap in MJF (the model uses 1.0 mm and 0.5 mm)?

**PCBWay sheet metal:**
1. **Inlet guard M-F01: 511 holes, the fine ones dia 2.4 mm at 3.0 mm pitch (webs 0.6 mm), in 0.5 mm stainless steel 304:** can you laser-cut it flat, every hole through, the webs whole? Your pages name 0.5 mm from a hole to an edge (search result, page not opened): the webs are at that figure (brief 10.52 item 5).
2. Spreader plate M-G05: outside diameter 72.4 +0 / -0.2 (it must drop into a dia 72.8 pocket).

**Largest part (CNC):** the seat ring M-D02 and the top ring M-D05 are 329 mm across: confirm that they fit your machines (brief 10.52 item 5).

## 1. Every made part (index)

The details of each part (files, process, material, colour, finish, remarks) are in the section of its service. Gates: C
cable, L light and button, P plunger page, M motor, G glass (above).

<!-- BEGIN parts table (written by cad/p1/review/sync_order_tree.py) -->
| No. | Rev | Name | Supplier, service | Qty | Gate | Details |
|---|---|---|---|---|---|---|
| M-D01 | r2 | Glass dome dia 281, 3.0 mm tempered, centre hole 92.0 | pan-lid glass factory (quote request) | per the quote request (samples first) | - (day 1: the quote request) | `glass_dome/P1_glass_dome_RFQ.md` (released, already sent) |
| M-E01 | r4 | Head board (assembled), **white mask, black print** | JLCPCB (checked) or PCBWay (option) | 5 bare, 2 assembled | gate C | section 5 |
| M-E02 | r4 | Fan board (assembled), green mask | JLCPCB (checked) or PCBWay (option) | 5 bare, 2 assembled | gate C | section 5 |
| M-C01 | r4 | Cartridge cap with chimney (1.0 x 30 deg lead-in on its top outer edge), 3 ears, 3 plug stops, cord groove, 3 keys, engraved marks and LOCK | PCBWay CNC machining | 2 (1 used, 1 spare) | gate G (glass) | section 3 |
| M-C02 | r3 | Nozzle ring 2.0 mm, acetal, 12 ribs | PCBWay CNC machining | 2 (1 used, 1 spare) | gate G (glass) | section 3 |
| M-D02 | r4 | Seat ring: web 1.2, gland wall and outer wall (one closed band dia 304), 12 pockets, 12 bays with pads and stop webs between them, 12 holes dia 3.4 countersunk from below (no thread) | PCBWay CNC machining | 2 (1 used, 1 spare) | gate G (glass) | section 3 |
| M-D05 | r4 | Rim top ring: bore dia 278.0, outside dia 304.00 flush with the seat ring's band, unbroken top face, 12 stadium bosses with blind M3-6H underneath | PCBWay CNC machining | 2 (1 used, 1 spare) | gate G (glass) | section 3 |
| M-F02 | r4 | Pilot sleeve (r4, turned): bore dia 72.60 +0.05/0, flange with a 0.8 rim, 3 notches | PCBWay CNC machining | 2 (1 used, 1 spare) | - | section 3 |
| M-FW03 | r3 | Hub cup: bore 1.50 H7, flange with 3 x M2 through | PCBWay CNC machining | 2 (1 used, 1 spare) | gate M (motor) | section 3 |
| M-FW05 | r3 | Wheel clamp ring with 3 solid pins and 3 countersinks | PCBWay CNC machining | 2 (1 used, 1 spare) | - | section 3 |
| M-H01 | r4 | Hub (r4): flange with 3 solid twist-lock blocks (lugs 3.0 thick, ball ramps, detent flanks), sleeve with the M87.6 x 1.5 thread, 12 lock notches, well rim turned to dia 72.50 (pilot register) | PCBWay CNC machining | 2 (1 used, 1 spare) | gate G (glass) | section 3 |
| M-H02 | r3 | Clamp nut: M87.6 x 1.5 internal, 3 L-slots, 3 lumps M3, 6 posts | PCBWay CNC machining | 2 (1 used, 1 spare) | gate G (glass) | section 3 |
| M-K01 | r4 | Basket: cone with 116 slots, bead arcs, key notches, turned hook band on the rim (r4) | PCBWay CNC machining | 2 (1 used, 1 spare) | - | section 3 |
| M-S01 | r4 | Column sleeve (r4, flanged): barrel dia 5.00 0/-0.05 x 2.90, flange dia 6.6 x 0.80, bore 3.2, overall 3.70 +-0.03 | PCBWay CNC machining | 6 (4 used, 2 spare) | - | section 3 |
| M-S02 | r2 | Head-floor spacer dia 5.0 x 2.95, bore 3.2 | PCBWay CNC machining | 6 (4 used, 2 spare) | - | section 3 |
| M-T02 | r3 | Hat: motor pocket, 3 posts M3 blind, lead slot (one file, published motor height) | PCBWay CNC machining | 2 (1 used, 1 spare) | gate M (motor) | section 3 |
| M-C10 | r4 | Replacement filter cartridge frame: ring with flange, lip ribs, three webs and spokes, cup with floor grid, two hook tabs | PCBWay 3D printing | 4 (3 cartridges + 1 to practise on) | gate P (plunger page) | section 2 |
| M-C11 | r4 | Cartridge top grid dia 64.0 x 1.2: rings, hub, three bars, three tabs (bonded on the cup when the cartridge is made) | PCBWay 3D printing | 4 (3 cartridges + 1 to practise on) | gate P (plunger page) | section 2 |
| M-F04 | r4 | Plunger plugs (r4, new): pin dia 3.4 with 3 crush ribs to dia 4.2, head dia 5.2 x 1.0 | PCBWay 3D printing | 6 (3 used, 3 spare) | gate P (plunger page) | section 2 |
| M-F05 | r4 | Screw caps (r4, new): disc dia 6.6 x 1.0 with three crush ribs to dia 7.4 and a chamfer groove for a knife tip; they close the four column screw pockets under the lower drum's deck (brief 10.37 item 10, 10.42 item 2) | PCBWay 3D printing | 8 (4 used, 4 spare) | gate P (plunger page) | section 2 |
| M-FW01 | r4 | Lower drum (r4): skirt, deck, bellmouth, ring beam, 3 claws (feet 3.0, stop blocks, thick walls), 3 plunger bosses, 3 catches, guard recess, 4 column stubs with ribbed barrel holes | PCBWay 3D printing | 2 (1 used, 1 spare) | gate P (plunger page) | section 2 |
| M-FW02 | r3 | Fan wheel: 11 backward-curved blades with shroud | PCBWay 3D printing | 2 (1 used, 1 spare) | gate M (motor) | section 2 |
| M-G01 | r4 | Head base (hidden but for its foot): foot dia 80 x 2.0 with a 0.5 capillary groove, rim wall, four keys with coned undersides, four small crush lands behind the keys, the latch bolt's guide with its printed spring tongue, four posts with M2 insert holes, pack ribs and stops, the USB-C port's closed shroud | PCBWay 3D printing | 2 (1 used, 1 spare: brief 10.35 item 7) | gate P (plunger page) | section 2 |
| M-G02 | r4 | Head cap: the whole visible head: top plate with the button's conical hole, 45 deg chamfer with three window slots, side wall with an even ring of raised grip ribs (0.40 proud x 0.80 wide, every 3 deg; brief 10.48 item 4), four pads with coned helical pockets, the latch pad with the bolt's slot and the dia 2.0 release pinhole, USB-C opening with strap notch and anchor recess | PCBWay 3D printing | 2 (1 used, 1 spare) | gates L and P | section 2 |
| M-G03 | r4 | Button: sealed TPU 88A insert, dyed black, face dia 12 (0.5 under the head's top), centre dia 7.8 0.55 thick, flexing membrane 0.6 from r 3.9 to 10.8, skirt 0.8 with a retaining bead 0.4 proud that snaps under the cap's hole (no bead over three transistors) | PCBWay 3D printing | 3 (1 used, 2 spare) | gate P (plunger page) | section 2 |
| M-G06 | r4 | Light tray: white nylon 12 on the head board: hoop, chamber walls, a 0.70 baffle before each of the 18 LEDs, a perforated floor sheet 0.8 with 112 pads that stop the cap's plate, four countersunk lugs | PCBWay 3D printing | 2 (1 used, 1 spare) | gate P (plunger page) | section 2 |
| M-G07 | r4 | USB-C cover: a soft plug for the port, flush with the head's side, a bead that snaps behind the opening's outer lip, tethered by a strap to a flange behind the cap's wall | PCBWay 3D printing | 3 (1 used, 2 spare) | gate P (plunger page) | section 2 |
| M-G08 | r4 | Three identical window segments: white nylon 12 bars that form the lit 45 deg chamfer in the cap's three slots | PCBWay 3D printing | 6 (3 used, 3 spare) | gate P (plunger page) | section 2 |
| M-G09 | r4 | Latch bolt 5.0 wide x 9.5 high x 6.0 long with a stop lug under its inner end and a chamfered tip (the cap's hard stop) | PCBWay 3D printing | 2 (1 used, 1 spare) | gate P (plunger page) | section 2 |
| M-T01 | r4 | Drum top (r4) with one clean round neck dia 70.4 (hollow: a groove open at the top and 4 solid blocks with holes for M3 heat-set inserts), 4 round columns with insert holes, pilasters; engraved LOCK and arrow | PCBWay 3D printing | 2 (1 used, 1 spare) | gate P (plunger page) | section 2 |
| M-X02a | r2 | Pleating press, female comb (assembly aid) | PCBWay 3D printing | 1 (1 used, 0 spare) | gate P (plunger page) | section 2 |
| M-X02b | r2 | Pleating press, male comb (assembly aid) | PCBWay 3D printing | 1 (1 used, 0 spare) | gate P (plunger page) | section 2 |
| M-X02c | r4 | Pleating press, holding comb for the cartridge frame M-C10 (r4: ring on the flange, cut-outs round the two tabs, two stencil slots) (assembly aid) | PCBWay 3D printing | 1 (1 used, 0 spare) | gate P (plunger page) | section 2 |
| M-X10 | r4 | Practice block (r4, new): 20 x 15 x 10 with 2 M3 and 2 M2 insert holes and a plunger hole | PCBWay 3D printing | 2 (practice blocks: both are used up in practice) | gate P (plunger page) | section 2 |
| M-F01 | r2 | Inlet guard dia 73.3 x 0.5 with 511 holes dia 2.4 | PCBWay sheet metal | 3 (1 used, 2 spare) | - | section 4 |
| M-G05 | r4 | Spreader plate: a strip 34.8 wide of a dia 72.4 disc, 0.5 thick, cut back to x -30.5 at the latch bolt's guide, with two end-stop notches | PCBWay sheet metal | 2 (1 used, 1 spare) | - | section 4 |
| M-X03A | r2 | Template A (pan silicone S1) (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X03B | r2 | Template B (seat gasket S2 and its shim ring) (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X03C | r3 | Template C (hub gasket G1), a plain ring without pin holes (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X03D | r2 | Template D (nut gasket G2) (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X03E | r2 | Template E (mesh sleeve development) (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X06a | r4 | Hub spanner (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X06b | r2 | Nut key (one bend 50 deg) (assembly aid) | PCBWay sheet metal | 1 (1 used, 0 spare) | - | section 4 |
| M-X01 | r4 | Filter-disc cutting guide (assembly aid): disc dia 134 x 3, three notches 9 x 3 with arc bottoms, two sight grooves | home print | 1 (1 used, 0 spare) | - | home printing |
| M-X08 | r4 | Lip template (assembly aid): ring 134.0 / 140.5 x 3 for cutting the lip seal G11 | home print | 1 (1 used, 0 spare) | - | home printing |
| M-X09 | r4 | Potting stand (assembly aid): tube r 67.3 to 68.3, 32 tall, on a base dia 160: carries the frame by its ring while the pack is potted | home print | 1 (1 used, 0 spare) | - | home printing |
<!-- END parts table -->

## 2. Printed parts: PCBWay 3D printing

**On PCBWay's site:** Rapid prototyping, 3D printing, upload the STEP files from `PCBWay_3D_printing/` (one STEP per part; do
not upload a ZIP). For each part choose:

| Field on the form | Choose | How confirmed |
|---|---|---|
| Process | **MJF** (HP Multi Jet Fusion); for M-G07 only: **FDM** | page words, search result |
| Material | **HP-PA-12**. Never "HP PA12 40% GF" or any glass-filled nylon (glass fibre near food, brief 10.29). For M-G07: **TPU** (95A HF grade) | page words, search result |
| Colour | **black, dyed** for every part except M-C10 and M-C11; **natural grey (undyed, not painted)** for M-C10 and M-C11; M-G07 **black** | dyed black for MJF NOT seen: see below |
| Finish | standard, as printed (no polishing, no painting, no coating) | - |
| Quantity | from the table | - |
| Notes / remarks | paste the part's "Remarks to paste" | the field's name UNCONFIRMED |

**If the form offers no dyed black for HP-PA-12** (PCBWay's page shows only "dark black (spray paint)"):
1. **Do not choose spray paint.** Paint sits on the crush ribs, the twist-lock faces, the 0.6 mm slit beside the head base's
   spring tongue and the grip ribs, and chips where parts rub.
2. Choose **natural grey** and write in the notes: "Please dye black by immersion (no paint). If you cannot dye MJF, tell us
   before production." PCBWay's engineer reviews every order before payment; its answer decides before you pay.
3. If PCBWay answers that it cannot dye MJF: **order the parts in natural grey, HP-PA-12, as printed** (brief 10.51 L-1).
   They work the same in grey: the material is dark right through, so no light passes the head cap's thin places. For
   the black look you then choose one of two ways: (a) dye the visible parts black at home in a pot of hot dye for nylon
   (UNCONFIRMED: try it first on a practice block M-X10. Dye: a liquid dye made for synthetic fibres in its black shade, for example Rit DyeMore "Graphite"; one hobbyist's recipe for nylon 12 is one bottle to 4 L of water with a drop of dish soap, the bath kept hot, just under the boil, the part moved about and looked at every few minutes until it is dark enough, then rinsed and dried; use a pot that is never used for food again. **Risk: large thin parts can lose their shape in near-boiling water** (the drum, the drum top and the head's cap have fits that matter): dye the practice block first, then one small part, and stop if anything changes size or shape; brief 10.52 item 2), or (b) order only the black
   nylon parts from a supplier that dyes MJF black as standard. **Not accepted: spray paint** (any part), and **not
   accepted for the head cap M-G02 and head base M-G01: laser-sintered (SLS) "PA12"** (its powder is white and only the
   surface is dyed, so the lit chamber would shine through the 0.8 mm skins).

**The cartridge frame M-C10 and grid M-C11** are natural grey HP-PA-12, **"no dyeing, no paint: as printed"** (brief 10.51
L-2; they sit in the air path over the food, brief 10.29 item 10). Never a glass-filled grade, never painted, never dyed.
(Their order sheets' colour cell still says black is accepted if dyed: the ruling wins; do not choose black.) If no natural
grey is offered for HP-PA-12, stop and tell the lead.

**Small parts** (plugs M-F04, caps M-F05, bolt M-G09): one file holds one piece; set the quantity. The wheel M-FW02 waits
for gate M. The head cap M-G02 waits for gate L. Everything waits for gate P.

<!-- BEGIN service PCBWay_3D_printing (written by cad/p1/review/sync_order_tree.py) -->
| Part | Files to upload (in `proto/order/`) | Process | Material | Colour / finish | Qty | Remarks to paste (and gate) |
|---|---|---|---|---|---|---|
| **M-C10** cartridge-frame (r4) | `PCBWay_3D_printing/P1_M-C10_cartridge-frame_r4.step` | MJF | HP-PA-12 (never the glass-filled 'HP PA12 40% GF') | natural grey, UNDYED, not painted; as printed | 4 (3 cartridges + 1 to practise on) | MJF HP-PA-12, natural grey, NOT dyed and NOT painted (it is near food; brief 10.29 item 10); standard finish as printed (no polishing, no painting, no coating). Keep every slot and opening open as modelled (cup floor grid, notches, the 0.9 lip groove); do not add drain holes. Tolerance +-0.3 as standard (round r4, R4_cartridge.md rev B, 30 Nov 2026). Quantity 4: three cartridges and one to practise on. |
| **M-C11** cartridge-top-grid (r4) | `PCBWay_3D_printing/P1_M-C11_cartridge-top-grid_r4.step` | MJF | HP-PA-12 (never the glass-filled 'HP PA12 40% GF') | natural grey, UNDYED, not painted; as printed | 4 (3 cartridges + 1 to practise on) | MJF HP-PA-12, natural grey, NOT dyed and NOT painted; as printed. Small flat part 64 x 64 x 1.2: keep it flat (lay it flat in the build). Order together with M-C10 (round r4, 30 Nov 2026). |
| **M-F04** plunger-plugs (r4) | `PCBWay_3D_printing/P1_M-F04_plunger-plugs_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 6 (3 used, 3 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Small parts (six pieces): the three ribs on each pin are intended. |
| **M-F05** screw-caps (r4) | `PCBWay_3D_printing/P1_M-F05_screw-caps_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 8 (4 used, 4 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Small parts (eight pieces, one file holds one cap): the three ribs on the rim are intended (press fit): please do not remove or sand them. The flat face is the seen face (under the deck): no support marks on it. |
| **M-FW01** lower-drum (r4) | `PCBWay_3D_printing/P1_M-FW01_lower-drum_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 2 (1 used, 1 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. The three foot top faces (inside the skirt, under the claws) are functional: no support marks, no filler, please keep them flat. Holes dia 3.5 and dia 5.6 and the pockets dia 7.0 free of powder; the small ribs inside the dia 5.6 holes are intended (crush ribs): please do not remove or sand them. |
| **M-FW02** wheel (r3) | `PCBWay_3D_printing/P1_M-FW02_wheel_r3.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed (printed on its back plate) | 2 (1 used, 1 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Print standing on its back plate. Thin blades 1.2: please do not remove or thicken. **Gate: Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.** |
| **M-G01** head-base (r4) | `PCBWay_3D_printing/P1_M-G01_head-base_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 2 (1 used, 1 spare: brief 10.35 item 7) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. The spring tongue (1.2 x 8 x 20) stands 0.6 from the guide block ON PURPOSE: please keep that slit open (no fused powder). The band over the USB-C socket is 0.75 thick (ruled, brief 10.31 item 9); the posts leave 0.82 of nylon beside their insert holes: please confirm you can print both. The four small lands (1.0 x 0.40) on the inner wall behind the keys press on the cap ON PURPOSE: please print them as drawn. Round r4 (R4_head rev B with the corrections of 30 Nov and 1 Dec 2026). |
| **M-G02** head-cap (r4) | `PCBWay_3D_printing/P1_M-G02_head-cap_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 2 (1 used, 1 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. The skin outside the four pockets and the bolt's slot is 0.8 thick ON PURPOSE (brief 10.31 item 1): please confirm you can print it. Keep the three window slots and the dia 2.0 pinhole open and the 113 grip ribs whole (0.40 mm proud, 0.80 wide: please confirm they come out crisp, not faint). The top face, the chamfer and the side wall are the product's face: please do not make them the down-skin. Round r4 (30 Nov 2026). **Gate: Order only after the phone-torch bench test with the home-printed light tray and window segments has passed (brief 10.31 item 8; docs/r4/R4_head_light_port.md A6).** |
| **M-G03** button (r4) | `PCBWay_3D_printing/P1_M-G03_button_r4.step` | MJF (HP Multi Jet Fusion) | TPU 88A (not 95A: the model is drawn for 88A) | black, dyed; as printed, dyed black | 3 (1 used, 2 spare) | MJF TPU 88A (not 95A), dyed black, matt. The centre disc is 0.55 thick and the membrane round it 0.6 thick ON PURPOSE (the centre sits 0.15 over a switch and 0.5 under the head's top; the thin membrane gives a light click): please confirm you can print both; skirt 0.8; the bead 0.4 proud: please do not remove it. Brief 10.54 item 2, 10.56 item 1. |
| **M-G06** light-tray (r4) | `PCBWay_3D_printing/P1_M-G06_light-tray_r4.step` | SLS (laser sintering) | Nylon 12 (PA 2200) | natural white; as sintered: no dye, no coating, no paint (it is the light's reflector) | 2 (1 used, 1 spare) | SLS nylon 12 (PA 2200), natural white, as sintered: please do NOT dye, coat or bead-blast it with coloured media. Walls and the floor sheet are 0.8 thick and the 18 small baffles 0.70 thick ON PURPOSE (brief 10.54 item 2, 10.58 item 1); the rim of each countersink is about 0.5 on one side (trimmed to clear the cap): please confirm you can print it. Every window in the floor sheet must be open (no fused powder). |
| **M-G07** usb-cover (r4) | `PCBWay_3D_printing/P1_M-G07_usb-cover_r4.step` | MJF (HP Multi Jet Fusion) | TPU 88A (not 95A: the model is drawn for 88A) | black, dyed; as printed, dyed black | 3 (1 used, 2 spare) | MJF TPU 88A (not 95A), dyed black. Strap 0.8, flange and bead 0.64 ON PURPOSE (the cap's wall behind them stays 0.8): please do not thicken them. Brief 10.54 item 2. |
| **M-G08** window-segments (r4) | `PCBWay_3D_printing/P1_M-G08_window-segments_r4.step` | SLS (laser sintering) | Nylon 12 (PA 2200) | natural white; as sintered: no dye, no coating | 6 (3 used, 3 spare) | SLS nylon 12 (PA 2200), natural white, as sintered: please do NOT dye or coat (light passes through them). Small parts (0.08 g each). |
| **M-G09** latch-bolt (r4) | `PCBWay_3D_printing/P1_M-G09_latch-bolt_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 2 (1 used, 1 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Small part (0.3 g): please keep its chamfers and the lug. |
| **M-T01** drum-top (r4) | `PCBWay_3D_printing/P1_M-T01_drum-top_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 2 (1 used, 1 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Eight blind holes dia 4.0 x 5.0 (four in the column ends, four from the neck's top) for heat-set inserts: free of powder, please do not ream. The groove in the neck's top (5 wide, 9.4 deep) and the short tunnels under the four blocks are meant: please clear all powder from them. LOCK and the arrow are engraved 0.45 deep: please keep them. |
| **M-X02a** press-female (r2) | `PCBWay_3D_printing/P1_M-X02a_press-female_r2.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 1 (1 used, 0 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. |
| **M-X02b** press-male (r2) | `PCBWay_3D_printing/P1_M-X02b_press-male_r2.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 1 (1 used, 0 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. |
| **M-X02c** press-holding-comb (r4) | `PCBWay_3D_printing/P1_M-X02c_press-holding-comb_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 1 (1 used, 0 spare) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. |
| **M-X10** practice-block (r4) | `PCBWay_3D_printing/P1_M-X10_practice-block_r4.step` | MJF | HP-PA-12 | black, dyed; if dyeing is not offered: natural grey (never spray paint); as printed | 2 (practice blocks: both are used up in practice) | MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. Standard finish as printed (no polishing, no painting). Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps. Print with the drum parts; holes free of powder. |
<!-- END service PCBWay_3D_printing -->

## 3. Machined parts: PCBWay CNC machining

**On PCBWay's site:** Rapid prototyping, CNC machining, quote page. Upload each part's STEP from `PCBWay_CNC/` and attach its
drawing PDF from the same folder as the 2D drawing (PCBWay: tighter tolerances than ISO 2768 need a drawing). **PCBWay states
that what you choose on the form wins over the drawing:** so choose the finish and the threads on the form itself, as below.

| Field on the form | Choose | How confirmed |
|---|---|---|
| Material | **Aluminum 6061-T6** (all aluminium parts except the two rim rings); **Aluminum 6061-T651** (seat ring M-D02 and top ring M-D05, from plate); **Stainless steel 304** (M-S01, M-S02); **POM-C** (nozzle ring M-C02; on the turning page "Delrin/Acetal (POM)") | page words, search result |
| Surface finish | **Anodized**, **Type II**, colour **Black** or **Clear** from the table. **Not "bead blast anodized"** (PCBWay offers bead blasting before anodising as a separate choice; the remarks say NO bead blasting). M-S01, M-S02, M-C02: **as machined** (no finish) | page words, search result |
| Threads | tick threads (or "has threads") for M-D05 (12 blind M3), M-H01 and M-H02 (M87.6 x 1.5), M-H02 (3 x M3), M-T02 (3 x M3), M-FW03 (M2). **M-D02 has no threads.** | the field's name UNCONFIRMED |
| Tolerance | "standard" (ISO 2768) and "see drawing" for the tight ones; write the tightest one in the notes | page words (ISO 2768-1), search result |
| Masking | on the drawings (threads, bores, motor seat); PCBWay asks for masking on the drawing | page words, search result |
| Inspection report | ask for it where the remarks ask (M-C02 rib heights) | - |
| Notes / remarks | paste the part's "Remarks to paste" and the questions above. **Anodised parts:** the pasted text still says "Coating 8 to 15 um"; replace those words with "Type II, 8 to 12 um wanted; your standard film for the colour is accepted: state its thickness in the quote" (brief 10.51 L-3) | the field's name UNCONFIRMED |

If a material is not in the list, PCBWay has a "Custom" choice that goes to its engineers. Do not accept another alloy
(for example 6063 or 7075) without asking the lead.

<!-- BEGIN service PCBWay_CNC (written by cad/p1/review/sync_order_tree.py) -->
| Part | Files to upload (in `proto/order/`) | Process | Material | Colour / finish | Qty | Remarks to paste (and gate) |
|---|---|---|---|---|---|---|
| **M-C01** cap (r4) | `PCBWay_CNC/P1_M-C01_cap_r4.step`, `PCBWay_CNC/P1_M-C01_cap_r4.pdf` | CNC turning and milling, four set-ups | Aluminum 6061-T6 (stock: bar dia 155 x 40, or plate) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Engraving (3 lines, LOCK, arrow): single passes of a dia 0.5 cutter, 0.3 deep, before anodising; the cutter paths are in the STEP. Round r4 (drawing issue C, 30 Nov 2026): chimney top outer edge chamfer 1.0 along the axis x 30 deg to the axis; chimney bore dia 67.50 +0.10/0, turned in the same set-up as the chimney's outside dia 70.50 0/-0.05; body outer face under the flat dia 143.0 +-0.05 (R0.5 to the pad ledge). Thin ring, intended: the roof over the cartridge is 0.60 thick (between the flat z -20.4 and the roof z -21.0, r 68.55 to 69.2): please confirm you can turn it. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| **M-C02** nozzle-ring (r3) | `PCBWay_CNC/P1_M-C02_nozzle-ring_r3.step`, `PCBWay_CNC/P1_M-C02_nozzle-ring_r3.pdf` | CNC turning and milling (plastic) | POM-C (acetal copolymer); plain 'POM' is accepted if the form has no POM-C | black (or natural); as machined (no finish) | 2 (1 used, 1 spare) | Material POM-C (acetal copolymer). Rib height above the lip crest 2.00 +-0.05 on all 12 ribs: please include it in an inspection report if you offer one. Thin section, intended: the lip's root is 1.13 mm thick (the nose tip thinner); the nose is the nozzle's exit edge: machine it as drawn, do not thicken it, confirm you can hold it. Untoleranced sizes ISO 2768-m. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| **M-D02** seat-ring (r4) | `PCBWay_CNC/P1_M-D02_seat-ring_r4.step`, `PCBWay_CNC/P1_M-D02_seat-ring_r4.pdf` | CNC milling, two set-ups | Aluminum 6061-T651 (stock: plate 340 x 340 x 12) | Clear; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: clear. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. NO THREADS in this part (drawing issue C, R4_rim rev B). 12 x dia 3.4 +0.1/0 THRU on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05 of its true position, same set-up as the channel and the 12 bays; 12 x countersink 90 +-1 deg to dia 6.8 +0.1/0 from the underside, each concentric with its hole within 0.05 (pick the part up on the holes after turning it over). Channel faces dia 291.00 and dia 301.60, each +-0.05, concentric with the outside dia 304.00 within 0.05. 12 bays: floor (pad) 1.25 0/-0.10 above the web top, round end R2.65 centred 1.10 before each hole, TOP EDGES OF EACH BAY 0.5 x 45 +0.1/0; 12 stop webs 2.5 +-0.2, the bay face's top edge 0.7 x 45 +0.1/0 at its middle, running out to the bay's 0.5 at 80 deg either side. Deburr: break the pad steps and the hole mouths on the pads 0.1 to 0.2. This part and M-D05 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values with the parts); before shipping, M-D05 must drop into the channel with its 12 bosses and turn to the stop. Please add one anodised offcut about 40 x 40 from the same batch. Web 1.2 over dia 329: please confirm before machining. Underside flat within 0.3 when pressed down (ISO 10579-NR). Two walls 1.2 thick x 8.48 high with 12 pockets 5.3 wide between them (ends R2.65, cutter dia 5 or less): please confirm. The tops of both walls and of the 12 stop webs are ONE plane, 8.48 +-0.05 above the web. Band outside dia 304.00 +-0.05: it must be flush with the top ring M-D05. The 12 breather slots 3.0 x 0.3 across the outer wall's top are intended: please keep them (drawing issue C, round r4, 30 Nov 2026). **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| **M-D05** top-ring (r4) | `PCBWay_CNC/P1_M-D05_top-ring_r4.step`, `PCBWay_CNC/P1_M-D05_top-ring_r4.pdf` | CNC milling | Aluminum 6061-T651 (stock: plate 320 x 320 x 10) | Clear; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: clear. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. TOP FACE IS THE SEEN FACE: no holes, no marks, no witness of the blind holes below; even finish Ra 1.6 (drawing issue C, R4_rim rev B). 12 bosses underneath, slot shape 4.80 0/-0.05 x 7.00 +-0.10, round ends R2.40, 7.00 0/-0.10 high, on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05, ROOT RADIUS R0.5 +0.1/0 ALL ROUND, end chamfer 0.3 x 45. 12 x M3-6H blind at the centre of each boss: FULL THREAD 6.5 MIN; tap drill dia 2.5 118 deg, its full diameter 0.30 MAX past the plate's underside, or flat-bottomed dia 2.5 0.90 MAX; 0.85 MIN of solid metal under the top face; thread mill or bottoming tap, TAPER AND PLUG TAPS NOT ACCEPTABLE; lead-in 0.4 x 45; please confirm the method in the quote, and that the least wall of 0.80 round the thread (boss 4.75, thread major dia 3.10) is fine. This part and M-D02 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values). Rinse the blind holes after anodising; gauge the threads after anodising: an M3 x 8 flat-head screw runs in by hand until its head touches the boss end, at every boss. Outside dia 304.00 +-0.05: flush with the band of the seat ring M-D02; lower outer edge 0.3 x 45. Rough both faces before finishing either. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| **M-F02** pilot-sleeve (r4) | `PCBWay_CNC/P1_M-F02_pilot-sleeve_r4.step`, `PCBWay_CNC/P1_M-F02_pilot-sleeve_r4.pdf` | CNC turning and milling (three notches) | Aluminum 6061-T6 (stock: bar) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Bore dia 72.60 +0.05/0 Ra 1.6, dimensions after anodising, concentric with the flange within 0.05; walls 0.80 (skirt over the bore and the rim): please confirm you can hold them. Three notches 6.6 wide to r 38.0 with R1.0 inside corners. Two ordered. |
| **M-FW03** hub-cup (r3) | `PCBWay_CNC/P1_M-FW03_hub-cup_r3.step`, `PCBWay_CNC/P1_M-FW03_hub-cup_r3.pdf` | CNC turning and milling | Aluminum 6061-T6 (stock: bar dia 40) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized'); bore and threads masked (drawing) | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Black so that no bright metal shows through the exhaust seam (drawing issue B, 29 Nov 2026). The recess dia 9 x 0.3 in the floor's top reaches the bore (no thin collar): the H7 length is the 0.9 of floor under it. Webs of 0.65 between the bore and the two dia 2.2 holes are intended (motor maker's screw spacing 5.0 and shaft 1.5). Mask the dia 1.50 H7 bore and the M2 threads. M2 tapping is required: if PCBWay does not tap M2, do not order this part and tell the lead (an M2 nut does not fit under the flange: its flat meets the cup wall at r 15.0) [REVIEW R-6]. **Gate: Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.** |
| **M-FW05** clamp-ring (r3) | `PCBWay_CNC/P1_M-FW05_clamp-ring_r3.step`, `PCBWay_CNC/P1_M-FW05_clamp-ring_r3.pdf` | CNC milling | Aluminum 6061-T6 (stock: plate 2 mm or bar) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Bore dia 28.4. The countersinks leave a 0.3 land to the outside edge: intended, please do not change (drawing issue B, 29 Nov 2026). |
| **M-H01** hub (r4) | `PCBWay_CNC/P1_M-H01_hub_r4.step`, `PCBWay_CNC/P1_M-H01_hub_r4.pdf` | CNC turning and 3-axis milling (thread milled; dia 6 ball-nose for the R3.0 rounds) | Aluminum 6061-T6 (stock: bar dia 120 x 17) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. THE STEP FILE IS THE ORDER FILE (r4): every edge and round as modelled. Custom thread M87.6 x 1.5 external 6g, pitch diameter reduced by 0.10 before anodising (see drawing); please confirm you can thread-mill it. Fitted pair with M-H02: the nut must run on by hand over the full thread after anodising. Critical: three lugs 3.00 +-0.05 thick, their undersides 1.60 +-0.05 above the hub top (z 3.70); register dia 72.50 0/-0.05 concentric with the thread within 0.05; ball track r 46.3-48.9 Ra 0.8; detent flank 15 +-1 deg. The R3.0 rounds at the blocks' feet are what a dia 6 ball-nose leaves; all other inside corners R0.5 or more; lug flank edges R0.3. The six windows between the ribs have corner radius R1.5 (cutter dia 3 or less, 10.7 deep). The spring groove under the flange is turned from below with a face-grooving tool. Please confirm in the quote that you can hold the lug thickness and the register. **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| **M-H02** clamp-nut (r3) | `PCBWay_CNC/P1_M-H02_clamp-nut_r3.step`, `PCBWay_CNC/P1_M-H02_clamp-nut_r3.pdf` | CNC turning, milling from below, keyseat cutter | Aluminum 6061-T6 (stock: bar) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Custom thread M87.6 x 1.5 internal 6H plus 0.10 (see drawing). The three L-slots are modelled as the cutters leave them: entry legs with an R1.1 end mill from below, horizontal legs and the dip with a dia 6 x 1.6 keyseat cutter through the entry legs (cutter axis on r 33.60; the passes are in the drawing's table; slot ends are the cutter's own R3): please confirm, and do not square the ends. 3 x M3-6H in the lumps from below, to the depth drawn (drawing issue B, 29 Nov 2026). **Gate: Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before.** |
| **M-K01** basket (r4) | `PCBWay_CNC/P1_M-K01_basket_r4.step`, `PCBWay_CNC/P1_M-K01_basket_r4.pdf` | CNC turning, slots milled from above | Aluminum 6061-T6 | Clear; Anodized, Type II, NO bead blasting (not 'bead blast anodized') | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: clear. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Round r4 (drawing issue C, 30 Nov 2026): a hook band on the rim's outside, dia 150.60 0/-0.1, 2.0 wide (z -25.2 to -27.2), turned in the same set-up as the rim; upper edge broken 0.1, lower edge 0.2. Nothing else changes. |
| **M-S01** column-sleeve (r4) | `PCBWay_CNC/P1_M-S01_column-sleeve_r4.step`, `PCBWay_CNC/P1_M-S01_column-sleeve_r4.pdf` | CNC turning | Stainless steel 304 (SUS304, A2) | none (bare metal); none (as machined) | 6 (4 used, 2 spare) | Stainless steel 304 (SUS304), no finish (as machined, clean, deburred; no plating, no blasting). Untoleranced sizes ISO 2768-m; length +-0.05 as drawn. Plain bore, no thread. Barrel dia 5.00 0/-0.05, flange 0.80 +-0.03 thick, overall length 3.70 +-0.03, both ends square to the bore. Six ordered, four used. |
| **M-S02** floor-spacer (r2) | `PCBWay_CNC/P1_M-S02_floor-spacer_r2.step`, `PCBWay_CNC/P1_M-S02_floor-spacer_r2.pdf` | CNC turning | Stainless steel 304 (SUS304, A2) | none (bare metal); none (as machined) | 6 (4 used, 2 spare) | Stainless steel 304 (SUS304), no finish (as machined, clean, deburred; no plating, no blasting). Untoleranced sizes ISO 2768-m; length +-0.05 as drawn. Plain bore, no thread. |
| **M-T02** hat (r3) | `PCBWay_CNC/P1_M-T02_hat_r3.step`, `PCBWay_CNC/P1_M-T02_hat_r3.pdf` | CNC turning and milling | Aluminum 6061-T6 (stock: bar dia 55) | Black; Anodized, Type II, NO bead blasting (not 'bead blast anodized'); seat, post tops and threads masked (drawing) | 2 (1 used, 1 spare) | Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Mask before anodising: motor seat, post tops, all threads. 3 x M3-6H BLIND: tap drill 2.5 flat-bottomed 4.2 deep, full thread 3.7 deep; 0.9 of metal must stay under the hole (do not drill through the flange) (drawing issue B, 29 Nov 2026). **Gate: Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.** |
<!-- END service PCBWay_CNC -->

## 4. Sheet parts: PCBWay sheet metal

**On PCBWay's site:** Rapid prototyping, sheet metal. Upload the DXF from `PCBWay_sheet_metal/` (the STEP and the drawing PDF
are beside it if the form asks for 3D or a drawing).

| Field on the form | Choose | How confirmed |
|---|---|---|
| Process | **Laser cutting**; the nut key M-X06b: **Laser cutting + Bending** (one bend 50 deg, inside radius 2.0; you have no vice) | page words, search result |
| Material and thickness | **Stainless steel 304** 0.5 mm (M-F01), 2.0 mm (M-X06a, M-X06b); **Aluminum 5052** 0.5 mm (M-G05), 1.5 mm (templates M-X03A to E) | page words, search result; that 1.5 and 2.0 are stock thicknesses UNCONFIRMED |
| Finish | none; **deburr** (write it in the notes if there is no deburring choice) | - |
| Tolerance | PCBWay's standard (its pages say +-0.1 on one page and "from +-0.2" on another): **+-0.2 mm is accepted** for the inlet guard and the tools (brief 10.51 L-5); the pasted remark's "+-0.1" may stay. **Spreader plate M-G05 only:** add "outside diameter 72.4 +0 / -0.2" to its notes, so that it always drops into the head base | page words, search result |

<!-- BEGIN service PCBWay_sheet_metal (written by cad/p1/review/sync_order_tree.py) -->
| Part | Files to upload (in `proto/order/`) | Process | Material | Colour / finish | Qty | Remarks to paste (and gate) |
|---|---|---|---|---|---|---|
| **M-F01** inlet-guard (r2) | `PCBWay_sheet_metal/P1_M-F01_inlet-guard_r2.dxf`, `PCBWay_sheet_metal/P1_M-F01_inlet-guard_r2.pdf`, `PCBWay_sheet_metal/P1_M-F01_inlet-guard_r2.step` | Laser cutting | Stainless steel 304, 0.5 mm | none (bare metal); deburred (write it in the remarks) | 3 (1 used, 2 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-G05** spreader-plate (r4) | `PCBWay_sheet_metal/P1_M-G05_spreader-plate_r4.dxf`, `PCBWay_sheet_metal/P1_M-G05_spreader-plate_r4.pdf`, `PCBWay_sheet_metal/P1_M-G05_spreader-plate_r4.step` | Laser cutting | Aluminum 5052, 0.5 mm | none (bare metal); deburred (write it in the remarks) | 2 (1 used, 1 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. Outside diameter 72.4 +0 / -0.2 (it must drop into a dia 72.8 pocket). Drawing issue C (round r4, 30 Nov 2026). |
| **M-X03A** template-A (r2) | `PCBWay_sheet_metal/P1_M-X03A_template-A_r2.dxf`, `PCBWay_sheet_metal/P1_M-X03A_template-A_r2.pdf`, `PCBWay_sheet_metal/P1_M-X03A_template-A_r2.step` | Laser cutting | Aluminum 5052, 1.5 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-X03B** template-B (r2) | `PCBWay_sheet_metal/P1_M-X03B_template-B_r2.dxf`, `PCBWay_sheet_metal/P1_M-X03B_template-B_r2.pdf`, `PCBWay_sheet_metal/P1_M-X03B_template-B_r2.step` | Laser cutting | Aluminum 5052, 1.5 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-X03C** template-C (r3) | `PCBWay_sheet_metal/P1_M-X03C_template-C_r3.dxf`, `PCBWay_sheet_metal/P1_M-X03C_template-C_r3.pdf`, `PCBWay_sheet_metal/P1_M-X03C_template-C_r3.step` | Laser cutting | Aluminum 5052, 1.5 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-X03D** template-D (r2) | `PCBWay_sheet_metal/P1_M-X03D_template-D_r2.dxf`, `PCBWay_sheet_metal/P1_M-X03D_template-D_r2.pdf`, `PCBWay_sheet_metal/P1_M-X03D_template-D_r2.step` | Laser cutting | Aluminum 5052, 1.5 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-X03E** template-E (r2) | `PCBWay_sheet_metal/P1_M-X03E_template-E_r2.dxf`, `PCBWay_sheet_metal/P1_M-X03E_template-E_r2.pdf`, `PCBWay_sheet_metal/P1_M-X03E_template-E_r2.step` | Laser cutting | Aluminum 5052, 1.5 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-X06a** hub-spanner (r4) | `PCBWay_sheet_metal/P1_M-X06a_hub-spanner_r4.dxf`, `PCBWay_sheet_metal/P1_M-X06a_hub-spanner_r4.pdf`, `PCBWay_sheet_metal/P1_M-X06a_hub-spanner_r4.step` | Laser cutting | Stainless steel 304, 2.0 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends. Material and thickness as listed. |
| **M-X06b** nut-key (r2) | `PCBWay_sheet_metal/P1_M-X06b_nut-key_r2.dxf`, `PCBWay_sheet_metal/P1_M-X06b_nut-key_r2.pdf`, `PCBWay_sheet_metal/P1_M-X06b_nut-key_r2.step` | Laser cutting + Bending (one bend) | Stainless steel 304, 2.0 mm | none (bare metal); deburred (write it in the remarks) | 1 (1 used, 0 spare) | Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends, except M-X06b: one bend of 50 deg at the disc's edge, inside radius 2.0 (please bend it: the assembly needs no vice). Material and thickness as listed. |
<!-- END service PCBWay_sheet_metal -->

## 5. Boards: JLCPCB (the checked package) or PCBWay (the option)

The boards are not part of the PCBWay change of the made parts. The released board package below is written for JLCPCB's
assembly service and is the checked one. A PCBWay option (form settings, a parts list with the makers' part numbers, the
placement file; converted by script and compared row by row with the released lists) is in `PCBWay_PCB/`, and how to order
it is in **`../pcb/PCBWAY_ORDER.md`**. You choose one of the two; never order the same board from both. The checks before
you pay (items 1 and 3 below) hold for both; for PCBWay, item 2 and the form are in `../pcb/PCBWAY_ORDER.md`.

**JLCPCB: the checklist of `SIMPLIFIED_BUILD.md` section 6**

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
**Machined (PCBWay CNC machining)**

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

**Printed (PCBWay 3D printing)**

- **M-C10 cartridge-frame** (r4): Look: one piece; three spokes and the cup whole; the two hook tabs whole, their edges rounded; the lip groove open all round. Try: it lies on the basket's ledge inside the basket without touching the wall; the cup enters the cap's chimney from below.
- **M-C11 cartridge-top-grid** (r4): Look: flat (lies on the table without rocking); three tabs whole. Try: it drops into the top of M-C10's cup with its tabs in the three notches.
- **M-F04 plunger-plugs** (r4): Look: six small black plugs, each a disc with a short ribbed pin. Try: one presses into a plunger hole of the lower drum and needs a pick to come out.
- **M-F05 screw-caps** (r4): Look: eight small black discs, each with three thin ribs on its rim and a small groove at its edge. Try (after the column screws are in): one presses into a column pocket of the lower drum with a thumb, sits flush with the deck's underside (a fingernail across it feels no step) and does not fall out when the drum is turned over; a knife tip in the groove lifts it out.
- **M-FW01 lower-drum** (r4): Look: three claws inside the skirt, each with a flat foot, a solid stop block and a thick wall; three plunger bosses with their holes open; three small catches near the centre; four column holes with three thin ribs each; the lower seam lip rounded and unbroken all round. Ruler: about 123 across. Try: a column sleeve M-S01 pressed into each hole is held by the ribs.
- **M-FW02 wheel** (r3): Look: 11 blades all whole; shroud lip round and unbroken; six notches in the hub ring. Ruler: about 80 across.
- **M-G01 head-base** (r4): Look: one piece; the spring tongue moves when pushed with a toothpick and springs back; four posts with clean holes; four keys whole; the foot's groove even all round; the USB-C window clean, no fringe at its top edge; four small lands on the stepped inner wall, one after each key. Ruler: about 80 across the foot. Try: the latch bolt M-G09 drops into its guide from above and slides freely; pushed in with a finger, it springs back out to its stop.
- **M-G02 head-cap** (r4): Look: one piece; three window slots open (light through each); the dia 2.0 pinhole in the side wall open (a paper clip passes); the four pockets inside the wall whole, none broken through to the outside; the grip ribs even all round, none broken, a plain disc round the pinhole; no button lips under the top (deleted). Ruler: about 80.8 across the ribs. Try (with the base, bolt, board and tray fitted): the cap drops on in one position only and turns 12 deg counter-clockwise, tightens in the last 2 deg (the crush lands) and the bolt clicks into its slot; locked, it does not rock sideways; the 1.3 mm hex key pushed into the pinhole lets it turn back.
- **M-G03 button** (r4): Look: the face flat and smooth; the bead even under the rim, except over three short arcs where it is cut away. Try: pressed into the cap's hole from above it snaps in and sits 0.5 under the top (a ruler across the top does not touch it); pressed, it clicks once with a light press (est. 2.9 N in TPU 88A; 1.9 N if the centre bends; 95A would be stiffer).
- **M-G06 light-tray** (r4): Look: one piece, white all through; every window in the floor sheet open; 112 small pads standing; the 18 baffles whole. Try: it lies flat on the head board with nothing of the board touching it; the four M2 flat-head screws sit just under flush in its lugs.
- **M-G07 usb-cover** (r4): Look: stopper, bead, tongue, strap and flange in one piece; the small scallop at the stopper's top edge. Try: pushed into the head's USB-C opening with a thumb, the bead snaps behind the lip and the face sits flush; a fingernail in the scallop peels it out from the top; it hangs below the port on its strap and a USB-C cable goes into the socket.
- **M-G08 window-segments** (r4): Look: three plain bars, white all through, no ribs. Try: each drops into a slot of the cap from inside, sits about 0.1 under the chamfer's face with a small gap at each end, and does not bind anywhere. (They are fixed with two dots of clear silicone at assembly.)
- **M-G09 latch-bolt** (r4): Look: a small block with a step under one end and a chamfer on the other. Try: it slides in the base's guide without play you can feel and without sticking (sand its two long sides on fine paper laid flat if it sticks).
- **M-T01 drum-top** (r4): Look: top skin smooth and unbroken; LOCK and the arrow engraved, reading the right way from the side opposite the USB port; no other mark; the neck one plain round cylinder, the same all round, with a groove in its top and four solid blocks round the four holes; no powder left in the groove or under the blocks; four round columns underneath, each with a clean hole in its end; three crush ribs in the opening. Try: a heat-set insert 94459A130 sits loosely on each of the eight holes before it is set (it must not drop in). If the paint marker is to hand, fill LOCK and the arrow and wipe the face.
- **M-X02a press-female** (r2): Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table).
- **M-X02b press-male** (r2): Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table).
- **M-X02c press-holding-comb** (r4): Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table).
- **M-X10 practice-block** (r4): Look: a small block with four blind holes on top and one through hole. Try: first M3 and M2 heat-set inserts set with the soldering iron; one ball plunger screwed into the through hole with a flat screwdriver.

**Sheet (PCBWay sheet metal)**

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

- **M-X01 disc-guide** (r4): Ruler: 134 across; three notches 9 wide.
- **M-X08 lip-template** (r4): Ruler: 140.5 outside, 134 inside.
- **M-X09 potting-stand** (r4): Try: the frame M-C10 stands on the tube upside down on its ring's top face; the cup and spokes are free inside.
<!-- END arrival -->

**Glass dome:** follow the on-arrival list in `glass_dome/P1_glass_dome_RFQ.md`.
**Bought parts:** the last column of `PURCHASE_LIST.md`.
