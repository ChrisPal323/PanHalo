# P1 verification record, release r4 (1 December 2026)

Release r4 = the redesign round of the founder's notes of 29 November (`HANDOFF.md` section 1), as ruled in
`PROTO_BRIEF.md` 10.15 to 10.45. **Nothing of r4 has been built, quoted or measured.** Every check below is a check of the
3D model, a calculation, or a search on the web. Part 1 says what was checked and how; part 2 is the list you work through
**before you pay** for each order; part 3 says what only the real parts can prove.

## 1. What was checked, and how

| What | Kind of check | Result | Where |
|---|---|---|---|
| Height | Model: highest point of any part, and the worst stack of tolerances (`cad/p1/checks.py` section 7) | 127.60 mm nominal; **132.80 mm worst case with the design glass** (limit 133.0, met); 133.53 mm with the most unfavourable glass (stated) | `docs/r4/RELEASE_r4.md` 1 |
| Interference, sweeps, key access, walls, flow areas | Model checks: every part pair, the wheel's turn, the drum's lock turn, the cap's turn, the button's travel, key paths, and each package's own rows (`r4_checks_<package>.py`) | Quick run (00:33): 185 rows, 171 ok, 14 FAILED, each failure either accepted by a ruling or a finding ruled in brief 10.45. **The full run (with all sweeps) was still running when this page was written: its result is `cad/p1/out/checks_p1.txt`** | `docs/r4/RELEASE_r4.md` 2 |
| Package checks | Rim, cartridge, twist-lock, head, boards: each checked by its own rows and by an independent engineer on the exported STEP files (`docs/r4/*_check.md`, `*_geometry_audit.md`) | Rim, cartridge, joint, boards closed; head: follow-up of brief 10.44 (crush lands, grip ring) running at release; export and checks are run once more by the lead | `docs/r4/HANDOVER_*.md` |
| Export | Every part STEP and the assembly STEP read back; every solid valid; names and colours | 89 of 89 part STEPs ok; assembly 253 parts ok, only the glass see-through; zip 12.4 MB | `docs/r4/RELEASE_r4.md` 1 |
| Fasteners | Count of every screw, insert, washer and plunger in the model, by McMaster-Carr number (`cad/p1/part_list.py --fasteners`) | 9 McMaster numbers + 4 sets without a number (the two stated exceptions of brief 10.23 item 4, 10.45 item 2) | `cad/p1/out/fasteners_r4.csv` |
| Order tree | Script `cad/p1/review/sync_order_tree.py`: every made part of `cad/p1/PART_LIST.md` against the files in `order/`, stale files, made parts the model exports but the list lacks | The script's last line: "none missing, none stale" (run at the end of the order job; run it again after every export) | `order/STATUS.md` |
| Drawings | Every machined and sheet part's drawing regenerated with the r4 title block; one page of each changed drawing opened and looked at | Done (`order/STATUS.md`). Found and fixed: the DXF of the hub spanner M-X06a held only the ring (no handle) and the nut key M-X06b's only the disc (no tongue), since r2: the drawing script now writes the whole flat outline | `cad/p1/drawings/` |
| Supplier of the made parts changed to PCBWay (1 December, brief 10.50) | Web search of PCBWay's services (19 searches; **no PCBWay page could be opened**); order sheets re-written by `cad/p1/order.py`; order tree re-synced | Order tree: "none missing, none stale". No part, file or number of the design changed. PCBWay's form words UNCONFIRMED (list G) | `research/R14_pcbway.md` |
| Purchase links | Web search for every line (1 December and R11 of 30 November). **No shop page could be opened from the machine that wrote the list** | Every line says what was seen in a search result; nothing is called confirmed that was only seen there | `order/PURCHASE_LIST.md` |

## 2. Check before you pay

Tick each line on the day you order. A line in **bold** stops that order if it fails.

### A. Every purchase link (before the bought parts are paid for)

1. Open each main link of `order/PURCHASE_LIST.md`. Compare the page's title, the variant or size selected, the pack size and
   the price with the line. If the page is dead, out of stock or different, use the alternate (also open it).
2. **Open each McMaster-Carr page** (`https://www.mcmaster.com/<part number>/`, lines 5a to 5k and 8) and compare with the line
   and with `cad/p1/bought/fasteners.py` (brief 10.23 item 6): thread and length; head diameter and height (M3 flat head 6.0 x
   1.7; M3 low head 5.5 x 2.0; M3 socket head 5.5 x 3.0; M2 flat head about 4 x 1.2); key size; material 18-8 stainless; pack
   size. Inserts: thread, length (4.3 mm M3, 4.0 mm M2) and **the hole size the page recommends (4.0 mm M3, 3.3 mm M2: the
   printed holes are drawn to these)**. If a number does not match, stop and tell the lead; do not substitute.
3. **Ball plunger 85015A46** (brief 10.32 item 6): read on its page the end force, the travel, the body length (9 mm drawn), the
   thread (M4 x 0.7) and which end has the slot. **Do this before the printed parts are paid for**: the drum's plunger holes and
   the twist torque (0.3 to 1.0 N m, est.) are designed round it. Send the numbers to the lead if they differ.
4. Insert tips 92160A227 and 92160A311: the shank is 1/4 in (6.35 mm); your iron's tip socket must take it.
5. Lines 6a to 6c (Accu, Aspen): the screw is countersunk 90 deg (6b, 6c), A2 stainless, the length as listed.
6. Silicone sheets: line 12 is **red and opaque** and 500 x 500 mm (two sheets); line 11b is **black** and has **no adhesive
   back**; line 10 is translucent; temperature 200 C or more on the page.
7. Line 18 (Filtrete MPR 1900): the page or the box says MPR 1900 / MERV 13; no glass fibre named.
8. Line 32 (hex keys): the size list on the page contains 1.3 mm.

### B. The motor (gate M, before the hat M-T02, hub cup M-FW03 and wheel M-FW02 are ordered)

- **FlyFishRC Flash 2004 (line 1):** two **opposite** base holes are 12 mm apart centre to centre (the hat is drawn for four
  holes on a 12 mm circle, `cad/p1/bought/motor.py` base_pcd 12.0; neighbouring holes then read about 8.5 mm). If two
  **neighbouring** holes read 12 mm (opposite about 17 mm), the pattern is larger: stop and tell the lead. The two bell-face
  holes beside the shaft are about 5 mm apart.
- **If the four-pack (line 1b) is bought, all three ruler checks of brief 10.25 must pass, or it is not used:** (a) the shaft
  end that sticks out of the bell is 1.5 mm thick (the hub cup's bore); (b) the bell face has two threaded M2 holes 5 mm apart;
  (c) the base has four M2 holes on a 12 mm square, read as the Flash's pattern: **opposite** holes 12 mm apart (UNCONFIRMED
  reading of brief 10.25; the lead is asked). Then it is fitted with 1.0 mm of M2 washers (line 8) under the base and
  M2 x 5 base screws (line 6b's alternate).
- PCBWay answers "yes, we tap M2" before the hub cup M-FW03 is ordered (the supplier was JLCCNC until 1 December; the question is the same).

### C. The boards (before the board supplier is paid: JLCPCB, or the PCBWay option of `pcb/PCBWAY_ORDER.md`)

1. **Beep the six-wire cable Molex 0151340601** with the meter, cavity 1 to cavity 1 ... 6 to 6. If 1 beeps to 6 it is the
   reversed kind: re-pin one plug with a needle (`pcb/SIMPLIFIED_BUILD.md` section 5); the boards stay as they are.
2. (JLCPCB package; for the PCBWay option, the parts-list checks of `pcb/PCBWAY_ORDER.md` instead.) Every LCSC number of the two uploaded parts lists open on jlcpcb.com/parts: the part matches the MPN in `*_bom_full.csv`
   and is **in stock on the day**. Head board: the **r4 list** `P1_M-E01_head-board_bom_jlc_r4.csv` (18 x white LED C2290,
   18 x C23140; no C72038, C2286 or C27592).
3. Datasheet checks of `pcb/SIMPLIFIED_BUILD.md` section 6, as before: **F4/D4 e-fuse TPS259621 must not clamp below 9.5 V
   with OVCSEL open; D8 transistor pinouts**: either one failing stops the order. F3/D3 (C24 at 3.3 V) may change one part
   number. D1, D2, D6, D7, D12, D13 as listed. Head-board LEDs: the forward-voltage check of
   `pcb/head_board/R4_PARTS_LIST_CHANGE.md` section 7 item 4 (UNCONFIRMED; if it fails, the firmware runs the 5 s boost lower).
4. **White solder mask, black print** chosen on the head board's form (brief 10.31 item 7); green on the fan board.
5. The placement preview: pin 1 of every chip, every LED's cathode, no part on the pads of left-out parts.

### D. The glass (gate G, before the six machined parts that follow the dome)

- **A pan-lid glass factory's written confirmation of the dome's section** (`order/glass_dome/P1_glass_dome_RFQ.md`) before
  M-D02, M-D05, M-H01, M-H02, M-C01 and M-C02 are ordered.

### E. The light and the button (gate L, before the head cap M-G02 is ordered)

- The phone-torch bench test with the home-printed light tray and window segments (`docs/r4/R4_head_light_port.md` A6): no
  point of light, no glow line along the band's upper edge, no light from the bridges or under the head. Print the graded
  front segment first (the front is about 3 to 1, the sides about 1.5 to 2.5 to 1, est.; brief 10.48 item 6).
- **The button's wobble test** (brief 10.48 item 5; `docs/r4/R4_head.md` section 5, "Wobble"): the home-printed TPU button in
  the home-printed cap on the head board, pressed 3 mm off centre with a fingertip: it clicks; its far edge stays below the head's top; the face
  does not feel spongy before the click. Pass / fail; if it fails, the variant with face dia 14, then the hard-button fallback
  of that section.

### F. The suppliers' answers

- The questions of `order/ORDER_GUIDE.md` ("Questions to PCBWay") answered in writing: above all the cap M-C01's 0.60 mm
  roof, the head cap's 0.80 mm skins, 0.55 mm lips and grip ribs, M2 tapping, the twelve-screw circles dia 296.30 +-0.05 on
  both rim rings, and **whether PCBWay dyes MJF nylon black** (not paint).

### G. PCBWay: check before you pay (the made parts)

The made parts are ordered from PCBWay since 1 December 2026 (your instruction; brief 10.50). PCBWay's pages and order form
could **not** be opened from the design machine: every PCBWay word in the order sheets was read in a search result
(`research/R14_pcbway.md`, with the source addresses). So:

1. **Open PCBWay's order form for each service and see that each named choice is offered**, in these words or nearly:
   - 3D printing: process **MJF**, material **HP-PA-12**; colour **black by dyeing** (if only "spray paint" is offered for
     black: `order/ORDER_GUIDE.md` section 2 says what to do; never choose paint); **natural grey** for M-C10 and M-C11;
     FDM **TPU** black for M-G07. **Never a glass-filled nylon** (for example "HP PA12 40% GF").
   - CNC machining: **Aluminum 6061-T6**, **Aluminum 6061-T651** (the two rim rings), **Stainless steel 304**, **POM-C**;
     finish **Anodized, Type II**, colour **Black** or **Clear**, and **not** "bead blast anodized".
   - Sheet metal: **Laser cutting** (and **Bending** for M-X06b); **Aluminum 5052** 0.5 and 1.5 mm, **Stainless steel 304**
     0.5 and 2.0 mm.
   If a choice is missing, write it in the part's notes and let PCBWay's engineer answer; do not pick another material or
   alloy without asking the lead.
2. **The form wins over the drawing** (PCBWay says so): before you submit, check the finish, colour and threads on the
   form of every machined part against its order sheet. Attach every drawing PDF.
3. **Read the engineer's comments on the quote** before you pay. PCBWay reviews each upload by hand and then gives the
   official price. Each comment is either an answer to one of the questions (write it down beside the question) or a request.
4. **If PCBWay asks to change a wall, a hole, a tolerance or a colour:** do **not** accept a change on the quote and do not
   edit a file yourself. Copy the request word for word, with the part number, and send it to the lead; the lead answers which
   change is allowed (brief 10.50 item 2: no geometry is changed without a ruling). Walls that are known to be thin and
   accepted are listed in the order guide's questions; for those you may answer "yes, as drawn, we accept the risk" if PCBWay
   only warns and still quotes.
5. **Price:** no PCBWay price was seen from here; the claim that it is cheaper is yours. Compare the quote with JLC's if you
   want to check it.

The questions to PCBWay are in `order/ORDER_GUIDE.md` ("Questions to PCBWay").

## 3. Verified by model checks only (not built, not measured)

Everything in release r4. In particular:

- **The twist-lock:** its stiffness (0.10 mm or less at the head's top up to 13 N, 0.20 mm or less at 50 N, est.), the click
  and the twist torque (0.3 to 1.0 N m) depend on the plunger's force, which is UNCONFIRMED until its page is read; the
  first-fit checks of `docs/r4/R4_joint.md` 13.3 and 13.4 prove it on the real parts.
- **The drum top's skin under a 50 N side push** (6.5 to 12 MPa, est.) and every other stress of brief 10.15.
- **The heat-set inserts' hold** in their bosses (the M2 posts leave 0.82 mm of nylon: the practice block is the first check).
- **The rim:** the blind threads in aluminium hot on gas (check the clamp after the first gas cook, brief 10.30 item 4).
- **The light:** evenness about 1.9 to 1 on the sides and 2.9 to 1 at the front (est.); tuned on the first boards.
- **The button's click** (about 2 to 3 N, est.) and its hold in the cap (est. 5 N to pull out).
- **The filter cartridge:** the lip's grip (7 to 50 N of drag, est.), the media's pressure loss, the carbon's life (20 fan hours,
  est.; under an hour of smell with the stop-gap pad), the media's softening (oven check of one pleated sample before use).
- **Air flow, fumes captured, the air-wash, every temperature** (battery, boards, head, glass, seals): calculation and CFD of
  earlier rounds, flow areas kept within 2 % by r4's rows. P1 with these cartridges is for **induction and electric hobs only**.
- **Fit of the printed parts** (fits of 0.3 to 0.4 mm, crush ribs at 0.10 mm interference): the sanding remedies are in the guide.
- **Every bought part's dimensions** were read in search results or listings, not from a part in hand or a maker's drawing.

## 4. Not in the package yet

- **The firmware** for the two boards (`firmware/REQUIREMENTS_r4.md` collects its rules). It is needed when the boards arrive,
  not to order them. Nothing can be powered without it.
- Any test of a real part; any shop quote.

## 5. Verdict per order

| Order | Verdict | What stands in the way |
|---|---|---|
| Glass dome (quote request) | **Send now** (if not already sent) | Nothing. It gates six machined parts |
| Bought parts | **Ready**: motor, battery and cables first; McMaster after list A | List A (every page opened) |
| Boards (JLCPCB, or the PCBWay option) | **Ready after list C** | Cable beep, datasheet checks F4 and D8, stock, white mask, placement preview |
| Printed parts (PCBWay 3D printing) | **Ready after gates P and L** (except the wheel), and list G | Plunger page read (P); light bench test (L) for the head cap; wheel waits for gate M; **PCBWay's answer on dyed black** (list G) |
| Machined parts without a gate (PCBWay CNC machining) | **Ready after list G**: M-K01, M-FW05, M-S01, M-S02, M-F02 | The form's choices (list G); send the questions with the quote |
| Sheet parts (PCBWay sheet metal) | **Ready after list G** | Confirm on the form that 1.5 and 2.0 mm sheet is offered |
| Hat, hub cup, wheel | After gate M (list B) | Motor in hand and its ruler checks; M2 tapping answer |
| Rim rings, hub, nut, cap, nozzle ring | After gate G (list D) | The glass factory's written confirmation |
