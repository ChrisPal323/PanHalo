# P1 architecture r2: independent check of fit, assembly and manufacture

Date: 28 November 2026. Checked document: `proto/docs/P1_architecture_r2.md` (with `P1_r2_checks.py` and `fig/arch_*.svg`), against the brief as it stands now (`proto/PROTO_BRIEF.md` up to section **10.9**; 10.8 and 10.9 were written after the architecture and win over it), the research reports R1, R2, R6, R7, R8, the lower-lid definition `P1_r2_lid_group.md` (its interface table, section 10) and CAD V4 (`cad/panhalo_v4.py`).

Scope of this check: **fit, assembly and manufacture** (heights, clearances, fits, wires and plugs, assembly steps, process rules, bought parts, counts). Heat, air flow and electronics are only touched where a fit decides them.

My own script: `proto/docs/review/P1_r2_check_fit.py` (it does not import the author's script; every input is read from a source and named in it). Run `python3 proto/docs/review/P1_r2_check_fit.py`; it prints 113 checks and writes `P1_r2_check_fit.json` beside it. Check numbers in this report (H4, F3, W2 ...) are the script's.

Nothing here has been built or measured. **(est.)** marks an estimate made here; **UNCONFIRMED** marks a fact nobody has checked.

---

## In plain words

1. **The design is close, but it is not ready to order.** I found **4 blockers** (parts that, as drawn, would not go together or would not go on), **23 major problems** (likely trouble, or a rule of the brief broken) and **16 minor ones**. Almost all have small, cheap fixes in the CAD or the drawings. None needs a new concept.
2. **The four blockers:**
   - a socket under the fan board sits on top of one of the four nylon ledges in the neck, so the fan board cannot be lowered onto its posts (by 0.33 mm);
   - the lead's newest ruling (10.8) turns the drum's locking direction round; with that direction one of the hub's lugs sweeps straight through the intake temperature probe under the drum, so the drum cannot be locked on;
   - the steel inlet guard is 0.05 mm per side smaller than its printed recess; a printed hole is only good to ±0.3 mm, so it will very likely not go in;
   - the 1.50 mm bore of the aluminium hub cup is toleranced to 0.010 mm, then anodised (10.8: 8 to 15 micrometres). The anodise closes the bore by about that much, and the motor's shaft may not enter.
3. **Several gaps are smaller than the document says, because it compares nominal sizes only.** Printed nylon is good to ±0.3 mm, and a few gaps of 0.5 or 1.0 mm do not survive that:
   - the wheel's top plate to the drum's top skin at the wheel's rim is **0.76 mm, not 1.0** (the skin is crowned), and could touch at worst;
   - the three push-in terminals on the fan board come to **0.4 mm** of the head's floor once the foil tape is counted, and can touch it at worst (that is the heat path the battery cares most about);
   - the button cap rests on the switch **and** is held under the light ring with no gap at all, so a part 0.15 mm too tall holds the button pressed for good.
4. **The height limit is broken at the extreme.** The author's worst case is exactly 133.0 mm; counting the printed button cap's own ±0.3 mm it is **133.2 to 133.4 mm**. With the 3.0 to 3.2 mm glass that is planned it is 132.8 mm, inside the limit.
5. **The battery has less room to swell than the brief asks:** 1.34 mm for the 3,000 mAh pack (brief 1.5) and **0.84 mm for the 60 C Jauch pack** (brief 10.3: 1.0 at least), less at the print tolerances. And the three stacked thermal pads on the cell sensor press on the pack (by 34 to 67 %), which the brief and the pack makers forbid.
6. **The drum is not centred on the lid.** Nothing locates it sideways; it can slide 0.75 mm until its sleeve meets the cartridge's chimney. The fresh-air seal under the drum has only 0.6 mm of backed contact on a 1.15 mm rim, so at full shift it loses the rim on one side. The two printed halves of the drum are also not located on each other (the process rules ask for a spigot).
7. **Brief 10.8 asks for things the document does not have yet:** guard holes of 2.5 mm or less over the magnets (now 4.0), the fresh-air seal on r 35.5 to 37.0, the counter-clockwise lock, an arrow and the word LOCK, a buzzer, a wear check of nylon hooks on aluminium lugs, and the 45 N hook load case (it leaves factors of 1.5 to 2.1, not 4.5 to 6.2).
8. **Assembly can be done with the listed tools, with three exceptions:** a 1.3 mm key is not in the bought tool set, the push-in terminals need their button pressed (a small screwdriver) for the stranded wires, and the Jauch pack's leads may be too thin (and are only 70 mm) for its push-in terminal. Four nuts (in the head's posts) are never put in by any step.
9. **The wheel can be taken off again** without opening the head: lower drum off, two M2 screws in the bell face, and the cup with the wheel slides off the shaft. **The head can be opened with the lid assembled** (four screws on top). The thermostat and the motor need the head and the fan board off.
10. **What is right:** the layer heights add up, the screw lengths of the fan board, the head shell and the top ring work, the motor stack (bell face 15.2, nose 14.0, shaft tip 12.2) holds for all three motors, the pack fits the pocket in plan, the terminal row fits a 50 mm board, the seam areas are those of CAD V4, and the part and screw counts are right except one plug. Section 15 lists every number I recomputed and found right.

---

## 1. How this was checked

| Item | Value used here | Source |
|---|---|---|
| MJF PA12 print | ±0.3 mm on every dimension and every position; flat faces over about 100 mm may bow 0.3 to 0.8 | R1 1.1, 6.1; the task |
| Machined part, toleranced | ±0.05 (classes C and L of the architecture) | arch 2.2, R1 6.3 |
| Laser-cut sheet | ±0.1 (est.) | R1 6.4 (no figure given) |
| Board | thickness ±10 % (±0.1 on 1.0 mm), outline ±0.2 | TOOLING 9 (recalled there) |
| Bought parts | as each source states; where none states a spread, ±0.1 (est.) | R6, R7, R8 |
| Worst case | every tolerance at its bad limit at once | - |
| RSS | root sum of squares, the likely spread (est.) | - |
| MJF wall | 1.0 minimum, 1.5 to 2.0 on housings; static gap 0.2 to 0.4 per side; moving gap 0.6 per side | R1 6.1 |
| Machined plastic wall | 1.5 minimum; metal 0.8 | R1 6.3 |

Every geometric input was taken from the architecture's own text (to test it) or from the source it names (to test the source's use). Where the two differ, the finding says so.

## 2. Findings at a glance

| No. | Severity | Short title | Where in the architecture |
|---|---|---|---|
| FIT-01 | blocker | Fan-board socket J4 sits on the 205 degree pilaster (J6 0.08 mm from the 350 degree one) | 3.5 pilasters; 5.3 underside ring |
| FIT-02 | blocker | With the lock direction of brief 10.8 a hub lug sweeps through the intake probe | 3.2 hooks, 3.3, 6.4 D6 |
| FIT-03 | blocker | Inlet guard Ø73.9 in a printed recess r 37.0: 0.05 per side | 3.2, M-F01 |
| FIT-04 | blocker | Hub cup bore Ø1.50 H7 closed by the anodise of brief 10.8 | 3.4 M-FW03 |
| FIT-05 | major | Wheel back plate: 0.76 mm to the crowned skin at r 40 (not 1.0); 0.45 worst under the hat | 3.4 clearances |
| FIT-06 | major | Push-in terminals 0.40 mm (foil counted) under the head floor; touch at worst | 3.5, 5.3 |
| FIT-07 | major | Thermal pad 0.5 mm in a 0.5 mm gap: no squeeze | 3.4, 5.3 |
| FIT-08 | major | Button cap held between switch and ring with zero gap; feet and fit class wrong | 3.6 |
| FIT-09 | major | Worst-case height 133.15 to 133.35 mm, over the 133.0 limit | 3.1 |
| FIT-10 | major | Room to swell 1.34 (USE) and 0.84 (Jauch) nominal; 0.56 and 0.06 worst | 3.1, 3.6 |
| FIT-11 | major | The cell sensor's three stacked pads press on the pack | 5.2 RT2 |
| FIT-12 | major | Fresh-air seal: 0.6 mm backed contact, drum not centred (0.75 float), squeeze 2 to 61 %; brief 10.8 r 35.5 to 37.0 not met | 3.2 |
| FIT-13 | major | No radial location between the two drum halves; shroud-lip clearance is 1.39 (not 1.94) and goes to -0.11 at worst | 3.2, 3.4 |
| FIT-14 | major | Seam entry 13.04 cm² against a 13.0 rule with printed walls; the arrival check accepts 12.1 | 3.2, 6.2 |
| FIT-15 | major | Guard holes Ø4.0 over the magnets; brief 10.8 asks 2.5 or less | M-F01 |
| FIT-16 | major | Hat flange in a printed hole and wheel on its spigot at 0.15 per side; printed key in a 0.1 per side notch | 3.4, 3.5 |
| FIT-17 | major | Column screws M3 × 14 can bottom in their blind holes; they carry the lid hot through nylon with no metal spacer | 2.5, 3.2 |
| FIT-18 | major | Head-floor steel spacers 3.0 in printed bosses 3.0 ±0.3: the handle rattles or the nylon creeps | 3.6 |
| FIT-19 | major | Only one thermostat body fits the hat (R8's envelope does not) | BP-12, 3.4 |
| FIT-20 | major | Socket J7's corner lies inside board notch N1 | 5.3 |
| FIT-21 | major | Skin hole and groove: an unsealed path for hot exhaust into the neck and under the head | 3.3, 7.2 R-14 |
| FIT-22 | major | Plugs through the skin hole, the neck hole and the kidney slot: jam at print tolerance | 3.3, 3.6, 6.4 B6/D4 |
| FIT-23 | major | The plugs of M-E03 J1 and of the exhaust probe point into the service channel's inner wall (probable) | 3.3 |
| FIT-24 | major | Light ring: machined polycarbonate 1.2 thick (rule 1.5) and held at two places at once | 3.6 M-G02 |
| FIT-25 | major | Printed walls under 1.0 mm: button cap 0.5, head-post nut slots 0.6 | M-G01, M-G03 |
| FIT-26 | major | Wheel held by countersunk M2 heads in hot printed nylon at up to 12,000 rpm | 3.4 |
| FIT-27 | major | Jauch pack: lead gauge unconfirmed for the push-in terminal; 70 mm leads leave about 20 mm | 3.8, 5.2 |
| FIT-28 | minor | The four nuts in the head's posts are never fitted by any step | 6.4 |
| FIT-29 | minor | Cable stowage and lengths: 300 mm probe cable, pack leads, supply wires 106 of 110 mm | 3.8, 6.4 |
| FIT-30 | minor | Tools the steps need that are not listed; push-in buttons not in the steps | 6.1, 6.4 |
| FIT-31 | minor | Zone height limits on both boards are below R8's part heights | 5.2, 5.3 |
| FIT-32 | minor | Socket E1-J5 lies inside the antenna keep-out the same table sets | 5.2 |
| FIT-33 | minor | Hall-board pocket 0.2 per side; its window joins the fan chamber to the inlet plenum | 3.3 |
| FIT-34 | minor | Guard trapped between pips and sleeve with zero clearance | 3.2 |
| FIT-35 | minor | M2 screws: lengths 3.5 and 4.5 not stocked, bell-face length fixed before G1, countersinks notch the H7 bore | 2.4 BP-59, 3.4 |
| FIT-36 | minor | Hat details: post threads break through the flange; 0.2 land at the thermostat pocket | 3.4 |
| FIT-37 | minor | Numbers in the text that are wrong but not decisive | 1, 3.2, 3.4, 3.5, 3.6 |
| FIT-38 | minor | Order of steps: 6.5 needs a Hall board on the bench after D2 has sealed it in | 6.4, 6.5 |
| FIT-39 | minor | Brief 10.8 items not yet in: 45 N hook case, wear check, LOCK arrow, buzzer place | 3.7, 5.2 |
| FIT-40 | minor | USB-C notch bottom and the PH socket's room to the wall are tight | 3.6, 5.2 |
| FIT-41 | minor | Spreader-plate slots against the printed ribs; end stops not placed against the USE pack's lead exit | 3.6 |
| FIT-42 | minor | Hook feet at z 1.45 while the drum is pressed down (lid asks 1.5) | 3.2 |
| FIT-43 | minor | Foil tape "over the whole bore" covers the kidney slots | 6.4 C1 |

---

## 3. Blockers

### FIT-01 (blocker). Socket J4 under the fan board sits on the nylon pilaster at 205 degrees; J6 is 0.08 mm from the one at 350 degrees

- **Where:** 3.5 (pilasters at 35.5, 114.5, 205 and 350 degrees, each 20 degrees long, r 23.3 to 26.0, z 27.0 to 29.0, with a sponge pad on top to z 31.0) and 5.3 (underside ring: J4 from 192.0 to 226.8 degrees, J6 from 337.9 to 359.0, "4.2 deep, centred on r 20.8").
- **What:** the sockets are straight bodies. Their outer face is at r 22.9 only at their middle; their ends reach r 23.76 (J4) and r 23.22 (J6). The pilaster at 205 degrees spans 195 to 215 degrees, where J4's outer face is at r 22.9 / cos(14.4°) = **23.64 at 195 degrees: 0.33 mm inside the pilaster** (check F3). J6 clears the 350 degree pilaster by 0.08 mm at nominal; with the pilaster printed 0.3 inward and the board's float of 0.2 mm on its posts, it touches too. Both sockets hang from z 31.0 down to 27.6, through the pilaster (27.0 to 29.0) and its sponge pad (29.0 to 31.0). The author's check of the pilasters (`sec_fan_board_zones`, list `keep`) tests them against the posts, the thermostat, the notches and the cable hole, but not against the sockets.
- **Evidence:** F3: J4 +0.33 mm overlap; J6 -0.08 mm.
- **Fix:** place the four pilasters only where no underside part lies within 0.8 mm in plan (0.3 print, 0.2 board float, 0.3 clearance), or pull the sockets inward (centre r 20.0) and narrow the pilasters to r 24.2 to 26.0; check it in the CAD with the straight socket bodies, not arcs.

### FIT-02 (blocker). With the lock direction of brief 10.8, the 205 degree lug sweeps through the intake probe under the deck

- **Where:** 3.2 (hooks lock "by a turn of 30 degrees clockwise seen from above"), 3.3 ("the lugs sweep 50 to 100, 165 to 215 and 290 to 340 degrees of the drum; the intake probe, its rails, the plug hole and the cable loop lie between 228 and 276 degrees"), 6.4 D6. Brief 10.8 item 2 (newer, binding): "the drum locks counter-clockwise and releases clockwise, seen from above".
- **What:** turning the lock round mirrors the sweep: the lugs then sweep 80 to 130, **195 to 245** and 320 to 10 degrees of the drum (check L6). The intake probe and its rails lie from 230.7 to 254.7 degrees at r 48 to 56 and hang to z 4.5 (4.0 while the drum is pressed down to turn); the lugs are r 47.5 to 55.5, tops at z 4.2. The lug hits the rails from 231 to 245 degrees. The hooks (whose legs are the end stops) must also be mirrored.
- **Evidence:** L6: clockwise lock clear; counter-clockwise lock overlaps 231 to 245 degrees.
- **Fix:** with the 10.8 direction, keep everything under the deck in the free arcs 10 to 80, 130 to 195 and 245 to 320 degrees: move the intake probe and its rails to about 250 to 275 degrees (and the plug hole with them, clear of M-E03's pocket), mirror the hooks, and re-check the screw heads against the mirrored hook feet (the "8 degrees from a hook foot" rule).

### FIT-03 (blocker). The inlet guard Ø73.9 goes into a printed recess of r 37.0: 0.05 mm per side

- **Where:** 3.2 (guard "Ø73.9 × 0.5 at z 9.5 to 10.0 in the recess (r 37.0)"; deck underside "z 11.0 from r 31.0 to r 37.0 (the recess over the guard)"), M-F01.
- **What:** CAD V4's moulded value (`guard_r + 0.05`) was kept for a printed part. R1: MJF holes ±0.3. A recess printed 0.3 small is Ø73.7: the 73.9 disc does not go in, and a stainless disc cannot be trimmed at home.
- **Evidence:** W8: 0.05 per side nominal, -0.10 per side with the recess at -0.3.
- **Fix:** guard Ø73.3 (0.35 per side, class S), or the recess wall at r 37.3; check that the sleeve's flange still holds the guard's rim.

### FIT-04 (blocker). The hub cup's Ø1.50 H7 bore is closed by its anodise

- **Where:** 3.4, M-FW03 ("bore Ø1.50 H7 for the shaft stub", "clear anodise"); brief 10.8 item 4: "anodising is Type II, 8 to 15 micrometres".
- **What:** Type II anodise grows about half its thickness outward, on both walls of a bore: the bore shrinks by about its own coating thickness, 0.008 to 0.015 mm. H7 on 1.5 is +0.010/0, so after anodising the bore is about **Ø1.485 to 1.502** (check W11). The 1.50 shaft stub may not enter, and the founder cannot ream a 1.5 mm H7 bore. The same applies to the three M2 threads in its flange and to the hat's M3 threads (anodised threads bind).
- **Fix:** on the drawing: "mask the Ø1.50 bore and all threads before anodising" (or bore and tap after anodising), and the remark "NO bead blasting" that 10.8 asks for on thin-walled, finely threaded parts.

---

## 4. Major findings

### FIT-05 (major). The wheel's back plate is 0.76 mm from the skin at its rim, not 1.0; 0.45 mm at worst under the hat

- **Where:** 3.4 (back plate z 23.5 to 24.5, "its underside is 1.0 above the wheel's back plate", clearance table "back plate to the hat flange 1.00, stack 0.45, worst 0.55"); 3.2 (skin "underside z 25.5 at r 26, z 25.0 at r 59").
- **What:**
  - The back plate reaches r 40. Outside the hat's flange (r 25.9) it faces the printed skin, which is crowned: CAD V4's crown (a sphere through z 27.0 on the axis and 26.5 at r 57.5) puts the skin's underside at **z 25.40 at r 26 and 25.26 at r 40** (check W0). The gap at the wheel's rim is 25.26 - 24.5 = **0.76 mm**.
  - The author's stack of 0.45 takes 0.2 for the printed wheel (MJF is ±0.3, hub ring to back plate face) and nothing for the run-out of an 80 mm printed disc. With those (seat 0.05, motor height spread 0.1 est., bearing play 0.05 est., cup 0.05, wheel 0.3, run-out 0.25 est., skin print 0.3): **-0.34 mm worst, 0.25 mm at RSS** at r 40; **0.45 mm worst** under the flange (rule 0.5).
  - The change from CAD V4 is the back plate thickened from 0.8 to 1.0 upward (V4 had 0.96 mm at r 40 and 1.20 under the plate).
- **Evidence:** W1, W2; V4 `imp_back_z=(23.5, 24.3)`.
- **Fix:** thicken the back plate downward (z 23.3 to 24.3: exit width 8.3 instead of 8.5) or keep 0.8 with JLC's agreement, so that the gap at r 40 is 0.96 nominal; check the gap with a feeler on arrival at r 40 all round; the bought M2 shim washers under the motor are the field fix (they lower the wheel; the nose and shaft tip keep 3.5 and 1.7 mm with 0.5 of shims).

### FIT-06 (major). The push-in terminals stand 0.40 mm under the head floor and can touch it

- **Where:** 3.5 ("tallest parts on top 4.5 (to z 36.5): 0.5 under the head's floor"), 5.3, 6.4 C1 (foil tape on the floor's underside).
- **What:** the chain from the hat's datum (pilaster underside, z 27.0) to the head floor (collar top, z 37.0) is one printed dimension of M-T01 (10.0 ±0.3); then the hat's posts (4.0, machined), the board (1.0 ±0.1), the WAGO 2060 (4.5, spread not stated, ±0.1 est.) and the foil tape (about 0.1). Nominal **0.40**, worst **-0.15**, RSS **0.06** (check F1). Contact does two things: heat goes straight from the 85 C terminals into the head floor (the author's own heat table puts almost half of the pocket's heat load on this 0.5 mm gap), and the head pushes the fan board and the hat down off the pilasters, which moves the wheel down and breaks the flange's sealant bead.
- **Fix:** lower the fan board by 0.3 to 0.5 mm (posts to z 30.6, boss top 30.2 with the pad squeezed, see FIT-07; the sockets underneath then have 3.6 mm and the thermostat seat goes 0.3 deeper); or a 0.5 mm deep pocket in the floor's underside over the terminal row. Add "head floor to terminals ≥ 0.5 at worst" to the CAD job's checks.

### FIT-07 (major). The fan board's thermal pad has no squeeze

- **Where:** 3.4 (boss top z 30.5, "thermal pad 0.5 between it and the board"), 5.3 (board underside z 31.0 = post tops), 5.7 ("thermal pad (0.26 K/W, est.)").
- **What:** the board sits on the posts at z 31.0 and the boss top is at 30.5: a 0.5 mm pad in a 0.5 mm gap, 0 % squeeze at nominal and -10 to +10 % with the machining tolerance (check F2). A gap pad needs about 10 to 30 % to wet both faces; an FR-4 board may also bow by several tenths over 50 mm. The earlier CAD job had the same pad "compressed to 0.4" (`proto/cad/p1/INTERFACES.md`). The fan board's heat (all of 0.5 to 1.2 W) goes through this pad; 5.8 claims only 4 to 7 K in hand to the 95 C limit.
- **Fix:** boss top 0.1 to 0.15 above "post top minus pad", i.e. 20 to 30 % squeeze of a 0.5 pad; with FIT-06's lowered board that is posts to z 30.6 and boss top z 30.2. State it on the hat's drawing.

### FIT-08 (major). The button cap rests on the switch and is held under the ring with no gap

- **Where:** 3.6 (cap z 53.4 to 54.6 "rests on the switch"; "a rim flange (to r 25.3, 0.5 thick) under the ring's inner edge keeps it in"; "three feet ... end 0.5 above the board"; "0.3 clear of the ring"), 2.3 M-G03 ("class S, it only moves 0.5 axially"), 2.2 (class M: "moving fit in printed nylon (bayonet, button cap) 0.6 mm per side").
- **What:**
  - The cap's flange top and the ring's underside are both at z 53.4 while the cap rests on the switch, so the vertical gap between them is zero by design. Its spread is ±0.8 at worst, ±0.45 at RSS (cap print ±0.3, board ±0.1, switch ±0.1, wall top to post tops ±0.3; check B1). A stack only 0.15 mm high holds the switch pressed (travel 0.25 in the architecture; "0.15 ± 0.05" in one listing, R8 3.5, UNCONFIRMED): the controller sees a button held down. A low stack lets the cap rattle up to 0.8 mm.
  - The feet stop the cap 0.5 down, but the switch bottoms after 0.15 to 0.25, so the feet never act and the whole 10 N press goes through the switch into the board (check B2).
  - 0.3 per side for a printed part that slides in a machined bore is half the moving-fit rule (R1 6.1: 0.6) and the architecture's own class M; at -0.3 print it is 0.15 per side (check D2).
- **Fix:** the stack spread (±0.8) is larger than the switch's whole travel, so the cap must not be located by the switch. Let the ring hold the cap: its flange is kept up against the ring's underside by a ring of silicone sponge (BP-42) or a printed flexure, and its centre pad reaches the switch through a 0.5 mm silicone pad (BP-57) with 0.2 mm of free gap at nominal; the pad takes up the stack. Feet that stop the cap 0.1 mm after the switch has bottomed; 0.6 mm per side round the cap; on arrival, "cap at rest flush with the ring, switch not pressed, click felt" as the check.

### FIT-09 (major). The worst-case height is 133.15 to 133.35 mm

- **Where:** 3.1 tolerance table; plain words item 1; D-15.
- **What:** the author's chain gives exactly 133.0 with "board, switch and button cap +0.2". The button cap alone is a printed part (1.2 ±0.3); with the board (±0.1) and the switch (±0.1, est.) that line is +0.5, not +0.2. The drum also rides 0.05 above the nominal stack (the sponge lifts the hook feet, z 2.95, to the lug undersides, z 3.0). Result **133.35**, or **133.15** if the lid's 4.1 already contains the hub's 0.2 that the author adds again (check H4). Brief 10.1: "No module ... may exceed the limit". With the planned 3.0 to 3.2 mm glass: **132.75** (H5).
- **Fix:** with FIT-08's fix the head's top is the ring, set by the wall top (±0.3) and the ring (±0.05): worst **132.9** (132.7 without the double-counted 0.2), inside the limit. Otherwise rule that the 4.2 mm, +2.0 mm dome is not used with this head (D-15 already keeps it as a spare) and write that on the dome's arrival check.

### FIT-10 (major). The packs have less room to swell than the brief asks

- **Where:** 3.1 ("room for the pack to swell 1.4"), 3.6 pack table (Jauch "0.9 (9 %)"), D-2.
- **What:** brief 10.7: "12.0 mm from the floor to the board's underside (pad 0.5, pack 10.0, room to swell 1.5)"; 10.3: at least 1.0. R7 9.1: a charged pouch takes up to 15 % more (1.5 mm on 10.0, 1.6 on 10.5).
  - With the polyimide tape on the plate (0.06, est.) the room is **1.34 mm for the USE pack and 0.84 for the Jauch pack** at nominal (checks P1, P2). The Jauch pack, the one ruled for the first heat tests, is under 10.3's 1.0.
  - At the tolerances (posts 0.3 low; the 1.0 aerogel disc in a 0.5 recess printed 0.3 shallow lifts the plate 0.4 off the silicone ring): **0.56 and 0.06 mm**.
- **Fix:** take the aerogel's recess depth and the post height as checked dimensions on the shell's drawing (arrival check: post top minus recess floor), and give the stack a datum that does not depend on two loose sheets (e.g. the plate on three printed lands of the floor, the aerogel and silicone thinner than the land height). For the Jauch pack the lead should either accept 0.8 mm with the 15 % rule noted against the cell's data sheet, or use the 8.0 mm alternate (YDL 804060) as the heat-test pack.

### FIT-11 (major). The cell sensor's three stacked pads press on the pack

- **Where:** 5.2 (RT2 at (18, 0) on the underside, "a stack of three 10 × 10 pieces of the 0.5 thermal pad between it and the pack"), 6.4 C4.
- **What:** the gap from RT2 (0402, about 0.35 thick) to the pack's top is 0.99 mm for the USE pack and 0.49 mm for the Jauch pack. A 1.5 mm stack is squeezed **34 % and 67 %** (checks P7, P8): it pushes the board up and the pouch down, against brief 10.3 ("nothing presses on it") and R7 9.2 ("Nothing ... may rest on the pack"). At 67 % the pad stack also lifts the board off its posts.
- **Fix:** one 0.5 mm pad only and an RT2 placement that does not touch the pack (it then reads the air over the pack, as R7 5 recommends for the charger thermistor), or the cell probe as an M-E04 taped to the pack's face under polyimide tape (R7 5, R2).

### FIT-12 (major). The fresh-air seal under the drum: narrow, not centred, and its squeeze is wide open

- **Where:** 3.2 (sleeve tube r 36.0 to 37.2, foot z 5.9 ±0.2; sponge ring r 35.6 to 37.2, "squeezed 1.0 mm (31 %; 22 to 41 % over the print tolerance) on the rim of the hub's well (r 35.45 to 36.6)"; "0.35 clear of the cartridge's chimney"); D-17. Lid 10: well rim r 35.45 to 36.6, chimney outer r 35.25. Brief 10.8 item 2: "the sleeve's foot and its sponge ring cover r 35.5 to 37.0, with the sponge's squeeze stated and a smoke check for a leak there in the first run".
- **What:**
  - **Backed width.** The sponge lies on the rim from r 35.6 to 36.6 (1.0 mm), but the sleeve's foot only backs it from r 36.0: the part that is pressed is **0.6 mm wide** (check L1). The foot and sponge do not cover r 35.5 to 37.0 as 10.8 now requires.
  - **No centring.** Nothing locates the drum sideways on the hub: the hook legs stand beside the lugs, not outside them (CAD V4 `build_puck_hooks`), the feet slide under the lugs, the seat ribs sit on a flat. The drum can move until the sponge touches the cartridge's chimney (0.35 mm) and the sleeve's tube meets it (**0.75 mm**, check L2). At 0.75 mm the backed part of the seal leaves the rim on the far side (-0.15 mm, check L3), and on the near side the sponge rubs the cartridge, which is turned 20 degrees every time it is changed.
  - **Squeeze.** The squeeze depends on two prints (hook to deck land, and the sleeve), the hub, and the sponge sheet (3.2, ±0.3 est.): **1.0 mm nominal, 0.05 to 1.95 mm at worst (2 to 61 %), 15 to 48 % at RSS** (check L4), not 22 to 41 %. At the low end the drum is not held up against the lugs (it rattles) and the seal is open; at the high end the drum cannot be pressed the further 0.5 mm to turn it.
- **Fix:** a centring face on machined metal: a radial tooth on each hook, standing just outside the lug's outer end (lug r 55.5, tooth inner face r 55.8, over the lug's height z 3.0 to 4.2) in the locked position, so the three lugs centre the drum to about ±0.3 (the existing leg stays the end stop; the tooth passes outside the lugs while the drum turns). Faces under the deck cannot do it: anything reaching into the hub's annulus meets its six ribs (tops z 3.2) when the drum is pressed down and turned. Foot and sponge on r 35.5 to 37.0 as ruled; the sleeve's foot height as a checked dimension; sponge sheets of 2.4, 3.2 and 4.0 mm bought so that the squeeze is set to 25 to 35 % at assembly; the smoke check of 10.8 in 6.5.

### FIT-13 (major). The two drum halves have no radial location; the shroud-lip clearance is 1.39 mm, not 1.94, and can close

- **Where:** 3.2 ("two printed parts that meet only at five faces"; "Four screw columns ... hole Ø3.5"; "What sets the seam's width: the joint faces at z 17.0"), 3.4 clearance table ("Shroud lip to the bellmouth, radial: 1.94, stack 0.85, worst 1.09, CAD V4 1.09"). R1 6.6: "Each critical gap must be set inside one part, or by one locating fit plus one stop face, never by two free printed surfaces ... Seam 3.72 mm: a spigot fit between the two drum parts".
- **What:**
  - The hat (and with it the motor and the wheel) is located in the drum top; the bellmouth is in the lower drum. Between the two halves there are only four M3 screws in Ø3.5 holes (0.25 float) at printed positions (±0.3). No spigot: R1 6.6 is not met.
  - The bellmouth's outer surface is a radius of 4.0 about (r 31.0, z 16.0) (CAD V4 `deck_profile`). The lip's lower inner corner (r 29.6, z 13.8) is 2.61 from that centre: the true least clearance is **1.39 mm** (CAD V4's lip at r 29.1: 1.09, which is the figure the table quotes for V4). The 1.94 is the horizontal distance at z 13.8 (check W3).
  - With the halves free to shift (0.55), the hat in its opening (0.3), the bellmouth and lip radii (0.15 each), the wheel on its spigot (0.3) and the motor's run-out (0.05): **-0.11 mm worst, 0.66 at RSS** (check W4), against the 0.5 minimum the architecture sets.
  - The same shift offsets the seam's roof against its floor and leaves a visible step on the drum's outside.
  - The lip was moved 0.5 mm outward from V4 (V4 `imp_shroud_lip_r=29.1`); that is a change of the V4 wheel (its inlet leakage gap grows by about a third) and is tagged [V4] in the table.
- **Fix:** a spigot between the halves (for example the lower drum's wall entering the cap band over 1.5 mm with 0.3 per side, or two of the column stubs as pins in reamable holes), which also gives R1 6.6's seam datum; state the lip change as a change; correct the clearance figures.

### FIT-14 (major). The seam's 13.0 cm² rule is not held by printed walls; the arrival check accepts 12.1

- **Where:** 3.2 ("Seam entry 13.04 ... ruling: 13.0 or more"; "Column faces: flat within 0.1"), 6.2 ("seam gap with the halves screwed together 4.29 ±0.3 measured vertically"), 7.2 R-8 ("the seam is set by five machined-flat faces of each print"). Brief 10.7: "the seam's net area stays 13.0 cm² or more".
- **What:** 13.0 cm² at r 55.87 needs a normal width of 3.703 mm; the design has 3.715: **0.012 mm** of margin (check S2), against ±0.3 on each printed wall. The arrival check's band (4.29 ±0.3 vertical) accepts entry areas from **12.13 to 13.95 cm²** (S3); two prints at their limits give 11.22 (S4). The faces are printed, not machined, and four faces spread over 103 mm across a Ø123 part may bow 0.3 to 0.8 mm (R1 6.1): "flat within 0.1" will reject most prints, or be waived.
- **Fix:** make the nominal normal width 3.9 mm (13.7 cm²; inside the 13.0 to 14.0 band of CAD V4's checks, "CFD B") so that a print 0.2 small still passes; an arrival gauge: a 4.3 mm pin (drill shank) must enter the seam vertically everywhere (13.0 cm² needs 4.28 vertical) and a 4.7 mm pin must not (14.0 cm²); bought 0.1 to 0.3 mm M3 shim washers on the column faces to open a narrow seam (they raise the head by the shim: count it in FIT-09).

### FIT-15 (major). The guard's holes over the magnets are Ø4.0; brief 10.8 asks for 2.5 or less

- **Where:** M-F01 ("Ø4 holes on a 4.8 mm hexagonal pitch [V4]"). Brief 10.8 item 2: "Guard holes over r 31 to 35 are 2.5 mm or smaller, so that a loose magnet cannot reach the motor."
- **What:** the cartridge's magnets are Ø3.18 × 1.59 (lid 7.6); a 4.0 hole lets one through into the wheel's eye.
- **Fix:** holes of 2.5 mm or less on the ring r 31 to 35 (and the open area and the pressure drop of the guard re-stated: smaller holes over 4 mm of radius take a few per cent of its open area).

### FIT-16 (major). Machined parts in printed holes at 0.15 per side: the hat and the wheel; a printed key in a 0.1 per side notch

- **Where:** M-T01 ("Opening Ø52.1 for the hat flange (class L to Ø51.8)"); M-FW02 ("Hub ring bore Ø30.3 on the cup's spigot Ø30.0 (class S)"); 3.4 hat ("a notch 3.2 wide × 1.2 deep ... fits a key of the skin"); 3.5 ("Key ... 3.0 wide, 1.0 proud").
- **What:** class L (0.1 to 0.2 per side) is the architecture's class for machined pairs; here one side is printed (±0.3). The hat's opening printed small is Ø51.8: line to line with the flange (F8); the wheel's bore printed small is Ø30.0 on a Ø30.0 spigot (W7; the architecture calls it class S, which it defines as 0.3 per side); the key printed wide is 3.3 in a 3.2 notch (F9).
- **Fix:** opening Ø52.4 with three printed crush ribs to centre the hat (or centre it on the four pilasters' inner faces); wheel bore Ø30.6 with three crush ribs (its centring then comes from the ribs, and it is balanced in place anyway); notch 3.8 wide.

### FIT-17 (major). The column screws can bottom in their blind holes, and they carry the lid hot through nylon

- **Where:** 2.5 ("M3 × 14 button head, from below"), 3.2 columns (deck underside z 10.2; nut slot z 19.0 to 21.7; "hole Ø3.5 to z 24.5"). Brief 10.5 item 4: "Metal spacers under every screw that is loaded while hot." R1 6.1 "Hot parts".
- **What:**
  - Under the head at z 10.2, an M3 × 14 ends at z 24.2, 0.3 mm short of the hole's blind end. With the screw's length tolerance (±0.35, est. js15), the hole's depth and the deck's thickness (±0.3 each) it can bottom (**-0.65 mm worst**, check C1) before it clamps. M3 × 12 ends at z 22.2: 0.8 past the nut's top, 2.3 short of the blind end (1.35 at worst).
  - When the lid is lifted by its head, the whole lower lid hangs from these four screws through 6.8 mm of nylon (deck, stub and the column head under the nut), in the fan chamber at 60 to 80 C on induction and 150 C on gas. No metal spacer (check C2).
- **Fix:** M3 × 12; a stainless sleeve Ø5 × 6.8 (bought, like BP-58) in each stub from the deck's underside to the nut's face, so the clamp runs metal to metal. The stubs then grow from Ø6 to Ø8 and stand 7.5 mm from the wheel's tip, as the column heads already do.

### FIT-18 (major). The head-floor spacers and their printed bosses have the same nominal length

- **Where:** 3.6 ("Four bosses Ø8 ... 3.0 tall (to z 40.0), with Ø5.2 holes for the steel spacers"; "4 × M3 × 8 ... through the spacers (Ø5 × 3.0, they take the clamp load)").
- **What:** a bought 3.0 spacer in a printed 3.0 ±0.3 boss: at 2.7 the floor is not clamped and the handle can lift 0.3 mm on its four screws (the user holds the lid by it); at 3.3 the spacer does nothing and the nylon carries the clamp at head temperature and creeps loose (check C4).
- **Fix:** spacer 0.2 shorter than the shortest boss, with the floor clamped through a stainless wave washer or a 0.5 mm silicone washer under the screw head's washer (the spring keeps the floor down, the spacer limits the crush); or a flanged spacer whose flange sits in a counterbore of the floor and carries the floor.

### FIT-19 (major). Only one thermostat body fits the hat

- **Where:** BP-12 ("metal case 20 × 7.4 × 3.6"), 3.4 ("Pocket 21 × 8 × 0.4 deep in the flange top, centred r 19.2"), 3.5 ("thermostat (3.6 to 3.8 in its 0.4 seat)"). R8 3.11: "CAD envelope 20.5 × 10.0 × 4.2 mm plus the lead exit (largest of the spread)"; R2 had a metal can of about 20 × 10 × 4.
- **What:** the 7.4 mm can fits (top z 30.2 to 30.4 under the board at 31.0). R8's envelope does not: 10 wide centred on r 19.2 runs from r 14.2, inside the boss (r 15.0), to an outer corner at r 26.3, outside the bore (r 26.0); 4.2 tall reaches z 30.8 (check F7). The part is bought on a marketplace where these sizes vary (R8).
- **Fix:** buy only a listing that states 20 × 7.4 × 3.6 and add the body size to the arrival check (6.2) with "does not fit: return"; or move the seat so that the 20.5 × 10.0 × 4.2 envelope fits (for example tangential at r 20.5 between the boss and the bore, with a deeper seat), and size the sector A of the underside ring to it.

### FIT-20 (major). Socket J7's corner lies inside notch N1

- **Where:** 5.3 (J7 152.5 to 173.6 degrees; notch N1 4.5 wide × 2.2 deep at 151 degrees).
- **What:** J7's outer corner (straight body, see FIT-01) is at 153.6 degrees, r 23.22: 1.04 mm from the notch's centre line (half width 2.25) and 0.39 mm beyond the notch's bottom (r 22.8) (check F4). A socket pad over a cut-out cannot be placed, and the thermostat's leads come up through N1 exactly there.
- **Fix:** J7 cannot move up (its plug zone already ends 1.9 degrees short of J4). Move notch N1 to about 146 degrees instead: it then clears the 135 degree post by about 1 mm at the board's edge and J7's corner by about 0.8 mm (check F4b); re-check the thermostat leads' route past the post.

### FIT-21 (major). The skin hole and the groove let hot exhaust into the neck and under the head

- **Where:** 3.3 (skin hole 9.6 × 4.3 at the top of the service channel; groove on top of the skin from it to the neck's foot, "covered with a strip of aluminium foil tape 12 × 30, which also closes the skin hole"; cable hole 9.6 × 4.3 through the neck's foot); 7.2 R-14 ("Exhaust leaks into the neck round the hat's flange or through the lead slot").
- **What:** both cables pass through the skin hole, so the tape cannot close it: the fan chamber (at the fan's outlet pressure, 100 to 300 Pa, 62 to 80 C on induction) is joined through about 38 mm² round the cables (check W13), along the taped groove, to the neck's cable hole and the finger room under the head. A laminar estimate through the 1 mm groove gives a few hundredths of a litre per second (est.); at 50 K above the room that carries of the order of 1 W into the neck (est.), against a head budget of 0.3 W. R-14 does not list this path, and the heat model does not have it.
- **Fix:** seal the skin hole round the cables with a bead of DOWSIL 748 after step D5 (and the neck's cable hole round its cables), then tape; add it to R-14 and to the smoke check of the first run.

### FIT-22 (major). Plugs jam in the holes they must pass

- **Where:** 3.3 (skin hole and neck hole 9.6 × 4.3, "a 5-circuit plug passes flat"); 3.6 (kidney slot "A 6-circuit plug (about 9.2 × 3.6) passes flat at the middle (3.84 wide there)"); 9.2 U-5 (5-circuit plug "8.75 × 3.6 × 7.6 ... an estimate"); 6.4 B6, D4, C1.
- **What:** these holes replace the widened service strut of brief 10.7 (decision D-7, accepted in brief 10.8); they are the passages the plugs must pass.
  - In B6 the 5-circuit drum plug goes out through the neck hole, and in D4 down through the skin hole, each time past the 2-wire exhaust cable already lying in that hole. Beside an 8.75 plug there is 0.85 mm, or 0.55 with the hole printed 0.3 small, for a cable 1.6 wide flat or 0.8 on edge (check K2): it jams at -0.3.
  - A 6-circuit plug is 10.0 wide if the 5-circuit one is 8.75 (1.25 pitch). The kidney slot is then 3.76 wide at the plug's ends, **3.46 printed small, for a 3.6 plug** (check K1); with the document's 9.2 it is 3.54.
- **Fix:** skin hole and neck hole 11 × 5 (the skin hole is under foil tape and sealant anyway, FIT-21; the neck hole is under the collar); the kidney slots' inner edge moved from y 21.75 to 21.25 over |x| < 6, where there is no rib (the slot is then 4.26 wide at the ends of a 10 mm plug; its outer edge cannot move, the neck's wall is under it); and the order of the cables in B3 and B6 chosen so that the larger plug passes first.

### FIT-23 (major, probable). The plugs of M-E03 J1 and of the exhaust probe point into the service channel's inner wall

- **Where:** 3.2 (service channel U 10.0 along the rim × 6.0 radial, walls 1.0, centred r 52.5 at t +14.5, open toward 270 degrees, i.e. its open end at t +9.5), 3.3 (M-E03 J1 r 43.0 to 54.4, mouth at t +6.0; exhaust probe body r 47 to 55, socket mouth at t +9).
- **What:** both cables are meant to run into the channel's open end. A mated PicoBlade plug stands about 4.6 mm beyond its socket's mouth (est., from U-5's 7.6 mm length less the part inside the header) and the bend of its wires follows. J1's plug is centred on r 48.7 and spans r 44.3 to 53.1; the exhaust probe's plug spans r 48.9 to 53.2 (est.). The channel's interior is r 50.5 to 54.5; its inner wall (r 49.5 to 50.5) lies across both plugs' paths, 1.0 mm of overlap each (check K3). The cables must make an S-bend into a 4 mm channel within a few millimetres.
- **Fix:** centre both sockets on the channel's radius (J1 r 46.8 to 58.2 does not fit inside the seam entry, so turn J1 to face the channel radially, or put the channel on r 48.7), or give the channel a funnel mouth; model the plugs and the bend radius of 28 AWG wires (about 2 mm) in the CAD.

### FIT-24 (major). The light ring is too thin for machined polycarbonate, and it is held at two places at once

- **Where:** M-G02 ("flat ring Ø48.6 to Ø80, 1.2 thick ... four bosses Ø8 down to the board with counterbores", "a 0.6 × 0.6 spigot"); 3.6 (ring on the wall top at z 53.4; bosses down to the board at 51.9; "They clamp ring and board together onto the posts").
- **What:**
  - R1 6.3: machined plastic walls 1.5 mm or more (brief 10.9 repeats 1.5 mm in plastic for the lower lid's walls). The ring is 1.2, the bosses' wall round the Ø6.2 counterbore 0.9, the spigot 0.6 (check B4).
  - The ring rests on the shell's wall top and its bosses are screwed down onto the board on the posts: two printed heights (wall top, post tops) and the board decide one machined part. A mismatch of 0.4 (0.3 print, 0.1 board) either leaves a 0.4 mm gap between ring and shell (light shows, the ring's edge is unsupported) or the screws bend the ring by 0.4 mm over about 4.5 mm: roughly 80 MPa (est.) in polycarbonate, which is past its yield, and PC crazes under stress with the isopropyl alcohol listed in 6.1 (check B3).
- **Fix:** ring 1.5 thick with its underside at z 53.1 and its top unchanged at 54.6 (brief 10.9 keeps the head at 127.6): the wall top drops to 53.1 and the LEDs must then be 0.8 mm parts (R8 3.6: 0603 LED drawings usually show 0.6 to 0.8; the 1.1 allowance would leave 0.0). The ring sits on its four bosses only, with a stated 0.3 mm shadow gap over the wall top; no alcohol on the ring.

### FIT-25 (major). Printed walls under the 1.0 mm rule

- **Where:** M-G03 (button cap 1.2 with "two pockets Ø7 × 0.7 deep", "a rim flange ... 0.5 thick"); 3.6 posts ("Ø7.0 ... a slot for an M3 nut (5.8 across, 2.7 high)"); 3.2 column heads (7.8 wide, slot 5.8).
- **What:** R1 6.1: MJF wall 1.0 or more. Cap pocket roof 0.5 and flange 0.5 (check B5); head-post side walls beside the nut **0.6** (B6), which carry the nut's turning torque when the top-ring screws are driven; column heads 1.0 at nominal, 0.7 at -0.3 (B7).
- **Fix:** BOOT and RESET on the underside in a D-zone, as R8 3.5 placed them (they are for recovery only, reached with the board lifted on its cables): the cap then needs no pockets; flange 1.0; head posts Ø8.0 (side walls 1.1); column heads 8.4 wide (walls 1.3, 1.0 at -0.3).

### FIT-26 (major). The wheel is held by countersunk M2 heads in hot printed nylon

- **Where:** M-FW02 ("3 × M2 × 4 countersunk from above into the flange"), 3.4 (hub ring 1.8 thick). Brief 10.5 item 4 (metal under every screw loaded while hot).
- **What:** a countersunk head wedges into the nylon cone; at 62 to 80 C on induction (150 C on gas) the nylon creeps and the clamp fades. The wheel is then held by friction and a spigot fit of 0.15 to 0.45 per side (FIT-16). A shift of 0.05 mm of a 10 g wheel is 0.5 g·mm, two and a half times the balance target of 0.2 g·mm (8 mg at the rib), at up to 12,000 rpm (check C9). R6 7.3 had the same detail.
- **Fix:** button-head (pan) M2 with a stainless washer on a flat spot face, or a thin stainless clamp ring (laser cut, 0.5) under three button heads; threadlocker; recheck the balance after the first heat run.

### FIT-27 (major). The Jauch pack may not connect: lead gauge, and lead length

- **Where:** BP-52 ("Bare wires into E1-J2"), 5.2 (E1-J2 WAGO 2060-452), 6.4 C3. R8 3.1: the 2060 takes 24 to 18 AWG; "26 AWG is too thin ... the battery's 26 AWG leads therefore stay on their JST plug". R7 (B7-R3 row): lead gauge UNCONFIRMED, leads 70 mm.
- **What:** packs of this class usually have 26 AWG leads (the USE pack has 26 AWG). If the Jauch's are, they will not hold in the 2060 and the founder must crimp or solder (check K7). The 70 mm leads run from the pack's end (x -23.5 with its end block) round to the terminal's entries at x -5.5, which face +x: about 50 mm (est.), which leaves about 20 mm to lift the board while pushing the wires in; the board cannot be "held beside the head" for this step (check K10).
- **Fix:** gate G2 measures the gauge first; a fall-back that needs no crimping for 26 to 28 AWG (for example a lever splice rated for 0.14 mm², UNCONFIRMED, joining the pack's wires to two 22 AWG tails that go into E1-J2); give the step its own picture: board tilted on its cables, pack wires in first.

---

## 5. Minor findings

| No. | Where | What is wrong | Evidence | Fix |
|---|---|---|---|---|
| FIT-28 | 6.4 B1, C1 to C4; 3.6 posts | The four M3 nuts in the head's posts are in the count (12 nuts) but no step puts them in. Their slots open sideways into the D-spaces with no snap bump, so a nut can slide out before the screw finds it | C6: steps fit 8 of 12 nuts | Step C0 "four nuts into the posts' slots"; a 0.3 snap bump as on the column heads |
| FIT-29 | 3.8, 6.4 B7, C3 | (a) The 300 mm spare-probe cable is plugged into E2-J7 in B7 for good, but nothing says where its 300 mm and its free plug lie in a normal build. (b) The USE pack's 153 mm leads need about 118 mm of slack folded into the front D-space (R7 3.2): not in 3.8. (c) The supply wires (110 mm, path 66) must reach E1-J3 while the board is "held beside the head": about 106 of 110 mm (est.) | K5, K6, K9 | (a) plug the probe cable only for tests, or coil it in the back D-space with a tape tab; (b) add the pack leads to 3.8 with their fold; (c) supply wires 140 mm |
| FIT-30 | 6.1, 6.4 B7, B9, C3; BP-22 | Tools the steps need that are not listed: a 1.3 mm hex key (BP-22 has 2.0 and 2.5 only); a small flat screwdriver to press the WAGO 2060's button for stranded wire (R8 3.1: "the button is pressed while the wire is pushed in"), and the steps do not say to press it; a pin to re-pin a PH plug (R7 11); a 3.3 Ω 5 W resistor for R7's pack test; feeler gauges (the lid's checks use them) | D5 | Add them to 6.1 and BP-22; write "press the button with the screwdriver, push the wire to its stop, release, tug" into B7, B9 and C3 |
| FIT-31 | 5.3 zones, 5.2 top face | Zone limits below the heights of the parts R8 gives: fan board Z1 "with its capacitors" 1.0 (a 10 µF 25 V capacitor is 1.25 in 0805, 1.8 in 1206); Z3 1.2 (TPS259621 1.7, INA219 1.45); head board top "1.0 elsewhere" (USBLC6-2SC6, AO3401A, 2N7002 in SOT-23 are 1.1 to 1.45). There is room (5.0 under the head floor; 1.5 under the ring) | Z1 | Set the zone limits from R8's heights (fan board 2.0; head board top 1.45 outside the cap), or name which parts go underneath |
| FIT-32 | 5.2 table | "No copper on any layer and no parts from x -11 to -0.5, y below -21.9", yet E1-J5 is placed at x -13.0 to -8.8, y -34.4 to -21.9: 2.2 mm inside that keep-out | B12 | J5 cannot simply move further out (at x -15.2 its corner is at r 37.6, off the board). Re-arrange the front D-zone against the module maker's keep-out drawing (for example module and PH socket change ends), in the board job |
| FIT-33 | 3.3 M-E03 | (a) Board 26 × 12 (outline ±0.2) in a printed pocket 26.4 × 12.4: 0.2 per side, -0.05 at worst. (b) Inboard of r 38 the board bridges a window that joins the fan chamber (outlet pressure) to the inlet plenum over the guard; its inner end (r 30.5 to 31) sits in the bellmouth's root (wall z 11.03 to 12.03 there): any open via leaks outlet air back into the inlet | W10, D3 | Pocket 26.8 × 12.8 with two crush ribs; "all vias tented or plugged" on M-E03's order; sealant all round as written |
| FIT-34 | 3.2 M-F01, M-F02 | The 0.5 guard is trapped between the pips' ends (z 10.0) and the sleeve's flange (z 9.5): zero clearance from two prints, ±0.6 | W9 | Pips with a crushable tip 0.3 proud (the guard then squeezes them), or a ring of 0.5 silicone under the guard's rim |
| FIT-35 | 2.4 BP-59, 3.4 | (a) M2 countersunk × 3.5 and × 4.5 are not usually stocked (DIN 7991-type lengths 3, 4, 5, 6); ISO 10642 does not cover M2 (UNCONFIRMED). (b) The bell-face screws are fixed at M2 × 3 before G1: reach 1.8 into holes of about 2 (est.), against R6's "depth − 0.3". (c) The Ø4.0 countersinks on 5.0 centres cut 0.25 mm into the Ø1.5 bore's lower end; with the 0.3 recess the H7 bore keeps 0.65 of its 1.2 | C7, C8, W12 | (a) choose standard lengths and set the hat ceiling to suit (10.8 already asks for hat files at ±0.2 and ±0.4); (b) bell-face length at G1 too; (c) countersinks Ø3.6 (head 0.1 proud is harmless here) or counterbored low heads |
| FIT-36 | 3.4 hat | (a) Posts tapped M3 × 5.5 in a post of 4.0 on a flange of 1.5: the thread goes through into the fan chamber (a small leak past the screw tips). (b) The thermostat pocket's inner edge (r 15.2) leaves 0.2 mm to the boss (r 15.0); a cutter radius of 0.5 or more (R1 6.3) and the boss's root fillet enter it | F10, D4 | (a) "threadlocker on the three post screws" or blind 4.5; (b) pocket centred r 19.5: inner edge r 15.5 (0.5 to the boss), outer corner r 25.74 inside the flange (r 25.9) |
| FIT-37 | 1; 3.2; 3.4; 3.5; 3.6 | Numbers that are wrong but do not decide a fit by themselves: skin underside 25.40 at r 26 (not 25.5; CAD V4 crown); shroud underside to the deck 1.81 at r 31 and 1.85 over M-E03's parts (the table gives 2.50, which is at the tip only); "finger room 12 mm deep and 10 mm high" (it is 10 high only from r 35 to 40, 5 mm deep; 6 to 8 high under the collar, with the nut bosses to z 32.5); board deflection under 10 N 0.14 to 0.39 mm depending on how the four posts act (est.), not "0.22 at most" | W0, W5, D1 | Correct the text; keep "at most 0.4" in the button's check |
| FIT-38 | 6.4 D1 to D3, 6.5 | Group D (Hall board sealed into the lower drum) is listed before the balancing of 6.5, which needs "the Hall board on the bench on the drum cable". Also the intake probe hangs from that Hall board, so the self-test of P1 ("every sensor at room temperature") reports it open | - | Say "a spare M-E03" in 6.5 (five are assembled), or do D2 and D3 after 6.5; P1 check "intake probe not fitted yet" |
| FIT-39 | 3.7; 5.2; 3.2 | Brief 10.8 items not yet in the definition: the hooks' load case of 45 N (lower lid 1.36 kg, shock 3, nylon at 130 C) gives factors of 1.5 (top skin), 1.6 (hook foot) and 2.1 (cap band) on 10 MPa, not 4.5, 4.7 and 6.2; a stated wear check of nylon hooks on aluminium lugs; an arrow and the word LOCK on the drum top; a place for the buzzer on the head board (an SMD buzzer of the 9 × 9 × 4 mm class fits a D-zone, est.) and a sound path out of the head | L8 | Add them; the pull test at 45 N on arrival stays |
| FIT-40 | 3.6 USB-C notch; 5.2 J1 | The USB-C plug's overmould (6.5 high, centred on the socket's axis at z 49.25) is 0.29 above the notch's bottom (z 45.7), -0.01 at worst; the notch is 0.3 per side wider than a 12.5 overmould (0.15 at worst). The PH socket's mouth (y -29.8) has 4.2 mm to the wall at x 18 for the mated plug and the bend of 26 AWG leads | B8, B10, B11 | Notch bottom at z 45.2 and 13.7 wide; turn the PH socket so its plug enters along +x (about 10 mm to the wall at y -26); moving it inward is not possible, the zone over the pack starts at y -21.9 |
| FIT-41 | 3.6 floor layers | (a) Spreader-plate slots 1.4 wide for printed ribs 1.0 ±0.3 at printed positions ±0.3: the plate may not drop over them. (b) The pocket's end stops "at x ±31.5" are not placed in y; R7 5 asks for a lead zone x +31 to +36, y ±8 at the protection-board end | - | Slots 2.2 wide; end stops at y = ±10 to ±18 only, and the pack's lead end named |
| FIT-42 | 3.2 hooks | Pressed down 0.5 to turn, the hook feet go to z 1.45; the lid asks "above z 1.5 inside r 54". The flange under them is at z 0.9 at r 52, so it is clear by 0.5 | L7 | Feet z 2.0 to 3.0 (0.05 under the lugs) or accept and tell the lid |
| FIT-43 | 6.4 C1 | "Bright foil tape on the underside of the head shell's floor, over the whole bore" covers the two kidney slots the cables must pass through in the same step | - | "Cut the tape open over the kidney slots" |

---

## 6. The height stack, recomputed

Layers as the architecture gives them (3.1); my tolerances (section 1). z is in the frame of the brief (z 0 at the glass top at the hole edge; seat plane z -73.0).

| Layer | Nominal | z top | Worst-case adds (mine) | Author's line |
|---|---|---|---|---|
| Seat plane to the hole plane, with the dome and rim [lid 5] | 73.0 | 0.0 | +4.1 (dome +2.0 tall, 4.2 thick, +1 wide; lid's own sheets) | +4.1 |
| Drum seat on the hub (hub ±0.1, gasket) | - | - | +0.2 (may already be inside the lid's 4.1) | +0.2 |
| Drum rides up to the lugs (hook top 2.95, lug underside 3.0) | +0.05 | - | +0.05 | not counted |
| Lower drum: hook face to column face (14.05, print) | | | +0.3 | +0.3 |
| Drum top: column face to collar top (20.0, print), top of the neck | 37.0 total | 37.0 | +0.3 | +0.3 |
| Head floor 1.5, silicone or aerogel 0.5, plate 0.5, pack 10.0, swell 1.4 | 13.9 | 50.9 (post tops) | +0.3 (floor underside to post tops, print) | +0.3 |
| Head board | 1.0 | 51.9 | +0.1 | together +0.2 |
| Switch TS-1187A | 1.5 | 53.4 | +0.1 (est.; no spread found) | |
| Button cap (print) | 1.2 | 54.6 | +0.3 | |
| **Head top** | **127.6 above the seat plane** | **54.6** | **worst 133.35 (133.15)** | 133.0 |
| With the planned 3.0 to 3.2 mm glass (lid adds 3.5) | | | **132.75** | 132.4 |
| If the head's top is the ring (FIT-08 fix: wall top +0.3, ring +0.05) | | | **132.90 (132.70)** | - |
| Likely spread (RSS, lid band as ±2.05) | | | ±2.1 | ±4.1 |

---

## 7. The head: stack, pocket, boards

| Item | Nominal | Worst / note | Verdict | Check |
|---|---|---|---|---|
| Floor top to board underside | 12.4 (38.5 to 50.9) | brief 10.7: 12.0 with pad 0.5 + pack 10.0 + swell 1.5; here pad 1.0 (silicone 0.5 + plate 0.5) | changed, stated in D-2 | - |
| Room to swell, USE 62.0 × 40.5 × 10.0 (max) | 1.34 (tape counted) | 0.56 | short of 1.5 | P1 |
| Room to swell, Jauch 54.0 × 34.5 × 10.5 (UNCONFIRMED) | 0.84 | 0.06 | short of 1.0 | P2 |
| Pack corner to the wall (r 38.5) | USE 1.47; Jauch 6.46 | 63.1 longest USE-width pack with 1 mm | fits | P3 to P6 |
| RT2 pad stack (3 × 0.5) | 34 % squeeze (USE), 67 % (Jauch) | presses the pack | FIT-11 | P7, P8 |
| Cap flange to ring underside | 0.0 | ±0.8 | FIT-08 | B1 |
| LED (1.1) to ring underside (53.4) | 0.4 | 0.0 at worst (board +0.1, posts vs wall 0.3) | tight; 0.8 mm LEDs give 0.7 | - |
| Parts under the cap (0.9) to the cap (53.4), pressed 0.25 | 0.35 | ok | ok | - |
| USB-C overmould bottom to the notch bottom | 0.29 | -0.01 | FIT-40 | B8 |
| USB-C socket corners vs the wall | inside the 13.1 notch | never meet the wall | ok | B9 |
| Collar screw heads (top z 43.5) under J2, J3 (WAGO 4.5) and J1 (PH 5.5) | 2.9 / 2.9 / 1.9 | ok | ok | B13 |
| Collar screws M3 × 8: tip | z 32.5, full nut, flush with the boss | ok | ok | C3 |
| Top-ring screws M3 × 10: tip | z 42.85: 1.45 past the nut, 0.95 above the hole's bottom | ok | ok | C5 |
| Kidney slot at the middle / at the ends of a 6-circuit plug | 4.25 / 3.84 (9.2 plug) or 3.76 (10.0 plug) | 3.54 / 3.46 with the slot 0.3 small, plug 3.6 | FIT-22 | K1 |
| Head-board deflection under 10 N | 0.14 to 0.39 (est.) | leaves 1.0 (USE) and 0.45 (Jauch) above a new pack | ok, but not "0.22 at most" | D1 |

---

## 8. The fan board in the neck

| Item | Nominal | Worst / note | Verdict | Check |
|---|---|---|---|---|
| WAGO tops to the head floor (foil 0.1) | 0.40 | -0.15 (RSS 0.06) | FIT-06 | F1 |
| Thermal pad squeeze | 0 % | -10 to +10 % | FIT-07 | F2 |
| Sockets (3.4) to the hat flange top | 0.6 (27.6 vs 27.0) | 0.25 | ok | - |
| Thermostat (7.4 can, 3.6 to 3.8) to the board underside | 0.6 to 0.8 | 0.3 to 0.5 | ok for that body only | F7 |
| J4 / J6 against the pilasters (straight bodies) | +0.33 overlap / 0.08 clear | | FIT-01 | F3 |
| J7 corner against notch N1 | inside the notch by 0.39 | | FIT-20 | F4 |
| Washer (Ø7) on the 255 degree post to the terminal row | 0.28 | 0.08 with the board's float | tight | F5 |
| Terminal row corner radius | 24.31 (0.69 to the board edge) | | ok | F6 |
| Board in the bore | 1.0 per side | 0.4 per side | ok | - |
| M3 × 6 into the hat posts | 4.5 engaged of 5.5 | | ok | F11 |
| Pilaster sponge squeeze (sheet ±0.3 est., print ±0.3) | 38 % | 21 to 51 % | ok | F12 |
| Wire entries: motor leads rise in the slot 1.0 mm from J1's entry face | bend radius up to 5.3 if laid on the slot's +y side | fiddly | ok, say so in the guide | K8 |
| Thermostat leads between the 135 degree post and the boss | 2.75 radial, 4.0 high | two leads stacked | ok | - |
| Plug zone in front of each socket mouth | 6.0 | a 7.6 mm plug with about 3 mm inside the header stands 4.6 out, plus a 2 mm bend: 6.6 (est.) | tight; model it | - |

---

## 9. Drum, motor, hat, cup, wheel: clearances

| Pair | Nominal | Worst (mine) | Architecture | Verdict |
|---|---|---|---|---|
| Back plate to hat flange underside (r < 25.9) | 1.00 | 0.45 | 1.00 / 0.55 | below 0.5 (FIT-05) |
| Back plate to skin underside at r 40 (crown) | 0.76 | -0.34 (RSS 0.25) | not given | rub risk (FIT-05) |
| Hub-ring top and screw heads to the hat flange | 1.00 | 0.45; 0.15 if a head stands 0.3 proud in its printed countersink | - | (FIT-05, FIT-26) |
| Shroud lip to bellmouth, true least distance | 1.39 | -0.11 (RSS 0.66) | 1.94 / 1.09 | FIT-13 |
| Shroud underside to deck (r 31, z 12.0) / to M-E03 parts / at the tip | 1.81 / 1.85 / 2.50 | 0.71 / 0.75 / 1.40 | 2.50 / 2.00 | ok; text wrong (FIT-37) |
| Cup nose to guard top / shaft tip to guard top | 4.0 / 2.2 | 3.5 / 1.7 with 0.5 of shims; tip 1.0 with R6's longest stub 4.2 | 4.0 / 2.2 | ok |
| Bell to cup wall / to hat pocket (Flash 2004, Ø26.0) | 1.0 / 0.8 | 0.7 / 0.5 at R6's Ø26.6 | 1.0 / 0.8 | ok |
| Flash 1804 (Ø23.8) / T-Motor F2004 (Ø24.3) | 2.1 / 1.9 and 1.85 / 1.65 | | same | ok |
| Cup wall top (z 23.7) to hat flange | 1.8 | 1.6 | - | ok |
| Wheel tip to the column heads / to the exhaust probe / to the service channel | 7.6 / 7.0 / 9.5 | 7.0 / 6.4 / 8.9 | 7.6 / 7.0 | ok (noise risk R-6 stands) |
| M-E03 sockets outside the wheel tip | 3.0 | 2.4 | 3.0 | ok |
| Guard top to chimney top (3.0 / 4.2 mm glass) | 1.25 / 2.59 | 0.95 | 1.25 | ok |
| Hall element to magnet face | 3.55 | lid's own table | 3.55 | ok (brief 10.8: z 11.7 or lower) |
| Seam normal width / entry area | 3.715 / 13.04 | 11.22 at two prints' limits; arrival band 12.13 to 13.95 | 13.04 | FIT-14 |
| Column screw M3 × 14: tip to the blind end | 0.30 | -0.65 | - | FIT-17 (M3 × 12: 2.30 / 1.35) |

Motor spread (R6 section 10): H 12.8 to 13.8 is absorbed by the seat (brief 10.8: hat files at the nominal and ±0.2, ±0.4); the residual per motor (±0.1, est.) is in the stacks above. Bell OD to 26.6 and stub to 4.2 are inside the clearances. A motor over H 14.3 does not fit (R6).

---

## 10. The interface with the lower lid, dimension by dimension

Lid values from `P1_r2_lid_group.md` section 10 and brief 10.8 item 2 (binding for both definitions).

| Item | Lower lid | Architecture | Match |
|---|---|---|---|
| Hub top (axial seat reference) | z 3.7 ±0.2, flat, r 35.45 to 47.0 | 3.7; seat ribs to z 4.2 (0.5 above) | yes |
| Lugs | 90, 205, 330 degrees; 20 wide; r 47.5 to 55.5; z 3.0 to 4.2 | hook feet r 52.0 to 57.5 (3.5 of overlap), top z 2.95 | yes |
| Lock direction | **brief 10.8: counter-clockwise from above** | clockwise | **no (FIT-02)** |
| Space under the lugs | hook feet above z 1.5 inside r 54; flange z 0.27 at r 54, 1.23 at r 51 | feet z 1.95 (1.45 pressed) | yes, except pressed (FIT-42) |
| Load on the bayonet | 45 N (brief 10.8: shock 3, nylon at 130 C) | 15 N with factors 4.5 to 6.2 | restate (FIT-39) |
| Hooks on aluminium lugs | stainless or nylon, with a wear check (10.8) | nylon, no wear check | partly (FIT-39) |
| Drum foot | z 0.30 (10.8) | 0.30 | yes |
| Under-deck channel | deck underside z 10.2 outboard of r 38.5 | 10.2 outboard of r 38.6 (land to 38.6) | yes (0.1 change noted in 3.2) |
| Annulus | r 36.6 to 42.0, six ribs (tops z 3.2) at 30 + 60k degrees | sleeve tube r 36.0 to 37.2 above it, foot z 5.9 | yes |
| Fresh-air seal on the well rim | rim r 35.45 to 36.6 (1.15 wide), z 3.7; 10.8: foot and sponge on r 35.5 to 37.0 | sponge r 35.6 to 37.2 on a foot r 36.0 to 37.2: 0.6 backed | **no (FIT-12)** |
| Centring of the drum | not offered by the lid | none | **missing (FIT-12)** |
| Chimney | outer r 35.25, top z 8.25 (6.91 with 4.2 glass) | sponge 0.35 from it, tube 0.75, guard 1.25 above | yes, but it becomes the drum's stop (FIT-12) |
| Guard | z 9.5 to 10.0 (10.8); holes 2.5 or less over r 31 to 35 (10.8) | z 9.5 to 10.0; holes Ø4.0 | **holes no (FIT-15)** |
| Magnets / Hall | r 32.75, face z 8.15 at 270, 30, 150; Hall at r 32.75, z 11.7 or lower | Hall r 32.75, z 11.7, on the 270 degree line | yes |
| Carbon top face | z 6.25 | guard to carbon 3.25 | yes |
| Intake probe | 10.8: an M-E04 under the deck; lid: 2 mm or more off the hub | M-E04, sensor 3.9 above the flange outboard of r 48 | yes (but FIT-02) |
| Nothing touches the nut's collar, its band, or the glass | - | lowest drum parts: feet z 1.95 over the flange, skirt foot 4.8 above the glass at r 60 | yes |
| Head height | brief 10.9: head stays at 127.6 | 127.6 | yes |

---

## 11. The assembly order, step by step (architecture 6.4 and 6.5)

"Reach" means the tool named in the step can get to the screw with the parts present at that moment.

| Step | Can it be done as written? | Reach and tool | Problems found |
|---|---|---|---|
| A1 cup onto the bell, 2 × M2 × 3 | yes, if the bore takes the stub | 1.3 key from below, open | FIT-04 (anodised bore); FIT-35 (length before G1); the 1.3 key is not in BP-22 (FIT-30) |
| A2 leads through the wheel's hub, wheel onto the cup, 3 × M2 × 4 | yes | 1.3 key from above, beside the motor (screws at r 17, motor r 13) | FIT-16 (spigot fit), FIT-26 (countersunk in nylon) |
| A3 paste, leads through the hat's slot, motor into the hat, 4 × M2 | yes | 1.3 key from the boss top, open | screw length at G1 (as written) |
| A4 thermostat into its seat, foil tape; sealant in the lead slot | yes for the 7.4 can | - | FIT-19 (other bodies do not fit); let the slot's sealant cure before B5 puts the pad over it |
| B1 nuts into column heads and collar | yes | fingers / tweezers | FIT-28: the four head-post nuts are missing here or later |
| B2 sponge pads on the pilasters | yes | scissors, template | pads cut by hand must stay inside r 23.3 (FIT-01) |
| B3 exhaust probe into its rails, cable out of the skin hole | yes | tweezers | FIT-23 (plug against the channel's wall) |
| B4 motor group into the skin's opening, on the key, taped | yes, if the flange goes in | - | FIT-16 (flange in a printed hole, key) |
| B5 over onto M-X08, sealant bead round the flange, pad on the boss | yes | from inside the open neck | - |
| B6 exhaust cable into the groove and into the neck; drum cable's plug out | yes, tight | tweezers | FIT-22 (the 5-circuit plug passes the 2-wire cable in a 9.6 × 4.3 hole) |
| B7 board held over the neck: leads cut and pushed in; four sockets plugged | yes, with care | stripper, cutters; a small screwdriver for the WAGO buttons (not listed) | FIT-30; the exhaust cable (path 64 of 100) leaves about 30 mm to hold the board above the neck while J6 is plugged |
| B8 board down onto the posts, 3 × M3 × 6 | **no as defined**: J4 meets the 205 degree pilaster | 2.0 key from above, open | FIT-01, FIT-07, FIT-20 |
| B9 supply wires into J2 | yes | screwdriver for the button | FIT-30 |
| C1 foil tape; shell onto the collar; 4 × M3 × 8 with spacers | yes | 2.5 key straight down through the D-spaces (2.5 mm beside the posts) | FIT-43 (tape over the slots), FIT-22 (plugs through the kidney slot), FIT-18 (spacers) |
| C2 aerogel, silicone ring, plate; slot plugs | yes | scissors | FIT-41 (plate slots over printed ribs) |
| C3 supply wires into E1-J3, head cable into E1-J5, pack | yes for the USE pack; tight for the Jauch pack | screwdriver for the buttons | FIT-27, FIT-29 (wire lengths with the board held beside the head) |
| C4 pads on RT2, board on the posts, cap, ring, 4 × M3 × 10 | **the screws have no nuts** (FIT-28) | 2.0 key from the top | FIT-11, FIT-08, FIT-24 |
| D1 guard into its recess, sleeve onto its hooks, sponge ring | **probably not**: guard 0.05 per side in a printed recess | knife, template | FIT-03, FIT-34, FIT-12 |
| D2 Hall board into its pocket | yes, tight | - | FIT-33; FIT-38 (6.5 needs it on the bench) |
| D3 intake probe, 50 mm cable, sponge plug | yes | tweezers | FIT-02 (its place is swept by a lug under 10.8) |
| D4 plug the drum cable into J1, close the halves, 4 × M3 × 14 | yes, fiddly (the halves open about 30 mm on 36 mm of slack) | 2.0 key from below; screw heads 8 degrees or more from the hook feet | FIT-17 (screw length), FIT-23, FIT-22; with the hooks mirrored for 10.8 the 8 degree rule must be checked again |
| D5 slack back into the neck through the neck hole; tape | yes, blind | tweezers | FIT-21 (seal the skin hole first) |
| D6 drum onto the lid, press, turn | **no under 10.8's direction** | hands | FIT-02, FIT-12 |
| 6.5 balancing with the lower drum off | yes, with a spare Hall board | - | FIT-38 |

**Can it be taken apart again?**
- **The wheel:** yes, without opening the head. Lid off the hub (turn), 4 × M3 × 14, lower drum off (unplug M-E03 J1 through the 30 mm gap), 2 × M2 in the bell face (1.3 key, medium threadlocker): the cup and wheel slide off the shaft stub, balance weights and all. They go back on the same bore and screws. The architecture does not say this; the guide should.
- **The head with the lid assembled:** yes, four screws from the top; BOOT and RESET are then reachable.
- **The pack:** yes: top ring, lift the board on its cables, unplug.
- **Motor or thermostat:** head off (4 + 4 screws), fan board off (3 screws, the four plugs, five wires out with the WAGO buttons pressed), lower drum off, the flange's sealant bead cut; the hat then comes out downward. Possible, about 30 minutes (est.).

**Soldering, crimping, tools:** nothing in the normal build is soldered or crimped, except possibly the Jauch pack (FIT-27). The fall-back speed controller needs six solder joints (stated, D-22). Tools missing from the lists: FIT-30.

---

## 12. Made parts against R1 section 6 and the brief's material rulings

| Part | Process / material (brief 10.5, 10.7, 10.8) | Walls (R1) | Gaps and fits (R1) | Holes, threads, tool reach | Verdict |
|---|---|---|---|---|---|
| M-FW01 lower drum | MJF PA12 (10.5 item 4: yes) | seam lip "as printed" (ruling 8.13); hooks 1.0; service channel lips 0.5 (under 1.0) | hooks class M (0.6) to the lugs: yes; guard recess 0.05 per side: **no** (FIT-03); Hall pocket 0.2 (FIT-33) | M3 Ø3.5: yes; screw heads reachable from below | FIT-03, FIT-13, FIT-14, FIT-17 |
| M-F01 inlet guard | laser 304, 0.5 | webs 0.8 ≥ thickness: yes | - | holes Ø4.0 ≥ thickness; **10.8 asks 2.5 over r 31 to 35** | FIT-15 |
| M-F02 inlet sleeve | MJF PA12 | tube 1.2, flange 1.0: yes | snap hooks class S | - | FIT-12 |
| M-T01 drum top and neck | MJF PA12 | skin 1.5, neck 2.0: yes; column-head nut walls 1.0 (0.7 at -0.3); snap bumps 0.2 to 0.3 (under the 0.3 to 0.5 smallest feature) | hat opening 0.15 per side to a machined part (FIT-16); key 0.1 per side | nut pockets 5.8 AF, depth nut + 0.3 to 0.5: yes; 2.5 and 2.0 keys reach | FIT-16, FIT-21, FIT-25 |
| M-T02 hat | JLCCNC 6061, black anodise (10.8: Type II; remark NO bead blasting) | boss wall 1.2, flange 1.5: yes (metal 0.8); countersink to centre-relief web 0.5 at the surface | flange in a printed hole (FIT-16) | M3 × 5.5 goes through the flange (FIT-36); tapped holes to be masked (FIT-04) | FIT-04, FIT-07, FIT-16, FIT-36 |
| M-FW02, M-FW02b wheels | MJF PA12 | blades 1.2, back plate 1.0, shroud 1.0: yes | bore on spigot 0.15 per side (FIT-16) | countersunk M2 in nylon (FIT-26) | FIT-05, FIT-16, FIT-26 |
| M-FW03 hub cup | JLCCNC 6061, clear anodise | wall 1.0: yes | **H7 bore after anodise (FIT-04)** | countersinks notch the bore (FIT-35) | FIT-04 |
| M-G01 head shell | MJF PA12 (10.5 item 4: yes) | wall 1.5, floor 1.0 at the recess: yes; **post side walls 0.6** | pocket class K (0.5): yes | M3 Ø3.5; 2.5 key reaches the collar screws (2.5 mm beside the posts) | FIT-18, FIT-25, FIT-28 |
| M-G02 top ring, light ring | JLCCNC polycarbonate, frosted (10.7: PC or white nylon, not acrylic: yes) | **1.2, bosses 0.9, spigot 0.6 (R1 6.3: 1.5)** | held at the wall and at the bosses (FIT-24) | counterbores Ø6.2 for ISO 7380 heads (Ø5.7): yes | FIT-24 |
| M-G03 button cap | MJF PA12 | **pocket roof 0.5, flange 0.5** | **0.3 per side for a moving part (R1: 0.6)** | - | FIT-08, FIT-25 |
| M-G05 spreader plate | laser 5052, 0.5 | yes | slots 1.4 on printed ribs (FIT-41) | - | FIT-41 |
| M-E01 to M-E04 boards | JLCPCB | M-E04 neck 2.0 wide: fine for routing (est.) | Hall board in its pocket (FIT-33) | sockets and pads: FIT-01, FIT-20, FIT-31, FIT-32 | see findings |
| M-X08, M-X09, M-X10 tools | MJF / 6061 | - | - | - | no finding |

Brief 10.5 item 4 ("metal spacers under every screw that is loaded while hot"): the head-floor screws have them (FIT-18 about their length); **the four column screws and the three wheel screws do not** (FIT-17, FIT-26). The fan-board screws go into aluminium: no spacer needed. The top-ring screws carry no lid load.

---

## 13. Bought parts against the research

| Part | In the architecture | Real part in | Fit-relevant gap |
|---|---|---|---|
| BP-50 Flash 2004, BP-51 Flash 1804 | 26.0 / 23.8 × 16.5, 4 × M2 base, T-mount | R6 4.1, 4.2 | H, stub, hole patterns, lead exit UNCONFIRMED until G1 (stated) |
| BP-52 Jauch LP103450JH | 54.0 × 34.5 × 10.5, bare wires 70 mm | R7 8.3 (size "103450 class", drawing not seen) | lead gauge not known: FIT-27; 10.5 leaves 0.84 to swell: FIT-10 |
| BP-53 USE-104060-3K-PCBJST | 62.0 × 40.5 × 10.0, PH plug | R7 3 | whether 62.0 includes the protection board: UNCONFIRMED (R7); lead slack FIT-29 |
| BP-12 KSD9700, 130 C, metal can 20 × 7.4 × 3.6, 150 mm leads | | R8 3.11 (Rui Chi can 20 × 7.4 × 3.6; envelope 20.5 × 10.0 × 4.2; listings show 70 mm leads) | FIT-19; 150 mm leads are not needed now (the leads are cut to about 70 mm) |
| WAGO 2060-452 / -453 | E1-J2, E1-J3 two-pole; E2-J1 to J3 three-pole | R8 3.1 (7.9 / 11.9 × 4.5 × 13.1; 24 to 18 AWG; strip 7 to 9; button pressed for stranded wire) | R8 recommends the three-pole in all places (two-pole: 150 in stock); push-button step missing (FIT-30) |
| PicoBlade 53261 headers and 15134 cables | 3.4 tall, 4.2 deep | R8 3.3 (3-pole 8.9 × 4.2 × 3.40; cables [recalled]) | plug sizes estimated (U-5): FIT-22, FIT-23 |
| GCT USB4105-GF-A | under the board edge | R8 3.4 (3.31 tall, stakes flush with a 1.0 board top) | FIT-40 |
| TS-1187A-B-A-B | 1.5 tall, 0.25 travel | R8 3.5 (1.5 tall; travel "0.15 ± 0.05" in one listing, UNCONFIRMED) | FIT-08 |
| JST S2B-PH-SM4-TB | 5.5 tall | R8 3.2 | FIT-40 (room to the wall) |
| BP-30 thermal pad 0.5 | on the boss | first architecture (BP-30), not in R2's list | squeeze FIT-07 |
| BP-42 silicone sponge 3.2 | seal ring, pilaster pads, plugs | earlier CAD notes (product, rating and force UNCONFIRMED) | sheet thickness spread drives FIT-12 |
| BP-56 aerogel sheet 1.0 | disc in the floor recess | **no research source** (no product, no thickness tolerance) | thickness drives FIT-10 |
| BP-57 silicone sheet 0.5, BP-58 spacers Ø5 × 3.0 | | generic | FIT-18 |
| BP-59 M2 countersunk | × 3, × 3.5, × 4 (and × 4.5 in 3.4) | not in R2 | FIT-35 |
| BP-22 tools | "hex keys 1.3, 2.0 and 2.5" in 6.1 | R2 BP-22 lists 2.0 and 2.5 keys and screwdrivers | FIT-30 |

---

## 14. Counts, and what could still be removed

| Count | Mine | Architecture |
|---|---|---|
| Made designs (wheel B a spare design) / pieces fitted / tools | 16 / 16 / 3 | 16 / 16 / 3 |
| M3 screws / captive M3 nuts | 15 / 12 (8 of them in the steps) | 15 / 12 |
| M2 screws | 9 | 9 |
| Washers / steel spacers | 7 / 4 | not counted |
| Plugs pushed in by the steps | **10** (B7 also plugs the 300 mm probe cable) | 9 |
| Wire ends into push-in terminals | 9 (+2 with the Jauch pack, +2 for the bench supply) | 9 |
| Solder joints / crimps | 0 / 0 (unless FIT-27) | 0 / 0 |

**Could still be removed** (each saves a part or a step; none is needed for the first order):
1. The 300 mm probe cable in the normal build: fit it only for tests (one plug and a coil of cable fewer in the neck).
2. One of the two pack connectors on the head board (E1-J1 or E1-J2): only one is ever used. If the Jauch pack's leads turn out to be 26 AWG (FIT-27), E1-J2 is of no use anyway.
3. The silicone ring and the spreader plate could be one laser-cut aluminium plate standing on three printed lands (also cures FIT-10's stack spread).
4. The inlet sleeve M-F02 could be printed as part of the lower drum if the guard is clipped in from below by the six pips (one part and one sealant joint fewer); this needs the centring of FIT-12 to be on the hooks, not on the sleeve.
5. The four head-floor washers, if the spacers are flanged (FIT-18).

---

## 15. Numbers I recomputed and found right

- The layer heights add to **127.6 mm** (head top z 54.6); the head is 17.6 tall (H1).
- The author's own worst-case chain does add to **133.0** (H3); with the 3.0 to 3.2 mm glass the lid adds 3.5.
- Pack corners: **1.47 mm** to the wall (USE), **6.46** (Jauch); pocket corner 0.78; the longest 40.5 mm wide pack with 1 mm spare is **63.1** (P3 to P6, as R7).
- Kidney slot **4.25** wide at the middle, **3.84** at ±4.6 (the document's 9.2 mm plug).
- Fan board: terminal row corner radius **24.31** on a Ø50 board (0.69 to the edge); a Ø44 board cannot take it (24.31 > 21.5); board 1.0 per side in the Ø52 bore.
- Screws: fan board M3 × 6 engages **4.5** of 5.5; collar M3 × 8 ends at z **32.5**, through the whole nut; top ring M3 × 10 ends at z **42.85**, 1.45 past the nut and 0.95 above the hole's bottom; collar nut roof **1.6**.
- Motor stack: bell face **z 15.2**, nose **14.0**, shaft tip **12.2**, seat **28.7** for H 13.5 (ceiling 1.8); bell to cup / pocket **1.0 / 0.8** (Flash 2004), **2.1 / 1.9** (Flash 1804), **1.85 / 1.65** (T-Motor); the T-Motor's seat is 0.3 too high.
- Balance: 0.2 g·mm at r 24 is **8.3 mg**; 1 g·mm at 9,000 rpm is **0.89 N**.
- Seam: normal width **3.715**, entry **13.04**, at r 58.5 **13.66**, exit **14.36** cm² (as V4); wheel eye net of the cup **14.17** cm² (V4 13.19).
- Columns: heads end **0.47** inboard of the seam entry, **7.6** from the wheel tip (stubs 8.5); spans 85, 100, 85, 90 degrees; every screw head 8 degrees or more from a hook foot with the hooks as drawn.
- Service channel at **t +14.5** (285.8 degrees on r 52.5); M-E03 J1 top z **14.9**, **3.0** outside the wheel tip; exhaust probe **7.0** from the tip.
- Lug sweep with the architecture's clockwise lock: **50 to 100, 165 to 215, 290 to 340** degrees: clear of the intake probe (the problem is only the 10.8 direction).
- Pilaster sponge squeeze 28 to 47 % at the sheet's nominal thickness (21 to 51 % with ±0.3 on the sheet).
- Head-board posts clear of the LEDs: every LED 15 degrees or more from a post; ring bosses 5.3 mm from the nearest LED.
- Collar screw heads under the head board's tall parts: 2.9 mm (WAGO), 1.9 mm (PH).
- Counts: 16 / 16 / 3 designs, 15 M3, 12 nuts, 9 M2, 9 wire ends.

---

## 16. Not checked here, or open

- PicoBlade plug and header sizes, the WAGO entry height, the TS-1187A travel and height spread, the USE pack's lead exit, the Jauch pack's drawing: all UNCONFIRMED in the sources; the findings that depend on them (FIT-08, FIT-22, FIT-23, FIT-27, FIT-40) are marked as estimates.
- The M-E04 rails (their clearances are not given in the architecture) and the probe boards' snap bumps.
- Board-level layouts (routing, keep-outs) beyond the fixed positions of 5.2 and 5.3; the board job's DRC covers them.
- Heat, flow and electrical numbers, except where a fit decides them (FIT-06, FIT-07, FIT-21).
- The board deflection under 10 N is bracketed by two plate formulas (D1), not computed for the real round board on four clamped posts.
- The 3D sweeps of each part into place (brief 4.3) are the CAD job's: this check found the planar and axial conflicts only.
