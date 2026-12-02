# P1 CAD package, revision 2: interfaces

**Review (28 November 2026, late; single review, corrections by the reviewer, no second check):** `review/REVIEW.md`. It changes: fan board J5 link plug and J3 wire link modelled (brief 10.13 item 1); M-T01 skin relief 0.30 over the wheel (r 26.2-40.8, flat z 25.56) and crush ribs from z 25.56; pack - wire route and the head board's fitting order (board tilted 60 deg on its back edge); carbon plug = two 67 mm pad discs, coring jig M-X04 not ordered; no M2 nut fall-back on M-FW03; ruler check on the button cap. Open before ordering: motor screw pattern (hat, hub cup), Jauch wire gauge (pack).

## Round r4: twist-lock, fresh-air inlet and drum columns (30 November / 1 December 2026; brief 10.17, 10.18 item 3, 10.28, 10.32, 10.33, 10.36, 10.37; package "joint": `lid_hub_nut.py` (hub, G1), `puck_drum.py`, `puck_top.py`, `lid_tools.spanner()`)

Definition `proto/docs/r4/R4_joint.md` rev B (closed) with `R4_joint_closing.md`; the collar inserts from `R4_head.md` rev B section 7
(closed) and brief 10.31 item 6. Parameters `params_r4_joint.py` (`P["r4_joint"]`; the r3 keys are not overridden). Checks
`r4_checks_joint.py` (`out/r4_checks_joint.txt`), hand-over `proto/docs/r4/HANDOVER_joint.md` (section 9: the corrections after
`joint_check.md` and `joint_geometry_audit.md`). Numbers below are measured on the solids (nominal; mm, cm2).

| Interface | Parts (package) | Numbers |
|---|---|---|
| Twist-lock seat | hub M-H01 lugs on the lower drum M-FW01 feet | lug 3.00 (z 5.3-8.3) on foot 3.00 (z 2.3-5.3): the hard seat, 52.7 / 40.2 / 40.2 mm2; lug top to ring beam 0.40; lug end to thick wall 0.50; foot end to post 0.60; turn 30 deg clockwise to lock; can be set down only at 28-32 deg from locked |
| Stop | lug stop flank (R0.3 edges) on the drum's stop block (from r 54.2, R1.0 at the wall) | 9.4 mm2 per block; 5 N m on one block 9.4 MPa (limit 12) |
| Detent and down-stop | ball plungers BP-72 (85015A46, data UNCONFIRMED) in the drum's bosses on the hub's tongues | body end 0.0875 over the tongue locked; ball pushed in 0.59 at rest on the 15 deg flank, 0.71 on the track; boss face 0.80 over the track; boss to post 0.80 |
| Sideways location | hub register (well rim dia 72.50 0/-0.05) in the pilot sleeve M-F02 bore (dia 72.60 +0.05/0) | 0.05 to 0.10 radial (0.050 modelled); skirt end 1.0 over the rib tops; shoulder 0.9 over the well rim |
| Pilot sleeve in the drum | M-F02 on the drum's land and catches | rim 0.80 round the land r 38.6 (0.10), RTV108 bed; catches 1.0 under the flange (0.05); three notches 6.6 wide pass the catches, then turned 60 deg |
| Pilot sleeve to the cartridge cap | M-F02 over M-C01's chimney (cartridge package) | 0.55; the chimney's 1.0 x 30 deg lead-in is the cartridge's (brief 10.32 item 7) |
| Drum halves | lower drum M-FW01 and drum top M-T01: 4 columns at r 51.2 (40, 125, 225, 310 deg) | joint face z 17.0; M3 x 8 SHCS 91292A112 (18-8) from below, head 0.1 under the deck; flanged sleeve M-S01 (flange 0.80 on 0.40 RTV under the pocket floor z 14.5, barrel 5.00 0/-0.05) into a brass insert BP-70 94459A130 flush with the column end: steel on brass only (sleeve 0.40 longer than nylon + flange); the barrels gripped by 3 crush ribs per hole (tips dia 4.60: 0.18 to 0.21 per side nominal, 0.03 to 0.36 with MJF +-0.3): no free play |
| Drum top to the fan wheel | M-T01 over M-FW02 (puck_fan) | inside of M-T01 as r3 (0.30 relief r 26.2-40.8, flat z 25.56): see row J25a (r3 1.46 nominal) |
| Drum top to the head | collar of M-T01 under the head's base M-G01 (head package) | collar top z 37.0; 4 x BP-70 94459A130 flush at the collar top at (+-16.0, +-26.5), holes dia 4.0 x 5.0, lobes to z 30.8 (1.20 of nylon under each hole, 2.25 round it); the head's M3 x 8 screws engage 3.64. Top raised 0.3 between r 31.5 and 36 (out by r 38) under the head: finger room 8 high to r 31.5 less 0.3 |
| Inlet | hub, G1 (black sheet r 50.0-53.7), glass, drum skirt | nothing of hub or drum at r 54-60 below z 2.3; hub 1.42 from the glass outside r 53.7; skirt edge z 0.30 (shadow gap 19.51, under-skirt 18.47 unchanged) |
| Fresh-air flow | hub, pilot sleeve, drum | under-deck at r 43 (its narrow place) 17.42 (named 17.15); annulus entry beside the sleeve 12.18 (-1.9 % of 12.41, brief 10.37 item 5c); hub annulus 12.84 (-0.4 %) |
| Hub spanner | M-X06a on the hub | lies on the relieved flange at z 2.10 (three seats), bears 2.0 on the posts' flanks; turned 3 deg it binds; fits one way only |
| Height | - | unchanged: 127.60 nominal, 132.50 at the worst with the design glass (`python3 params.py`) |

**For the integration engineer (exact changes, also in HANDOVER_joint.md section 5 and 9.3):** `part_style.py`: G1 black sheet, the
BP-70 inserts brass, M-F02 `pilot-sleeve` black aluminium, M-F04 black PA12, BP-72 steel, M-X10 black PA12; `checks.py` ALLOWED:
(`M-S01:column-sleeve`, `M-FW01:lower-drum`) crush ribs on the barrels, (`M-F04:plunger-plugs`, `M-FW01:lower-drum`) plug ribs in the
hole's threaded top; `revision.py` r4: M-X10 new (practice block, order 2); `order.py` / drawings: rows of this package updated by
F-joint (see HANDOVER_joint.md 9.5).

## Round r4: head (30 November 2026; brief 10.19, 10.31, 10.35, 10.38, 10.40; package "head": `puck_head.py`, `harness.py`, `params_r4_head.py` P["r4_head"])

Definitions `proto/docs/r4/R4_head.md` and `R4_head_light_port.md` rev B; checks `r4_checks_head.py` (`out/r4_checks_head.txt`); hand-over
`proto/docs/r4/HANDOVER_head.md` (section 9: the corrections after the independent check `head_check.md` and the geometry audit
`head_geometry_audit.md`). Parts: M-G01 base (order 2), M-G09 latch bolt (new), M-G02 cap, M-G03 TPU button, M-G06 light tray with floor sheet
and pads, M-G08 window segments (new), M-G07 USB cover, M-G05 spreader plate (issue C), M-S02, BP-56 sponge disc, BP-57, BP-16, BP-71, BP-59.
Deleted: the r3 light arcs, cap screws, post nuts, button cap, aerogel disc, the rev B release hole in the foot and the cap's snap lips.

| Interface | With | Numbers (measured on the solids unless "calc" or "est.") |
|---|---|---|
| Base on the drum top's collar | package "joint" (`puck_top.py` M-T01, BP-70 inserts 94459A130) | four BP-16 = McMaster 91292A112 M3 x 8 socket heads with 93475A210 washers at (+-16.0, +-26.5) through M-S02 spacers (2.95) into the collar's inserts: 3.64 of thread, tip 1.36 over the hole's floor z 32.00 (HEAD-M22); base underside z 37.0 inside r 35.6, foot underside z 36.5 outside (0.4 clear of the collar's edge r 35.2); no overlap with M-T01 (HEAD-OV1); finger room under the foot 9.40 at r 36 (the drum top's skin is 0.3 higher there, brief 10.36: HEAD-M24 limit 9.2). Built against the collar as committed: no mismatch found |
| Head board M-E01 on the posts | package "boards" (`boards.py`, `board_models.py`; white mask, 18 white LEDs) | board underside z 50.90 on four posts (+-24.7, +-24.7) with BP-71 = 94459A120 M2 inserts; BP-59 = 92125A052 M2 x 6 flat heads through the tray's lugs and the board: 3.75 of thread, heads 0.05 under the lug tops (HEAD-M19); cap 0.50 to L1, 0.5 to the LEDs (HEAD-M13); tray 0.39 to the nearest part (LP-01); button 0.15 to SW1 (HEAD-M16) and 0.30 to Q4/Q5/Q7 at their 1.1 largest height (HEAD-M17); base 0.30 to J3; heights of brief 10.26 item 3 used. **The floor sheet's 85 part windows are read from the board model** (`puck_head.sheet_windows_from_board`; row LP-21 fails if the board changes: then `python3 puck_head.py --sheet-windows`) |
| USB-C socket J4 in the shroud | package "boards" | window follows the shell's stadium 0.15 off at the sides and below, brow 0.05 over the shell (LP-13); the board lowered 1.2 toward the cook and slid back: 0 overlap at every step; open port ray test: 0 lines to U1 or any part, 0.02 to 0.03 % of the lines to the bare board through the sliding gaps, all at abs(x) 3.6 or less (LP-16, HEAD-F3); marker strip on the board's edge and underside 10 mm wide (x -5 to 5) |
| Wires | `harness.py` (this package) | supply wire "+" 0.104 from the shroud's cheek (the +x cheek starts at y 29.1, behind the wire's entry into J3 at (6.1, 28.15, 48.65): HEAD-F11b); pack wires rest on the base (0 gap, no overlap); head cable 0.82 from the base. `harness.py` is unchanged |
| Cap's lock | this package | four keys 54.5 / 131 / 229 / 305.5 deg, hooked overlap 1.15 (HEAD-M06), cone 20.0 deg (HEAD-M33), lip on key 0.012 (HEAD-M07), bearing 0.75 x 8 = 6.0 mm2 a key (R0.5 key root, lip relieved); bolt flanks 0.15, bolt first by 0.3 deg (HEAD-M34); released through the dia 2.0 pinhole at 180 deg, z 45.15 (HEAD-M12c, d); one way only (HEAD-M10); four crush lands behind the pads, 0.10 into their faces in the last 1.95 deg of the turn: sideways play 0.00 (HEAD-F9a-d; was 0.30, brief 10.44 item 2); the cap's grip ribs make it dia 80.5 at z 40-51 (HEAD-F12a) |
| Height | the whole lid (brief 10.15) | cap top z 54.60 = 127.60 above the seat plane (HEAD-M01); `python3 params.py`: nominal 127.60; its worst case 133.226 is still the r3 stack (the r4 head stack of R4_head 2 gives 132.80 with the design glass: integration, F15) |
| Shared files (integration) | `part_style.py`, `revision.py`, `puck_checks.py`, `fits.PROCESS`, `params.py`, `export.py` | exact changes: `HANDOVER_head.md` section 5 and section 9.4 (names and colours of M-G09, M-G03 button, M-G06 light-tray, M-G08, BP-71, BP-59 tray-screws, BP-56 sponge; revision entries incl. M-G05 issue C; the BP-59 / BP-71 rows of `puck_checks.py`; FDM_PETG / FDM_TPU in `fits.PROCESS` (HG-13); one BP number per bought screw (HG-15); the r4 head stack in `params.py` (F15)) |

## Round r4: cartridge (30 November 2026; brief 10.16, 10.29, 10.32 item 7, 10.34, 10.39; package "cart": `lid_cartridge.py`, `lid_basket.py`, `lid_tools.py`)

Definition `proto/docs/r4/R4_cartridge.md` and `R4_cartridge_use.md` rev B; checks `r4_checks_cart.py` (`out/r4_checks_cart.txt`);
hand-over `proto/docs/r4/HANDOVER_cart.md`; independent check `proto/docs/r4/cart_check.md` and geometry audit
`proto/docs/r4/cart_geometry_audit.md`, both corrected (F-cart). Parts: M-C10 frame, M-C11 top grid, G11 lip, BP-05 pack, BP-06 honeycomb +
two cloth discs (new); M-C01 cap (lead-in, thicker neck), M-K01 basket (hook band), S4 pads (r 73.6) changed; M-C04, G7, G8, the carbon plug and
M-X04a/b deleted; tools M-X01, M-X02c changed, M-X08, M-X09 new. No fastener in this package.

| Interface | With | Numbers (measured on the solids unless "calc") |
|---|---|---|
| Drum's pilot sleeve onto the cap's chimney | package "joint" (M-F02, `puck_drum.py`) | chimney top z 8.25, outside dia 70.50; lead-in 1.0 axial x 30 deg (0.58 radial), top land r 33.75 to 34.67 (row LI-1). The sleeve lowered 1.0 to 1.5 off centre in 8 directions always lands on the 30 deg face (cart_check, `check/cart/vc_pilot.txt`). Cap = r3 less 61.7 mm3 at the lead-in plus 0.3 on the neck's outer face (rows LI-2, FX-1a) |
| Cap on the clamp nut and hub | package "joint" (M-H02, M-H01, G1) | the cap hangs on the nut as in r3 (turned with it, 5 deg); its neck change lies at r 71.2 to 71.5, z -20.4 to -21.4, under the nozzle ring, away from the nut and hub (rows FX-1e). Cartridge parts to the nut 2.25, to the hub 2.20 (cart_check) |
| Nozzle ring and pads | M-C02, S4 (this package) | the ring's down stop (flat z -20.4) unchanged; pads drawn on r 73.6 (r3 73.3), squeezed 1.0, inner face 0.1 outside the neck's root tangent r 72.0 (row FX-1d); cap to ring overlap 0 (row FX-1c) |
| Glass | M-D01 (package "rim") | the cartridge and basket touch nothing of the glass; the nozzle ring's ribs on the glass as r3; cap to glass row FX-1e |
| Air path, clean side | head and fan (packages "joint", "head") | carbon face 32.67 cm2 (r3 33.65, -2.9 %, ruled 10.29 item 5); plenum entry net of spokes AND clean pitch beads: rows K12a/b/c (see the hand-over: two figures wait for the lead, cart_check F4); basket slots 12.89 cm2 unchanged (the smallest section of the branch) |
| Basket on the cap | M-K01, S5 (this package) | basket = r3 + the hook band (row K17); band dia 150.60 x 2.0, 3.0 under the cap's shoulder (HB-1, HB-2); flange of M-C10 on the ledge 1.50, tabs 1.1 cold from the ledge's edge with the R0.5 root (K10a) |
| Height | the whole lid (brief 10.15) | the cartridge is in no stack: `params.py` nominal 127.60 (row H-1) |
| Order and purchase (not this package's files) | order package, purchase list | M-C10 and M-C11: JLC3DP MJF PA12 natural grey (undyed), 4 each; M-C01 and M-K01: drawing issue C (lead-in, bore 67.50 +0.10/0, neck dia 143.0, roof 0.60 "confirm"; band dia 150.60); M-X01, M-X08, M-X09 home prints; media, DOWSIL 748, honeycomb dia 64.0 x 15.5, cloth, 0.8 silicone sheet: purchase list lines (documents job) |
| Shared files (integration) | `part_style.py`, `revision.py`, `checks.py` L12/L14/L16 and the carbon-face row, `lid_checks.py` flow rows, `fits.PROCESS` "FDM" | exact changes: `HANDOVER_cart.md` section 7 (and its r4 corrections section); `revision.py` r4 entries also rename the drawings' `_r3` files and give the title block "r4 / issue C"; then re-run `python3 lid_drawings.py M-C01 M-K01` |

## Round r4: rim (30 November 2026; brief 10.18 item 2, 10.23, 10.30; package "rim": `lid_rim.py`, `lid_glass.py`)

Definition `proto/docs/r4/R4_rim.md` rev B; checks `r4_checks_rim.py` (63 rows); hand-over `proto/docs/r4/HANDOVER_rim.md`; independent
check `proto/docs/r4/rim_check.md` and geometry audit `proto/docs/r4/rim_geometry_audit.md`, both corrected. Parts: M-D02 seat ring and
M-D05 top ring changed, BP-17 = 12 x McMaster-Carr 92125A128 from below, S1 opaque red and bonded last; S2, S3, S2b and the glass M-D01
unchanged (boolean difference against r3: 0.000 mm3).

| Interface | With | Numbers (measured on the solids) |
|---|---|---|
| Glass on its seat | M-D01 glass (same package), S2, S3 | unchanged from r3: glass to top ring 2.049 nominal, 0.863 least over the 11 glass cases of lid_checks L1 (rule 0.40); S2 squeeze 1.6 to 1.55; tube squeeze 1.6 |
| Pan seal | the pan (10 to 12.5 in) | unchanged: seat plane z -73.000 (S1 underside), S1 r 124.5 to 163.0, 2.0 thick; S1 covers all 12 countersink mouths (r 144.75 to 151.55) |
| Height | the whole lid (brief 10.15) | the rim adds nothing: seat plane -73.000, rim top -59.320 as r3; `params.py` nominal 127.60 |
| Hub, nut, cartridge, basket | packages "joint" and "cart" | no contact: their largest extent from the axis is r 75.9, the rim starts at r 123.0 (RIM-N2: common volume 0). Their only link to the rim is through the glass |
| Twelve screws | BP-17, 92125A128 (`bought/fasteners.py`) | from below through dia 3.4 holes and dia 6.8 countersinks in M-D02 into blind M3-6H in M-D05's bosses; head 0.20 under (0.07 to 0.26); 4.60 engaged (4.05 least); 0.4 to 0.6 N m; touch only M-D05 (11.02 mm3 thread overlap, all inside dia 3.0) |
| Purchase list (not this package's file) | order package | BP-17 = McMaster-Carr 92125A128, 1 pack of 100; line 12 = opaque red (or black) silicone sheet 2.0, 200 C or more, food grade wanted, 350 x 350 or larger, QUANTITY 2 (rim_check F2; row RIM-35 waits for it) |
| Assembly guide (not this package's file) | `proto/guide/ASSEMBLY.md`, `CLEANING.md` | R4_rim sections 6.1 to 6.4 as written (grip by the key's short arm, bank card, paper strip, step 7b+, tape tick, sealant rings, board 340 mm and 4 to 5 kg, spare ring, drain upside down for five seconds); add "on gas, aim for the lower end of the grip" (rim_check F6). Row RIM-36 waits for it |
| Shared files (integration) | `lid_checks.py` L7, `checks.py` ALLOWED / KEYS, `part_style.py`, `revision.py` | exact changes in HANDOVER_rim.md section 7; `revision.py` r4 entries also make the drawings' title block say r4 / issue C and rename `_r2` / `_r3` files; then re-run `python3 lid_drawings.py M-D02 M-D05` |

## Round r4: circuit boards in the model (30 November 2026; brief 10.20; package "boards")

The two boards are drawn part by part (`board_models.py`, `board_artwork.py`, `boards.py`); nothing of their outlines, holes,
heights or positions changed (brief 10.20 item 3). Interfaces to the neighbouring packages, with the numbers they must design to
(measured on the solids, `r4_checks_boards.py`; maximum heights from the package drawings, `board_models.H_MAX`):

| Interface | Neighbour (owner) | Numbers | State with the r3 neighbours |
|---|---|---|---|
| Head board top face under the cap / light ring / button | puck_head (head package) | board top z 51.90. Largest heights above it: SW1 1.50 (centre; the button rests on its actuator, z 53.40), L1 1.20 at x -10.5, y 22.7 (box 2.5 x 2.0), 18 LEDs 1.10 (allowance, UNCONFIRMED) on r 36.10 (placement file), SC-70 transistors 1.10, VSON Q1 / Q2 1.05, U2 / U3 1.00, all others 0.90 or less. Every part above must clear each by **0.2 or more** at these heights | **OPEN:** L1 touches the r3 cap (0.000); LEDs 0.10 to the light arcs; Q10, Q13 0.10, Q1 0.15, Q8 0.165 (rows BRD-60). The r4 head must clear them (e.g. underside z 53.5 over L1, or a local pocket 0.4 deep) |
| Head board underside over the pack | puck_head / pack | only RT2 and TH1 (0.35) within abs(y) < 21.9 | ok (0.49 to the pack) |
| USB-C socket J4 (head's USB port and shroud, brief 10.19 item 4) | puck_head | shell 8.94 wide, 3.31 high, y 30.60 to 37.95, mouth at +y; the stakes are inside the shell's plan outline (x 4.0 to 4.4 each side, 0.3 high), so a shroud may come to 0.2 of the shell | r3 closed cover's stopper 0.03 from the shell |
| Vertical PicoBlade J5 (head cable) | harness / BP-54 (puck package) | socket box x 6.59 to 10.79, y -34.63 to -21.97, z 46.20 to 50.90; plug cavity centred, 3.8 x 11.5, 3.0 deep from the mouth (z 46.20) | **OPEN:** the r3 plug is 0.20 off centre in x and overlaps the socket wall by 0.57 mm3 (BRD-51) |
| WAGO J2 / J3 (head) wire entries | harness (puck package) | entries in the -x / +x face, hole dia 1.6 at 2.0 above the board face, poles split evenly over the released box | **OPEN:** the two supply-wire ends of J3 sit 0.28 / 0.49 off the entries in y and 0.55 low (BRD-51) |
| Fan board on the hat | puck_fan / puck_top | underside z 30.60 on the hat's thermal pad; bare gold ring r 4.0 to 14.5; underside parts only on r 15.5 to 24.3, 1.60 tall at most | ok (contacts only with the hat, the pad, its screws and the J3 wire link: BRD-52) |
| Fan board top face in the neck | puck_top | 4.5 free above the board; tallest WAGO 4.50, L1 2.80 | ok |
| Board STEP files | integration | `proto/pcb/for_cad/P1_M-E0x_*_r4.step`, and `export.py` now writes `out/step/P1_M-E01_*`, `P1_M-E02_*` in colours (one named child per placed part) | - |

## Revision 3 (28 November 2026, evening): the simplified design of brief 10.12. Read this first; it wins over the text below.

- **Boards: two.** Head board M-E01 and fan board M-E02, placed from their released STEP files by their outline notes. The Hall
  board M-E03 and the probe board M-E04 are removed with every seat, rail, pocket, plug hole, channel, groove and cable hole
  that served them. The boards are not laid out again: J5 and J6 of the fan board carry no plug; its thermostat terminal J3
  is for the board job (unplaced, or a wire link to its "run" state); the head board's buzzer and other parts of removed
  functions are left unplaced.
- **Wiring:** one six-wire PicoBlade cable (E2-J4 to E1-J5, front kidney slot) and two 22 AWG supply wires (E1-J3 to E2-J2,
  back kidney slot); the motor's three leads into E2-J1; the pack's two wires into E1-J2. Drawn in `harness.py`.
- **Joint (brief 10.8 item 2 without the magnets and the Hall element):** hub top z 3.7; lugs z 3.0-4.2 at 90/205/330 deg;
  chimney top z 8.25; guard z 9.5-10.0; drum foot z 0.30; the fresh-air sponge on the well rim (r 35.5-37.0). No magnets, no
  pockets, no sensor. The cap keeps the definition's three plain plug stops (the carbon plug's seat). L-3 is void.
- **Hat:** one file, seat for the motor's published height 13.5; M2 shim washers on the motor screws trim a short motor. No
  thermostat and no seat for it. **Wheel:** one design (M-FW02).
- **Pack:** one, the Jauch LP103450JH (54 x 34.5 x 10.5 listed). Pocket 55.0 x 35.5 centred x +6.5, wire end at -x, so its
  70 mm wires reach E1-J2 (`params.SUPERSEDED`). Room above it under the head board: 0.40 to the thermistor pads, 0.84 to
  the board.
- **Turned parts:** M-S01 column sleeve 5 x 9.0 and M-S02 head-floor spacer 5 x 2.95 (bore 3.2, SUS304) replace the bought
  spacers and shims (brief 10.11 item 1).
- **Lower lid:** no magnets, no 1.5 mm ring, no PEEK ring, no sponge seat ring, no dome gauge. Everything else as below.

## Revision 4, lower lid (29 November 2026): appearance corrections of brief 10.14 and the two audits. It adds to revision 3.

Nothing here changes the joint to the upper lid, a board, the height (127.6) or a flow area by more than 2 %.
Audit ids below are those of `review/AUDIT_looks.md` (L-n) and `review/AUDIT_geometry.md` (G-n).

**Rim: one closed band (brief 10.14 item 4; audit L-4, G-25).** Params `rim_*`, module `lid_rim.py`.
- Seat ring M-D02 gains an **outer wall r 150.8 to 152.0** (1.2 thick) whose outside is flush with the top ring's (**dia 304.00 +-0.05 on both
  parts**) and whose top is the same hard stop as the gland wall (z -61.32, 8.48 +-0.05 above the web, one facing cut). The twelve round posts
  are gone: between the two walls are **twelve pockets** 5.3 wide x 8.48 deep with full-round ends (R2.65), and the metal left between two
  pocket ends is the web that carries each M3 thread (6.5 wide at mid-channel: the old dia 6.5 boss lies wholly inside it).
- Outside: root R2.0 to the brim, 0.3 x 45 on both sides of the joint (an even V-line 0.6 wide), brim edge R1.0 above / R0.7 below.
- **Twelve breather slots** 3.0 x 0.3 across the outer wall's top, one per pocket, inside the joint's V. The pockets are closed cells; a warm rim
  put under water can draw a little water in. The slots let it dry (vapour out when the rim is warm; drops out when the lid stands on its edge or
  upside down). **They cannot drain with the lid upright**, and no hidden low drain exists: the web's underside is covered by the bonded S1.
  Cleaning access: the top ring comes off with its 12 screws.
- **Unchanged, proved solid against solid** with the parts before the change (`lid_checks.py` L7): everything of the seat ring inside r 144.9 (web,
  glass seat, gland wall's inner face and height, inner lip), everything below z -71.0 inside r 163.3 (recess for S1, lips' inner faces), and
  the top ring inside r 151.0 (bore 278.0, its edges, holes, countersinks). S1, S2, S3, the screws: untouched.
- Mass: seat ring 159.2 -> 189.2 g, top ring 62.4 -> 62.3 g: **+30 g** (limit +40). Stiffness (est., `lid_rim.rim_numbers`): seat ring alone
  1.9 x in out-of-plane bending; the screwed-up rim about the same in bending (the top ring already carried it) but a closed cell in twisting
  (up to 11 x, through the screwed joint); the brim's free width drops from 19.0 to 12.5 (3.5 x stiffer at its edge). Rule stays: carry the
  lid by its head.

**Hub M-H01 (G-15, G-18, G-19).** The six ribs run on into the flange behind the R3 mouth (no V-crack). The six annulus windows carry the corner
radius a cutter leaves, **R1.5** (param `hub_window_R`; R0.5 cannot be cut 10.7 deep), also where a rib meets the mouth. Rib underside z -5.8
(`hub_rib_z0`: level with the lock notches' roof, which already cut every rib there). **Hub annulus 13.01 -> 12.89 cm2 (-0.9 %).** The drawing
names the tool for the spring groove.

**Clamp nut M-H02 (G-18, G-21).** The L-slots are the volumes the cutters sweep (param `keyseat`): entry legs by an R1.1 end mill from below;
horizontal legs and the dip by the definition's dia 6 x 1.6 keyseat cutter with its axis on r 33.60: upper pass to 0.3 deg beyond the locked
angle, a 30 deg ramp, the dip from 0.3 deg before to 0.3 deg beyond. Slot ends and dip ends are the cutter's own R3.0 (a radial end wall and
radial dip edges cannot be cut). Locked angles, heights, the 20 deg turn and the 0.3 lift are unchanged; the ear's tip corners have 0.37 of
room in the dip (0.26 with the slot 0.05 shallow). Spokes' inner ends stand on the ring's flat top (r 36.3) instead of in a V against its
chamfer. Sight notches end round (R1.1). The nut now has no sliver face and no edge under 0.05.

**Cartridge cap M-C01 (L-6, G-16, G-18).** LOCK and its arrow are single passes of a dia 0.5 cutter, 0.3 deep, on r 63.4 to 66.9 after the
180 deg line: **outside the nut's lip (r 62), so they show through the glass**; letter tops towards the axis, reading counter-clockwise seen
from above, which is the way the cartridge turns to lock; the arrow points the same way (params `cart_lock_text`, `cap_engrave`). Black on
black: the founder fills the marks with paint. The land's relief is part of the turned section (no 0.01 step). Keys: underside at z -24.1,
the cord groove's top (no lip). Ears, keys and plug stops carry the cutter's corner radius (`cap_root_R`).

**Nozzle ring M-C02 (G-17).** Rib ends stand on the crest's own radius r 75.5 (were 75.45: a 0.05 groove at each rib's foot). The nozzle
measured just inside the crest, net of the ribs, is the definition's figure (see `out/checks_lid.txt`, L6).

**Filter frame M-C04 (G-14).** Comb bars: lower strip under the wall's bottom face, flush with the wall's outside; upper strip between the last
slots; **slots 1.0 wide x 1.0 deep** (a dia 1.0 end mill; param `comb_slot`), last tooth 0.8. No knife edge, no sliver, the bars are one
body with the frame over their whole width.

**Aids (G-20).** Template C has no pin holes (ring 4.0 wide). The holding comb's bars are one body with its ring.

**Looks of the model (L-7, L-8, L-9, L-13, G-22, G-23).** `part_style.py` is the one table of true colours, plain unique names and groups;
`export.py` and `renders_simple.py` use it. Only the glass is see-through. Silicones by their listings: 1.6 sheet semi-clear, 0.8 sheet
translucent, 4 x 6 tube clear (S2, G1, G2, G6 to G8, S3; S4 and S7: buy the translucent 2 x 3 tube); pan sheet S1 and cord S5 red.
`export.py` writes `out/P1_assembly_r3.step` (groups Lower lid / Upper lid / Boards and wiring, each instance named) and checks it by
reading it back; `python3 export.py --only lid` writes the lower lid alone (`out/P1_lower_lid_r3.step`).

**Readings of this revision (a checker may disagree):**
- RL-7 "Sits flush on" (brief 10.14 item 4) is read as: the top ring rests on the outer wall and their outsides are in one cylinder. The
  breather slots take 3.8 % of the outer wall's top land.
- RL-8 "A way out that does not show": breather slots in the joint's V. A drain that works with the lid upright would have to open at the
  band's foot on the outside (it shows) or through S1 (the pan seal): not built. The lead decides if a foot weep is wanted.
- RL-9 Drawings of the changed parts are "issue B, 29 Nov 2026"; their file names keep `_r2`.
- Proved (29 Nov, 02:56 to 03:01): `lid_checks.py` 170 checks, 170 ok, 0 FAILED (`out/checks_lid.txt`; L7 rim 19 rows); the lower-lid rows
  of `checks.py` on the lower lid alone 118 rows, 95 ok, 0 FAILED, 23 pending on the upper lid (`out/checks_lower_lid_rows.txt`);
  `export.py --only lid`: 39 part STEP files and `out/P1_lower_lid_r3.step`, read back OK; every changed part re-imported valid, one body.
  The purchase list (lines 10, 15) asks for translucent silicone (L-9). L-14's glass print band is not added (the glass request says no
  printing): an option for the lead.

---

**Revision 2.0, 28 November 2026 (CAD skeleton job).** This file is the contract between the two halves of the model
(the **lower lid**: glass dome, rim with its edge clamp and pan seal, hub, clamp nut, cartridge, basket; and the
**puck**: lower drum, drum top with neck, hat, motor, wheel, head) and between the mechanics and the **four boards**
(M-E01 head board, M-E02 fan board, M-E03 Hall board, M-E04 probe board). **A change to an interface is made here
first**, with the date and the reason, then in `params.py`, then in the parts.

Frame (both definitions): r from the lid's axis, z up, mm; **z = 0 is the glass's outer surface at r 46**; the pans sit
on the seat plane **z -73.0**; angles counter-clockwise from +x seen from above; **+y is the back (USB-C), -y faces the
cook**. Every number below is a `params.py` key (its comment names the source); `python3 params.py` asserts 203 of them
against the lower lid's numbers file and the architecture's check script. Tags: [lid x] `docs/P1_r2_lid_group.md`,
[arch x] `docs/P1_architecture_r2.md`, [brief x] `PROTO_BRIEF.md`; (est.) estimate; UNCONFIRMED not checked.

---

## Revision 4, upper lid (29 November 2026): appearance corrections of brief 10.14 and the two audits. It adds to revision 3.

Nothing here changes the joint to the lower lid, a board, a flow area by more than 2 % or the nominal height (127.60). Audit ids
are those of `review/AUDIT_looks.md` (L-n) and `review/AUDIT_geometry.md` (G-n). Sizes: `params.P["up14"]`.

**The head is now two printed parts and the visible one is a single cup.**
- **M-G01 head base** (MJF PA12 black): floor, recess, kidney slots, floor bosses, pack ribs and stops, 4 posts with M2 nut
  slots, a low lip r 37.1-38.2 to z 39.2 inside the cap's skirt, the USB-C port's inner surround (two cheeks beside J4, a web under it and a face
  plate at y 36.55-37.55 round the socket's mouth, 0.3 clear, with a slot for the cover's strap). Only its foot shows: z 37.0-38.5, R1.3 on the bottom edge (was a 1.0 chamfer), R0.3 at the shadow line.
- **M-G02 head cap** (MJF PA12 black, replaces the polycarbonate top ring): top plate z 53.1-54.6 and the side wall r 38.5-40.0
  down to z 39.0, R2.0 on the outer top edge, R0.3 at the bore and the skirt's edge. It sits ONLY on its four bosses on the board
  (z 51.93-53.1, as the ring did: P-11) and is held by the four black M2 x 8 countersunk screws (BP-59 cap-screws, heads 0.05
  under the face, at 45/135/225/315 deg on r 34.93 = the board's holes). **Shadow lines: 0.50 between the cap's skirt and the
  base's foot, 0.50 between the cap's bore and the button cap** (measured at 7 and 6 angles: even).
- **Light slits:** 18, 1.2 x 5.0 (round ends), centre r 36.33, at 0/180/270 deg +-6, +-18, +-30 (12 deg pitch), through a 1.0 web
  (z 53.6-54.6). The LEDs (board dump D1-D18) are at r 36.1 at the same angles except D14 at 249 (slit at 252): every LED lies
  under the straight part of its slit (along: 0.00, D14 1.89 of 1.90 allowed; across: 0.23 of 0.60) (puck_checks P5).
- **M-G06 light arcs** (new, qty 3 per lid, identical): translucent diffusers 3.5 wide x 0.85 thick x 72 deg in three pockets
  r 34-38 in the cap's underside (ceiling z 53.6, 1.0 of nylon over them). Six LED windows on the underside leave 0.45 over each
  LED (0.40 above the LED tops); two feet stand 0.1 over the board, so an arc cannot drop onto the LEDs; three crush ribs in each
  pocket hold it before the cap goes on (class R, 0.15); one corner cut at 45 deg meets a key in the pocket: it goes in one way
  only. Not glued: held by the ribs, trapped between the cap and the board. Ordered as JLC3DP translucent SLA resin, or printed
  at home in natural PETG (order sheet).
- **USB-C:** a stadium 13.40 x 7.50 wholly in the cap's wall, centred on J4 (x 0.00, z 49.25; board dump and outline note:
  shell x +-4.47, z 47.6-50.9, mouth y 37.95), R0.5 on its outer edge. Designed for the USB Type-C cable specification's
  reference plug overmould of 12.35 x 6.5 (recalled, NOT re-read: UNCONFIRMED; a web search on 29 Nov found no copy of the
  spec): 0.5 a side nominal, 0.2 a side with the opening printed 0.3 small. The base's face plate, cheeks and web put black nylon round the
  socket's face so that only black shows in the open port (picture P15).
- **M-G07 USB cover** (ordered: MJF TPU 88A, dyed black; brief 10.54 item 2, 10.58 item 4): stopper flush in the opening (0.1 under the cylinder r 40,
  never proud), printed 0.1 larger a side so its own grip keeps it shut; fingernail scallop 6 x 1 x 0.8 in its lower edge; strap
  4 x 0.45 x 11 to a toggle bar 16 x 2 x 1.2 behind the wall under the opening (tethered). Open: it hangs on the strap outside
  the head below the port; a plug of the largest overmould then goes into the socket with 0 overlap (the 0.45 strap lies under
  it in the opening's 0.5). The closed cover is in the assembly; the open one is exported as a variant
  (`out/step/P1_M-G07_usb-cover-open_open_r2.step`).
- **M-G03 button cap:** tabs, travel and stops unchanged; legs now inside r 23.6 (G-12), R0.3 on its top edge.
- **M-G05 spreader plate:** a strip 34.8 wide of the dia 73.6 disc, R1.0 corners, two notches from the long edges and one open
  notch for the end stops: no web under 0.5 (G-5). It no longer reaches the floor bosses or posts.

**Drum top M-T01.** The collar is one clean ring r 35.2 under the head (1.2 thick on the grip sides, underside z 35.8) that runs
smoothly into two lobes, front (-y) and back (+y), 5.2 deep (bottom z 31.8) with S-blends of two equal arcs; R0.5 along the whole
lower outer edge and R1.0 at the neck, each one chain; R0.4 on the top edge. The four collar nuts slide in **from inside the neck's
bore** along y into closed slots (5.8 AF, z 33.0-35.7) and click past two 0.3 bumps; walls round each slot 1.20 or more (floor
1.20, roof 1.3, outside 1.2+); the M3 x 8 screws from the head floor still engage 1.5 or more (P2). Nothing of a nut or pocket is
seen from outside or below. **Finger room** on the grip sides: 8 high or more from the head's edge r 40 in to r 28.5 (11.5 of the
12 deep; the neck's foot is now R2, was R5, and the collar root R1 take the last 0.5); 10.2 high under the head's rim.
**LOCK** and its arrow are engraved 0.45 deep (skin 1.05 left) with single-line 0.8 strokes, letters 4.0 tall, 1.1 apart, at
270 deg r 46 (the cook's side): they read left to right with their tops towards the head; the arrow under the word points
clockwise (the locking turn). Column stubs embedded 0.3 in the skin all round (G-13); column nut slot end wall 1.03.

**Other audit corrections in the upper lid:** M-G01 one body (G-1); posts dia 8, nut slot walls 1.0 (G-10); M-FW03 recess
reaches the bore, H7 over the 0.9 floor (G-4), M-FW03 and M-FW05 black anodised (L-11); M-FW05 bore 28.4, inner land 0.8, the outer
0.3 land accepted on the drawing (G-8); M-T02 post holes flat-bottomed 4.2 with 3.7 of thread, 0.9 floor (G-7); M-FW01 snap
hooks: leg 1.1, 0.6 clear of the land, catch 0.6 with a lead-in (G-6); M-FW02 blades end at r 40.0 and their lower part starts
with its own nose 0.2 outside the lip (G-9: 0 slivers, 0 knife edges); both exhaust seam lips R0.3 (L-10).

**P-14 (for the lead): the worst-case height rises 0.25.** The definition's ring was machined (+0.05 in the worst stack); the
cap that brief 10.14 item 1 asks for is printed (MJF +-0.3 by R1 6.1). Nominal is unchanged (127.60), but the worst case goes
from 132.976 to 133.226, 0.226 over the 133.0 limit (with the design glass 3.0-3.2: 132.50). No upper-lid layout removes a
printed link: the board's holes (r 34.93) are too near the head's edge for posts on the drum top, and the board fills the head
(dia 74.6 in 77.0), so the cap can only sit on the board. Ways out, for the lead: (a) accept it (the 4.2 glass extreme with every
printed part at +0.3); (b) the cap machined by JLCCNC from black POM or PA6 (+0.05: back to 132.976; another material and look);
(c) the cap's bosses 0.25 shorter with the head top at 54.35 and a 0.75 button cap (not advised: under MJF's 1.0 wall). Checks
row "7 heights" is marked OPEN (tracked).

**Shared-code note:** `lib.fuse_all`'s one-shot fuse returned a 'valid' result holding only the small tools (11 solids, 0.01 g)
when many crush ribs touched one face of the head cap; and CadQuery's `clean()` can spoil the shape it is called on. The upper lid
now uses `puck_lib.fuse_seq` (one by one, checked) where it fuses many small features. Other modules may want the same check.

## BOARD INTERFACE THAT CANNOT WORK AS DEFINED (read first; for the board job and the lead)

**CLOSED 28 Nov (puck CAD job): B-0 is resolved by the board job** (`pcb/board_interfaces.md`, "B-0 resolved"; brief 10.10
item 1): J4, J5 and J6 are on the fan board's TOP face, J7 is deleted, notches N3 and N4 carry the wires down; the model
follows it exactly (`boards.py` FB_WAGO, FB_PB, `BP-54:fan-board-plugs`; the released fan-board STEP rev 1 is placed at
CAD (-25, -25, 30.6)). **B-1 is closed:** `boards.py` applies each outline note's transform (T_E01, T_E02, T_E03, T_E04_*).
The text below is kept as the record.

**B-0. The four sockets on the fan board's underside (E2-J4 to E2-J7) cannot mate "along the rim".** Architecture 5.3
(and `P1_r2_checks.py`, `FB_BOT`: "mating direction along the rim") puts each Molex PicoBlade 53261 side-entry header
with its **row of contacts along the rim** (the sectors 152.5-173.6, 192.0-226.8, 286.6-318.0 and 337.9-359.0 degrees
are exactly the bodies' row lengths 7.65, 12.65, 11.4 and 7.65 at r 20.8) **and** its plug entering **along the rim**.
A side-entry header mates **square to its row** (R8 row S4: body 8.9 along the row x 4.2 deep for 3 circuits; the
Hall board and head board positions in 5.2 and 5.4 use it that way). So, as placed, every plug would enter **radially**:
- outward: mouth at r 22.9, plug and 28 AWG bend reach about 6.8 further (est.), to r 29.7: the neck bore is r 26.0;
- inward: mouth at r 18.7, the plug alone reaches r 14.3: the hat's boss is r 15.0, and the 3.6 mm tall plug fills the
  whole 3.6 mm between the hat flange (z 27.0) and the board (z 30.6), leaving no room to bend its wires.
Turning the sockets so their rows run radially does not fit either: the 5- and 6-circuit bodies are 11.4 and 12.65
long against the 8.8 mm of the ring (r 15.5 to 24.3).
**Not moved here** (the board job works from the same definition). The model draws the bodies where 5.3 puts them and
the architecture's 6.0 mm plug zones along the rim (`KO-E02`), and `checks.py` carries this as an OPEN row. **The lead
and the board job must choose a layout that works before the fan board or the drum top is ordered** (for example
fewer, smaller sockets on the underside with radial outward mating and the cable leaving downward through a notch in
the board's edge, or the sockets on the top face where the terminals are; either changes 3.5 and 5.3).

**B-1 (found by the lower-lid job, 28 Nov; for the puck engineer):** `boards.py` `load_step()` takes the released STEP files of
`pcb/for_cad/` as if they were in the CAD frame. Their outline notes give each board's own frame: head board centre at STEP
(37.3, 37.3), underside z 50.9 in the lid; Hall board x = STEP_Y - 6, y = -(30.5 + STEP_X), z = STEP_Z + 10.0 (turned -90 deg).
Placed as they are, M-E01 and M-E03 overlap the glass, hub, nut and cartridge (12 interference rows of `checks.py`). Nothing on
the lower lid's side changes.

---

## Conflicts found

Between the two definitions, or a definition against itself or a bought part's real size. For each: what each says,
the value the CAD takes, and why. Nothing here weakens a rule of the brief.

### Found by the puck CAD (28 November, puck engineer): built corrected, the lead to confirm

- **P-1 Boards.** The released STEP files are placed with their outline-note transforms (B-1 closed); the fan board per
  "B-0 resolved" (B-0 closed). Exhaust cable: 150 mm (path 85, est.).
- **P-2 Column clamp [brief 10.10 item 7].** Arch 3.2 has the sleeve 9.0 from z 10.2 to the nut face 19.2, i.e. equal to
  the printed span, so a +0.3 print would put the clamp through the nylon. Built: sleeve (bought 9.0) z 10.0-19.0, 0.2
  proud of the deck underside; the drum top's nut slot floor lowered to **z 18.8** (slot 18.8-21.5); printed span 8.6, so the
  screw clamps steel at every print tolerance. The two halves then have 0.1-0.7 axial play while the lid hangs from its head
  (none sitting: the seam is gauged sitting).
- **P-3 Guard ring (FIT-34).** The 0.5 silicone ring lies between the sleeve flange and the guard: the flange's top is
  stepped to z 9.0 over r 35.8-37.0 (z 9.5 against the land as before).
- **P-4 Pips** at 0, 60 ... 300 deg so that none stands over the Hall board (270 deg), which lies on the guard there.
- **P-5 Hall-board window.** The pocket is a window through the recess ceiling inboard of r 38; over r 30.1-31.0 it stops
  at z 11.0 so that the bellmouth is not cut (no leak from the chamber into the eye).
- **P-6 Guard holes.** One size, dia 2.4 on a 2.9 hex pitch inside r 35.5 (511 holes, 23.1 cm2 open; the definition's mix
  packs to 21.7 as drawn, 23.6 ideally; V4 24.2). Every hole meets the 2.5 rule.
- **P-7 Wheel clamp.** The definition's clamp-ring bosses (dia 2.8 round an M2 hole: 0.3 wall, JLCCNC rule 0.8) and the
  hub ring's dia 3.0 holes (0.2 printed web at the bore, MJF rule 1.0) are replaced by three SOLID pins dia 2.8 x 0.95 on
  the clamp ring at 60/180/300 deg, three M2 x 4 countersunk at 0/120/240 deg, and six U-notches open to the hub ring's
  bore. Cup wall (spigot) top z 23.2 (arch 23.3) and clamp-ring bore dia 29.2 so that the dia 4.0 countersinks (flush
  heads) keep their lands. Metal-to-metal clamp and the 0.05 squeeze kept [FIT-26].
- **P-8 Wheel to bellmouth [brief 10.10 item 8].** Lip corner trimmed to R 2.70 about the bellmouth centre (31.0, 16.0);
  blades' lower edge over the eye raised from z 17.1 to 17.3. Least distance 1.30 nominal, **0.30 at the worst stack**
  (1.00). Eye 14.17 unchanged; the leakage gap grows 1.05 -> 1.30.
- **P-9 Spreader plate:** each end stop gets one slot 2.2 x 37.2 (six slots, as the definition counts them).
- **P-10 Button cap:** tab legs 1.0 thick above the board (MJF wall); only the feet hang into the board's slots.
- **C-5 (hub cup).** The definition's dia 3.6 countersinks from below: a 4.0 ISO head stands 0.4 under the nose (z 13.2):
  3.2 to the guard (rule 3.1). A wider countersink would cut into the dia 1.50 bore. G1 decides (hole spacing, screw).
- **Thermostat leads:** routed round the boss at r 16.4 to the lead slot's outer end (two 24 AWG, OD 1.0 est.); an 18 AWG
  listing (OD 1.6) would not pass beside the motor leads: buy the 24 AWG listing.

### Found by the lower-lid CAD (28 November, lid engineer): built corrected, the lead to confirm

| No. | Item | The definition says | What the real solids show | CAD builds | Effect |
|---|---|---|---|---|---|
| **L-3 (major, touches the joint)** | Magnets for the cartridge sensor | [lid 4.5, 10; brief 10.8 item 2] 3 magnets at **270, 30, 150 deg "when locked"** in the cap; the Hall element at 270 deg on the drum | The cap locks in the **nut's** L-slots, so its angle follows the nut. The nut stops wherever 4 N m is reached (glass +-0.2 and sheets +-0.2 to 0.3 move that by more than 90 deg of turn) and is then locked at the nearest of 36 positions (5 + 10k deg). The drum and its element are fixed to the **hub's** lugs. So the three magnets land at a random angle to the element: in most lids no magnet is under it and the interlock never lets the fan run | **A full ring boss (r 29.6 to 33.75, z 5.75 to 8.25) with 36 pockets at 5 + 10k deg (cap frame), one magnet in each** (36 x K&J D21SH, same face up). In every lock position one magnet lies exactly under the element (field 1.8 x the operate point or more, est., section L7 of the checks) | Carbon face **27.5 cm2** instead of 33.65 (V4 34.21: -19.6 %): the boss caps the plug's outer annulus; carbon loss about +20 % (est. +3 Pa at Medium). 36 magnets instead of 3 (about $50). No change on the puck side. A smaller-loss alternative needs a new part (a magnet carrier keyed to the hub): the lead decides |
| L-1 | Nut spokes | [lid 4.4] spokes r 37.4 to 43.95, z -10.5 to -8.0, between the bayonet ring and the nut | The nut's underside is at z -7.0 and above: the spokes (top -8.0) end 1.0 below it and **nothing joins the bayonet ring to the nut** | Spokes run on to r 48.7 and rise into the underside **outboard of r 43.95** (outside the hub's sleeve, r 43.785); under the sleeve their top stays z -8.0 (1.0 to the hub, as ruled); 45 deg chamfer at the outer end | Slot area at r 42 unchanged; at r 44 to 48.7 the three spokes take about 1 % of a 19 cm2 section |
| L-2 | Lock screw | [lid 4.4] M3 x 6 dog point in a lump at r 42.9, M3 tapped through the lump only | The dog (dia 2.0: r 41.9 to 43.9) must rise past the nut's **own** thread (crest r 42.99) into the hub's notch: it cuts the nut at every glass; with 4.2 glass the screw's threaded body also rises into the nut's thread (control rows in L2 of the checks) | Each lump's hole goes on up through the nut's thread: **M3-6H to z -5.8, tap drill dia 2.5 on to z -4.4** (nut frame). Collar wall left 0.85 | The thread loses about 1 % locally at 3 places |
| L-4 | Nozzle ring of the first build | [lid 2, 4.6] PEEK M-C02p is the baseline; one acetal ring bore 137.80 for cold checks | [brief 10.10 item 2, which wins] the acetal ring from JLCCNC with its bore sized for 15 C is the ring of the first build; PEEK optional, required before gas | **M-C02 acetal, bore 137.68 +0.05/0, bead 137.30** in the assembly; M-C02p PEEK bore 137.80 / bead 137.40 and M-C02b acetal 1.5 (bore 137.68) as variants | Bypass about 7 to 12 % (est.), accepted and measured in the first air test (brief 10.10) |
| L-5 | Quantity of M-C02 | [lid 2.1] one acetal ring | It is now the working ring | Order sheet lists **2** (one spare) | about +$25 to $50 |
| C-1 | (closed) | | | brief 10.10 item 2 rules it: see L-4 | |

**Readings of the lower lid (not wrong, read one way; a checker may disagree):**
- RL-1 Detent: the dip floor spans the last 4 deg before the end wall (z -11.1), and the 30 deg ramp (0.52 long) leads into it; the ear (3.2 deg) sits with 0.4 deg to the ramp and 0.4 deg to the end wall.
- RL-2 Band G6 (4.0 wide) on a collar that stands 2.9 above the nut's top face: its lower edge sits on the face beside the collar (R0.2 foot), its top stands 0.9 above the collar's top, inside the glass hole, 0.8 or more under the hub.
- RL-3 The comb bars at y +-30 are 124.7 long: they carry 40 trapezoid V-notches (1.2 wide at the top, 0.6 at the bottom, 1.0 deep) at the pack's bottom folds x = -67.5 + 3k, not 46; beyond the last notch the bar tops drop to the pack's underside.
- RL-4 Seat ring: the inside corners of the section (floor to wall) are R0.2, because S1 and S2 stand only 0.2 to 0.3 from those walls; the boss feet as the cutter leaves them.
- RL-5 The nut is modelled locked, turned on 5 deg (lump 235 on the notch at 240); the cartridge and the basket turn with it. STEP files and drawings of these parts are in their own frame (the definition's angles).
- RL-6 Rim screws: with the largest real ISO 10642 head (dk 5.81, k 1.86) in the dia 6.5 countersink the head stands 0.11 proud (the definition's 0.1); a small head 0.45 under.

| No. | Item | Lower lid says | Upper lid / other source says | CAD takes | Why |
|---|---|---|---|---|---|
| C-1 | Nozzle ring: material and maker | [lid 2, 4.6, closing check] **PEEK from an outside shop is the baseline for every test**; one acetal ring (JLCCNC) for cold fit checks; spring = six 8 mm pads of the 2 x 3 tube | [brief 10.9] acetal POM-C from **JLCCNC** for induction and electric hobs, sealed by **one full ring** of tube; PEEK from another shop optional, for gas | Both rings in the **same shape** (bore 137.80 +0.05/0 in both; bead 137.40 PEEK, 137.30 acetal); six pads | The geometry is the same, so the CAD is not blocked. The pads are the brief's own fall-back (the full ring needs 53 to 79 N to stay locked against the 40 N limit, lid 4.6). The baseline material is a purchase decision the lid definition took after the brief with numbers (acetal 11 to 12 % bypass at 73 C, over the 10 % limit): **the lead confirms it**; the order sheets carry both rings |
| C-2 | Bought-part numbers | [lid 2.3] BP-50 dog-point set screw, BP-51 PTFE grease, **BP-52 tools and checks**; BP-17 = M3 x 10 countersunk (as `bought_parts.csv`) | [arch 2.4] BP-50, BP-51 the motors, **BP-52 the Jauch pack**; "BP-16 to BP-19" also covers M3 button heads ISO 7380 | Model keys **BP-50(lid), BP-51(lid), BP-52(lid)** for the lid's three; BP-17 stays the countersunk M3; the button heads are BP-16(button) | arch 9.2 U-20 asks the purchase list to renumber one set; it names BP-50 and BP-51 only: **BP-52 clashes too**. BP-42 (silicone sponge) is used by both with different sizes (arch 2.4, 3.2, 4.0 mm; lid 3.2 mm, 350 mm square): one line with all sizes |
| C-3 | Seam width | - | [arch 8.2 acceptance table] "seam ... 3.715 wide"; [arch 3.2 and its script] **3.92** normal (faces z 18.45 / 22.98) | 3.92 (entry 13.77 cm2) | 3.2 and the script were corrected at revision 2.1 [FIT-14]; 8.2 kept V4's figure. The CAD check uses 13.0 cm2 or more and the 3.2 value |
| C-4 | Column sleeves of the drum | - | [arch 3.2 text] the Ø5 x 9.0 sleeve "stands 0.1 proud" at the deck underside (z 10.2) and reaches the nut face z 19.2, "the clamp runs metal to metal"; [script `col_sleeve`] flush, z 10.2 to 19.2; and "the joint faces at z 17.0 set the seam's width" | Script: sleeve z 10.2 to 19.2, flush | A 9.0 sleeve cannot be proud in a 9.0 stack. If the steel carries the clamp, the printed joint faces (z 17.0) can stand apart by the print error (+-0.3 per part) and the seam width is no longer set by them; if the nylon carries it, the clamp is not metal to metal. **The lead says which carries the clamp**; the puck engineer models it so (the seam pin gauge 4.3 / 4.7 [arch 6.2] catches an error either way) |
| C-5 | Countersinks for the M2 heads | - | [arch 3.4] hat motor screws: countersink **Ø3.6**, "heads flush in the boss top"; hub cup: Ø3.6 "so that they do not cut into the bore" [FIT-35]; [arch 2.4 BP-59] the M2 head is **Ø3.8 to 4.0 x 1.2** (with a 0.2 band) | **Hat: Ø4.4** (built: a 4.0 head sits flush, a 3.8 head 0.1 under). Hub cup: left to the puck engineer with the G1 numbers | In Ø3.6 a 4.0 head stands **0.4 proud**: on the hat that is more than the 0.35 thermal pad between the boss (z 30.25) and the fan board (z 30.6), so the heads would hold the board off its pad. On the hub cup (bell screws 5.0 apart) a Ø3.6 countersink reaches r 0.70 from the axis, 0.05 into the Ø1.50 bore at the floor's face, and the 0.4 proud heads bring the nose to z 13.2 (rule 13.5 or higher [arch 3.4, R6]): **the puck engineer re-checks it with the measured bell-face spacing at gate G1** |
| C-6 | Fan board's underside sockets | - | [arch 5.3] mating along the rim | Drawn as defined; OPEN | See B-0 above |
| C-7 | Glass height on the drawing | [lid 3] C = **68.0 +-2.0** from the plate to the top face at the hole's upper edge (the sphere at r 46 is 68.25 above the plate) | [brief 10.9] "the drawing keeps height 68.3 +-2.0" | lid 3 (same dome) | The two figures name different points of the same surface (0.23 apart at the hole's real edge); no CAD effect |
| C-8 | Drum-top collar underside | - | [arch 3.5] a cone from z 33.0 at the neck to z 35.0 at its edge; [script `collar_z`] (34.0, 37.0) | The text (3.5) | The script's value is a simplification used only for its strength sums; the puck engineer models the cone and the strength row of 3.7 is re-run on it |
| C-9 | Basket's base shape | [lid 4.8] "as [DN] section 2", [DN] = `proto/cad/p1/DESIGN_NOTES.md` | That file is now this package's; the first revision's notes are `proto/cad/p1_r1/DESIGN_NOTES.md` | The first revision's shape (cone line r 41 to 50, flange slope 1.0, turned ledge lip), with the revision 3 changes | The reference moved with the package; the shape is unchanged |

**Readings (the definitions are not wrong; the CAD had to read one sentence one way, written here so a checker can disagree):**
- R-1 Hub, "the R3 at the annulus mouth starts at z 1.5" [lid 4.3]: an R3 tangent to the bore at z 1.5 cannot also be tangent to the hub top at z 3.7. Built as a partial R3 (centre r 45.0, z 1.5) that meets the hub top at r 42.96.
- R-2 Exhaust probe "in two printed rails 1.5 below the skin" [arch 3.3]: its board's back face 1.5 under the skin's underside (board z 22.81 to 23.61 at r 51, parts down).
- R-3 Custom thread M87.6 x 1.5: the hub and nut STEP files carry the turned blanks (major / minor diameter); the interference envelope uses the pitch diameters, so the thread does not show as an overlap. The drawings state the thread [lid 2.1].
- R-4 Motor: base Ø20 with a 2.0 gap to the bell's edge (est., R6 10 item 12), leads leaving radially at 0 degrees between them; motor bolt circle Ø12 with the first hole at 45 degrees (G1 values).
- R-5 Hall element at z 11.0 [arch 3.3], the lower lid computed its own field at z 11.5 (the brief's limit): both inside the rule; the joint check uses 11.0.
- R-6 Brief 10.7's "one widened service strut" in the seam is replaced by the architecture's decision D-7 (no struts; a service channel inboard of the seam), accepted by the lead [brief 10.8 item 1].

---

## A. The joint between the lower lid and the puck (brief 10.8 item 2; binding for both)

| Item | Lower lid side (owner: lid engineer) | Puck side (owner: puck engineer) | Fit, rule, check |
|---|---|---|---|
| Hub top | z **3.7** +-0.1, flat, r 35.45 to 47.0 (`hub_top_z`, `hub_top_r`) | Three seat ribs (0, 120, 240 deg, 1.5 thick, r 42.5 to 46.5) hang to z **4.2** (0.5 above) | The drum rides on the lugs; pressed down 0.5 it lands on the ribs. `checks.py` probes the hub model: 3.70 |
| Drum lugs | 3 at **90, 205, 330**, 20 deg wide, r **47.5 to 55.5**, z **3.0 to 4.2**; the space under them is a turned groove. Flange top under them z 0.27 at r 54 to 1.23 at r 51 | 3 hooks at the same angles when locked, 24 deg long: foot r 52.0 to 57.5, z **2.0 to 3.0**; leg r 56.0 to 57.5; centring tooth inner face r **55.8** over z 3.0 to 4.2 | Class M. Locked = hook tops on the lug undersides. Pressed down: hook feet z 1.5 to 2.5, 0.6 above the flange at r 52. Nylon on anodised aluminium, **45 N** load case (1.40 kg x 3, nylon at 130 C) |
| Lock directions | Cartridge locks **clockwise as the cook looks into the upturned lid, 20 deg** (entry 25, 145, 265; locked 45, 165, 285). Hub thread right-hand; nut locked by one M3 x 6 dog-point screw in one of 12 notches | Drum locks **clockwise seen from above, 30 deg**; arrow and LOCK raised 0.3 (3 mm text) on the drum top beside the 90 deg hook | Sweep D6 (press 0.5, turn 30 back, lift) with a control that the bayonet holds. Drum turns with 0.5 N m or less; the hub holds 1 to 3 N m in the glass |
| Drum foot and shadow gap | Glass top at r 61.5: z -5.11 (`glass_top`) | Drum foot z **0.30** at r 61.5, skirt chamfer (60.0, 2.3) to (61.0, 0.3) | Shadow gap 19.51 cm2 (V4 18.93: no frit on the P1 glass); `checks.py` computes it |
| Inlet path under the skirt | Hub flange top and glass | Skirt, deck underside z 10.2 (r 38.6 to 60.0) | 18.47 cm2 [lid 6] (V4 17.90); under-deck channel at r 42: 17.15 |
| Well rim and fresh-air seal | Well r **35.45 to 36.6** at z 3.7 (bore Ø70.90 +0.07/0) | Inlet sleeve M-F02: tube r 35.8 to 37.0, foot z **5.9**; sponge ring r **35.5 to 37.0** under the foot, cut from the 2.4, 3.2 or 4.0 sheet chosen from the measured free gap (2.2 nominal, 1.5 to 2.9) for **20 to 40 %** squeeze (3.2 at nominal: 31 %, about 9 N est.) | Smoke check for a leak in the first run [arch 6.5]. Overlap of sponge on the rim 1.1 |
| Annulus the drum feeds | r 36.6 to 42.0, 13.01 cm2; 6 ribs 1.0 at 30 + 60k, tops z 3.2 | Entry beside the inlet sleeve 12.41 cm2 | Flow check |
| Chimney | Top z **8.25**, outer r **35.25** (3.0 mm glass); 2.8 mm glass and thin gaskets: 0.85 under the guard locked, **0.55 while turning** | Guard M-F01 underside z **9.5**; inlet sleeve tube inner r 35.8 (0.55 radial; the soft sponge 0.25) | Never lower than z 9.5. Clearance row in `checks.py` (pending until the cap and guard exist) |
| Inlet guard | - | Ø73.3 x 0.5 at z **9.5 to 10.0** in the recess r 37.0; holes **Ø2.4 on 3.0 hex over r 29 to 35** (a Ø3.18 magnet cannot pass), Ø4 on 4.8 elsewhere | Brief: 2.5 or smaller over r 29 to 35 |
| Carbon top | z **5.75** (block trimmed to 19.5) | Guard 3.75 above | - |
| Magnets and Hall element | N42SH Ø3.18 x 1.59 at **r 32.1, top face z 7.45** (3.0 mm glass); pockets cut from below, roof 0.8. **Correction L-3: 36 magnets at 10 deg pitch, one under the element in every lock position of the nut** (the definition's 3 at 270, 30, 150 deg miss it unless the nut stops at one angle) | Hall element (M-E03 U1) at **r 32.1, z 11.0** on the 270 deg line; nothing above z 11.3 inboard of r 40 | Field 1.47 x the highest operate point with 4.2 mm glass, hot, every tolerance at its worst [arch 3.9]; rule 1.4 x |
| Nothing of the drum touches the nut or the glass | Nut, G2 | Drum skirt and hooks | Interference check (pending until the drum and nut exist) |
| Intake probe | Nothing for it; the hub top stays clear | M-E04 in rails under the deck, r 48 to 56, 231 to 255 deg | 1.96 above the hub in the model (1.4 rule; 0.9 pressed down) |
| Height | The lower lid's tallest, thickest, widest glass with its sheets adds **+4.226**; it leaves 1.174 for the puck [lidN `height.margin_left`] | Puck tolerances add 1.15 | Worst case 132.976 against 133.0 (`params.height_budget()`) |
| Mass on the hooks | Lower lid 1,202 g (3.0 mm glass) to 1,374 g (4.0) | Hooks, skin, head floor sized for 45 N | [arch 3.7] |
| Light ring "locked" blink | - | Firmware (arch 5.11 item 15) | - |

---

## B. The mechanics and the four boards (board job: `proto/pcb/`)

The board STEP files go into `proto/pcb/for_cad/` named `P1_M-E01_head-board.step`, `P1_M-E02_fan-board.step`,
`P1_M-E03_hall-board.step`, `P1_M-E04_probe-board.step`, in the CAD frame (or with their offset written in an outline
note beside them). `boards.py` loads them in place of the envelopes. Until then each board is the envelope below.

### B1. Head board M-E01 (in the grip head) [arch 3.6, 5.2]

| Item | Value |
|---|---|
| Outline, build | Round **Ø74.6 x 1.0**, 4 layers FR-4 TG155, ENIG, black mask; 1.2 clear of the shell's wall (r 38.5) |
| Position | **z 50.9 to 51.9**, on the four post tops (z 50.9) |
| Mounting | 4 holes **Ø2.4 at (+-24.7, +-24.7)**; 4 x M2 x 8 countersunk come down through the top ring's bosses (Ø7 x 1.2 on the board's top) and the board into captive M2 nuts in the posts (Ø7.6, nut slot 4.3 AF x 1.9 at z 47.0 to 48.9). Keep a Ø8 ring round each hole clear on top (ring boss) |
| Slots | 3 slots **3.4 wide, r 23.1 to 26.5, at 90, 210, 330 deg** for the button cap's tabs (keep-out ring r 23.1 to 26.5 at the slots) |
| Top face | Parts **1.1 at most** (0.1 under the ring), **1.5 at the switch** (TS-1187A at (0, 0)); 18 LEDs 0.8 tall at **r 36.1** (three groups centred 180, 270, 0 deg; offsets -30, -18, -6, +6, +18, +30); test pads Ø1.5 between r 27 and 33; no through-hole pin above 2.0 |
| Underside over the pack | \|y\| < 21.9: **only RT2 (18, -2) and TH1 (18, +2)** with one 6 x 6 piece of 0.5 thermal pad each; 0.55 free over a new USE pack; nothing presses on the pack |
| Underside D-zones | \|y\| > 21.9: parts **9 at most** (the D-spaces are 16.75 deep x 63.5 long beside the pocket) |
| Fixed parts (underside) | U1 ESP32-C3-MINI-1-H4X x -6.0 to 10.6, y -35.1 to -21.9 (antenna at -x; Espressif keep-out, no copper); **J1** JST S2B-PH-SM4-TB x 11.1 to 19.0, y -29.8 to -22.2, plug from **-y**; **J2** WAGO 2060-452 x -18.6 to -5.5, y 22.2 to 30.1, wire entries at x -5.5 **facing the middle**; **J3** WAGO 2060-452 x 5.5 to 18.6, y 22.2 to 30.1, entries at x 5.5 facing the middle; **J4** USB4105-GF-A x +-4.5, y 30.2 to 38.0, mouth 0.5 inside the shell wall at +y; **J5** PicoBlade 6 x -13.0 to -8.8, y -34.4 to -21.9, plug from **-x** (PROVISIONAL: placed against Espressif's keep-out by the board job [FIT-32]); BZ1 buzzer x 5 to 10, y 30.4 to 35.4 (sounds through the USB notch) |
| USB-C opening | Notch in the shell wall at **+y, 13.7 wide, from z 45.2** to the wall top (z 52.8); the top ring closes it. A plug overmould up to 12.5 x 6.5 seats fully, 0.8 above the notch bottom |
| Button | Cap M-G03 Ø47.4 x 1.0 (z 53.4 to 54.4) rests on the switch; three tabs 2.2 wide reach under the ring to r 25.9 with 0.5 free and hang into the board's slots (tab bottom z 51.6; fully pressed at the worst z 50.85) |
| Light ring | Top ring M-G02 r 24.3 to 40.0, 1.5 thick, z 53.1 to 54.6, frosted polycarbonate, on its four bosses only (0.3 shadow gap over the shell wall) |
| Collar screws | 4 x M3 x 8 at (+-16.0, +-26.5) below the board, driven before the board goes in (2.5 key through the D-spaces) |
| Service | The board lifts out on its cables: 62 mm of slack on the head cable, 74 on the supply wires |

### B2. Fan board M-E02 (on the hat, in the neck) [arch 3.4, 3.5, 5.3]

| Item | Value |
|---|---|
| Outline, build | Round **Ø50.0 x 1.0**, 4 layers FR-4 TG170, ENIG; every part 105 C or more; 1.0 clear of the neck bore (Ø52) |
| Position | **z 30.6 to 31.6**; tallest top parts 4.5 (to z 36.1): **0.8 under the foil** of the head floor (0.25 at the worst) |
| Mounting | 3 holes **Ø3.4 at r 21.0, 15, 135, 255 deg** (plated, ground) on the hat posts; 3 x M3 x 5 button head with washers (keep a Ø7 x 2.2 head zone on top). The board's rim rests on four 3.2 sponge pads on the neck's pilasters (**34, 163, 209.4, 348.5 deg, r 24.2 to 26.0**, tops z 28.6, squeezed to 2.0) |
| Thermal | Underside ground copper **r 4 to 14.5** without mask on the 0.5 pad (squeezed to 0.35) on the hat boss (top z 30.25); motor-screw heads flush in the boss (C-5) |
| Slot and notch | Slot **9.0 x 5.2 at x 8.0 to 17.0, y -2.4 to 2.8** for the motor's three leads and the thermostat's two; notch **N2 7.0 x 1.5 at 235 deg** (head cable) |
| Top face | J3 thermostat / J2 supply / J1 motor: three WAGO 2060-453 at x -17.85 to -5.95 / -5.95 to 5.95 / 5.95 to 17.85, y -16.5 to -3.4, **wire entries at y -3.4 facing +y** into the wiring lane y -3.4 to 3.6 (parts 1.0 at most); supply-wire corridor x +-2.5, y 3.6 to 22.0 (1.2 at most); zones Z1 to Z4 as `boards.FB_TOP` (2.0, 4.0 inductor, 2.0, 2.0, 0.1) |
| Underside | Parts only on the ring **r 15.5 to 24.3, 3.4 at most**; sector 44 to 106 deg is the thermostat's (can 20 x 7.4 centred r 19.5 on the hat flange, top z 30.0 to 30.2: 0.4 to the board); **sockets J4 to J7: see B-0** |

### B3. Hall board M-E03 (in the lower drum's deck) [arch 3.3, 5.4]

26.0 x 12.0 x 0.8, corners R1, 2 layers TG155, all vias tented or plugged, parts on the top face. Radial on the **270 deg
line, r 30.5 to 56.5, top face z 10.8**, in a deck pocket 26.8 x 12.8 with two crush ribs and two snap tabs, floor 1.0
(z 9.0 to 10.0); inboard of r 38 the pocket is a window the board bridges; a sealant bead round its edge. Board frame:
x radial from the inner end, y tangential with the swirl (counter-clockwise). **U1** TMAG5231 at x 1.6 (r 32.1), y 0,
element z 11.0; nothing over 0.5 tall inboard of x 9.5; RT1 deck sensor at x 9.5. **J1** PicoBlade 5 at x 12.5 to 23.9,
y 1.8 to 6.0, **mouth at +y** (plug turns into the service channel's funnel at 285.8 deg); **J2** PicoBlade 2 at x 12.5
to 20.15, y -6.0 to -1.8, **mouth at -y** (intake probe cable). Sockets 3.4 tall (top z 14.2, mated plug to 14.7): below
the blade exit (z 14.6 to 23.1) and 3.0 outside the wheel's tip.

### B4. Probe boards M-E04 [arch 3.3, 5.4]

Body 12.0 x 8.0 with a neck 2.0 x 10.0 (22.0 long), 0.8 thick, sensor at the neck's tip, PicoBlade 2 across the body's
free end with its mouth at the edge. **Intake:** in two printed rails under the deck along the rim, r 48 to 56,
t -36 to -14 (231 to 255 deg), parts up, board underside z 5.3, socket end at t -14, sensor at t -35 (z 6.1 to 6.6);
one cable hook beside the deck's plug hole (r 44.0 to 49.6, t -11.7 to -7.5, closed with a sponge plug after wiring).
**Exhaust:** in two printed rails under the skin, r 47 to 55, body t -3 to +9, parts down, sensor at t -12 (257 deg),
mouth at t +9 toward the channel's funnel (reading R-2 for its height). **Dummy pack** M-X09: a recess for one M-E04
lying sensor-down. (t = mm along the rim at r 52.5 from the 270 deg line, positive counter-clockwise.)

### B5. Cables and wires (ready-made, plugged at both ends; supply wires cut by the founder) [arch 3.3, 3.8, 5.5]

| Link | From | Route | To | Path | Bought | Slack | Rule: path <= bought - 20 |
|---|---|---|---|---|---|---|---|
| Head cable, PicoBlade 6 | E1-J5 (front D-space) | down the front kidney slot, past notch N2 | E2-J4 | 38 | 100 | 62 | ok |
| Supply, 2 x 22 AWG silicone, red and black | E1-J3 (back D-space) | down the back kidney slot, along the corridor | E2-J2 (poles 1 +, 3 -) | 66 (96 with the board held beside the head) | **140** | 44 | ok |
| Drum cable, PicoBlade 5 | E3-J1 | service channel funnel, up the channel, skin hole 11 x 5, groove 7 x 1 on the skin, neck cable hole 11 x 5 at 285.8 deg | E2-J5 | 64 | 100 | 36 | ok |
| Exhaust cable, PicoBlade 2 | exhaust M-E04 | skin hole, groove, cable hole | E2-J6 | 64 | 100 | 36 | ok |
| Intake cable, PicoBlade 2 | intake M-E04 | up through the deck's plug hole, one loop under the deck in the hook | E3-J2 | 20 | 50 | 30 | ok |
| Test cable, PicoBlade 2 (tests only) | an M-E04 anywhere | front kidney slot and N2, or the neck's cable hole | E2-J7 | - | 300 | coiled in the back D-space | - |
| Motor leads, 3 x 22 AWG | motor base, radially at 0 deg | up the hat's lead slot (4.6 wide, r 8 to 15) and the board's slot, along the wiring lane | E2-J1 | about 20 (est.) | 150, cut by you, strip 8 | the rest cut off | - |
| Thermostat leads, 2 | can's 44 deg end | between the boss and the 15 deg post (2.75 wide), up the slot's outer end (r 15.5 to 17.0), along the lane | E2-J3 poles 1 and 3 | about 40 | per listing; cut to reach with 25 to spare | 25 | - |
| Pack | USE: PH plug on 153 mm 26 AWG leads; Jauch: 2 bare wires | front D-space (USE: about 118 mm of slack folded) | E1-J1 or E1-J2, never both | - | as bought | - | meter check first |

The slack of the two long drum cables lies in the ring space round the hat's boss under the fan board (z 27.0 to 30.6),
outside the thermostat's sector; if the cable's insulation is under 105 C it stays out of that space [arch 2.4 BP-54].
Each plug is modelled at its real size with its wires bent at the smallest radius (`bought/connectors.py`): the
5-circuit plug passes the 11 x 5 holes flat beside the 2-wire cable; the 6-circuit plug (10.0 x 3.6) passes a kidney
slot flat (4.26 at its ends, 3.96 printed 0.3 small). **Open (est.):** a PicoBlade plug of 7.6 inserted 3.2 with its
28 AWG wires bent at R 2.0 reaches **6.8** in front of a mouth, more than the 6.0 the architecture keeps free; the Molex
51021 drawing and the cable's wire decide it (row OPEN in `checks.py`).

### B6. Passages, seats and keep-out volumes

| Item | Value |
|---|---|
| Service channel (no struts in the seam, D-7) | U-section 10.0 along the rim x 6.0 radial, walls 1.0, centred r 52.5 at 285.8 deg, open toward 270 deg, inner wall cut back into a funnel over its last 4 mm; deck top to the skin; two 0.5 lips; skin hole 11 x 5 sealed with DOWSIL 748 round the two cables after wiring |
| Kidney slots in the head floor | Inner edge y +-21.25 over \|x\| < 6 (+-21.75 beyond) to the bore, cut off at x +-14.0 (4.75 wide at the middle); **back (+y): supply wires; front (-y): head cable** (and the test cable); closed with sponge plugs after wiring |
| Pack pocket | 63.0 x 41.5 between ribs, long side along x, lead end at +x (x +31 to +36, y +-8 kept free); 11.4 from the plate to the board's underside: **nothing enters the space over the pack** |
| Wheel's swept volume | r up to 40.0, z 13.4 to 24.1 (shroud lip to back plate): no board, cable or plug enters it; 7.0 from the wheel's tip to the column heads |
| Hub-lug sweep under the deck | While the drum is turned to lock, the lugs sweep 50 to 100, 165 to 215 and 290 to 340 deg of the drum at r 47.5 to 55.5, z 3.0 to 4.2: nothing hangs under the deck there (the intake probe, its rails, the plug hole and the cable loop lie between 228 and 276 deg) |
| Antenna | Espressif's keep-out for the MINI-1 at the module's -x end (front D-zone); no metal in the top ring or cap |
| Fan board's foil | Bright foil tape 0.1 on the whole underside of the head floor (z 36.9 to 37.0) |

---

## C. Who owns what (modules), and how to add a part

| Module | Owner | Parts (made M-, bought BP-, cut S/G) | State at revision 2.0 |
|---|---|---|---|
| `lid_glass.py` | lid | M-D01 | **real** |
| `lid_rim.py` | lid | M-D02, M-D05, S1 (S1x), S2, S3, 12 x BP-17 | to write |
| `lid_hub_nut.py` | lid | **M-H01 (real)**, M-H02, G1, G2, S7, G6, BP-50(lid) | hub real |
| `lid_cartridge.py` | lid | M-C01, M-C02p / M-C02 / M-C02b, S4, M-C04, BP-05, BP-06, G7, G8, BP-11 x 3, S5 | to write |
| `lid_basket.py` | lid | **M-K01 (real)**, BP-28 | real |
| `lid_tools.py` | lid | M-X01, M-X02, M-X03 A to E, M-X04, M-X06a, M-X06b, M-X07 (DXF) | to write |
| `puck_drum.py` | puck | M-FW01, M-F01, M-F02, sponge seal ring, column screws, sleeves and nuts, deck plug | to write |
| `puck_top.py` | puck | M-T01 (drum top with neck), pilaster pads, M-X08 | to write |
| `puck_fan.py` | puck | **M-T02 (real, five seat files)**, BP-50 (placed), M2 motor screws, BP-12 (placed); to add: M-FW03, M-FW05, M-FW02, M-FW02b, BP-30, their screws | hat real |
| `puck_head.py` | puck | M-G01, M-G02, M-G03, M-G05, BP-56, BP-57 ring, BP-53 / BP-52 pack (placed from `bought/battery.py`), spacers and shims, M-X09, M-X10 | to write |
| `harness.py` | puck | the cables and wires of B5 with their plugs (`bought/connectors.py`) | to write |
| `boards.py` | skeleton / board job | M-E01, M-E02, M-E03, M-E04 envelopes, KO-E02 | envelopes |

How to add a part: build it in the module's `build(P)` from `params.P` keys only (add a key to `params.py` with its
source first), return a `lib.Part` with `pn`, `name`, `group` ('lid' or 'puck'), `process` (a `fits.PROCESS` key),
`material`, `shape` in the assembled locked position, `density` (or `fixed_mass` for bought), `asm_with` (the
sub-assembly), `asm_step`, `asm_dir`, `owner`, `level`, `rules` (declared minimum wall / hole / web) and `profiles`
(revolved sections, for the wall check). Then add its rows to `checks.py`: `SWEEPS`, `KEYS`, `CLEARANCES`, `ALLOWED`
(only for overlaps by design, each with its reason). `python3 checks.py` must end with 0 FAILED.

Fits by process [arch 2.2, `fits.FIT`]: S 0.3 per side printed static; M 0.6 printed moving; L 0.1 to 0.2 machined
located (toleranced); R machined in printed: 0.3 per side + three crush ribs 0.4 proud, 1.0 wide; C +-0.05 critical;
K 0.5 or more round an unconfirmed bought part; N captive nut pocket AF + 0.3, depth + 0.3, snap bump 0.3; X clearance
holes (M3 3.5 in nylon, 3.4 in metal and sheet; M2 2.4 in nylon, 2.2 in aluminium). Tapped holes are modelled at
tap-drill size (M3 2.5, M2 1.6) and stated on the 2D drawing [brief 10.8 item 4].

---

## Revision record

| Rev | Date | Change |
|---|---|---|
| 2.0 | 28 Nov 2026 | Written for the revision 2 design (replaces the first revision's file in `proto/cad/p1_r1/`). B-0 and C-1 to C-9 found. |
| 2.1 | 28 Nov 2026 | Lower-lid CAD: corrections L-1 to L-5 and readings RL-1 to RL-6 (top of "Conflicts found"); joint row "Magnets and Hall element" changed by L-3 (36 magnets); C-1 closed by brief 10.10 item 2. Sub-assemblies of the lower lid: glass, rim, rim-tube, hub, nut, cartridge, ring, carbon, frame, basket. |
| 4 (lower lid) | 29 Nov 2026 | Brief 10.14 and the audits: rim as one closed band (outer wall, pockets, breather slots), hub window corners and ribs, nut L-slots as cut, cap text and corners, ring rib ends, frame comb, aids; `part_style.py` and the r3 assembly export. Readings RL-7 to RL-9. |
| 4 (upper lid) | 29 Nov 2026 | Brief 10.14 and the audits: head = printed head base M-G01 + head cap M-G02 (18 light slits, black flush screws, one 0.5 shadow line), light arcs M-G06, USB-C stadium and tethered TPU cover M-G07; drum top collar as one ring with two lobes, nuts from the neck bore, engraved LOCK; G-1 to G-13, G-24, G-26, L-1 to L-3, L-5, L-10 to L-12 (L-12 partly); P-14 (worst-case height +0.25, for the lead). |
