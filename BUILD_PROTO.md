# P1 printed test: build one unit from printed parts

This page builds one P1 lid with **every custom part printed in PLA** on your own printer, to hold it, fit it and run it with fake smoke before you order the real parts ([BUILD.md](BUILD.md)).
PLA softens at about 55 C: **cold tests only, never on a hot pan.** Nothing here has been printed yet: the first print is the real test.
**The fan does not run until the firmware is written (it is not written yet).** Everything else can be printed, fitted and handled now.

## 1. Buy for this test

The numbers are the same lines as in BUILD.md. Everything you buy here is used again in the real unit.

| # | Part | Buy | Link | Price USD |
|---|---|---|---|---|
| 1 | Fan motor, FlyFishRC Flash 2004 1800KV | 2 | [Pyrodrone](https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv) | 44 |
| 2 | Battery pack, Jauch 3.7 V 1.9 Ah | 1 | [DigiKey](https://www.digikey.com/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/9560994) | 17 |
| 3 | Six-wire board cable, Molex 15134-0601 | 2 | [DigiKey](https://www.digikey.com/en/products/detail/molex/0151340601/WM15265-ND/6198155) | 11 |
| 3b | Five-way plug, Molex 15134-0501 | 1 | [DigiKey](https://www.digikey.com/en/products/detail/molex/0151340501/6198151) | 5 |
| 4 | Silicone wire 22 AWG, red and black | 1 pack | [Amazon](https://www.amazon.com/dp/B01MFEV8SG) | 9 |
| 5a | Screw M3 x 8, flat head (rim) | 1 pack of 100 | [McMaster-Carr](https://www.mcmaster.com/92125A128/) | 10 |
| 5b | Screw M3 x 8, low head (drum) | 1 pack of 50 | [McMaster-Carr](https://www.mcmaster.com/92855A309/) | 12 |
| 5c | Screw M3 x 8, socket head (head) | 1 pack of 100 | [McMaster-Carr](https://www.mcmaster.com/91292A112/) | 10 |
| 5d | Screw M3 x 5, button head (fan board) | 1 pack of 100 | [McMaster-Carr](https://www.mcmaster.com/92095A177/) | 9 |
| 5e | Washer M3 | 1 pack of 100 | [McMaster-Carr](https://www.mcmaster.com/93475A210/) | 5 |
| 5f | Screw M2 x 6, flat head (light tray) | 1 pack of 100 | [McMaster-Carr](https://www.mcmaster.com/92125A052/) | 10 |
| 5g | Brass insert M3, heat-set | 1 pack of 50 | [McMaster-Carr](https://www.mcmaster.com/94459A130/) | 16 |
| 5h | Brass insert M2, heat-set | 1 pack of 50 | [McMaster-Carr](https://www.mcmaster.com/94459A120/) | 16 |
| 5i | Ball plunger M4 | 3 pieces, or 1 pack if sold in packs | [McMaster-Carr](https://www.mcmaster.com/85015A46/) | 24 |
| 5j | Soldering-iron tip for M3 inserts | 1 | [McMaster-Carr](https://www.mcmaster.com/92160A227/) | 22 |
| 5k | Soldering-iron tip for M2 inserts | 1 | [McMaster-Carr](https://www.mcmaster.com/92160A311/) | 22 |
| 6a | Set screw M3 x 6, dog point (nut lock) | 10 | [Accu](https://accu-components.com/us/dog-point-set-screws/5161-SSD-M3-6-A2) | 4 |
| 6b | Screw M2 x 4, countersunk (motor, fan) | 20 | [Accu](https://accu-components.com/us/countersunk-socket-head-screws/5404-SSK-M2-4-A2) | 8 |
| 6c | Screw M2 x 3, countersunk (motor bell) | 10 | [Aspen Fasteners](https://www.aspenfasteners.com/m2-0-4-x-3mm-din-7991-iso-10642-metric-flat-head-socket-cap-screws-a2-stainless-steel/) | 6 |
| 32 | Hex key set, 1.3 to 10 mm | 1 | [Lowe's](https://www.lowes.com/pd/TEKTON-Assorted-Metric-15-Pieces-Hex-Key-Set/5015632911) | 28 |
| - | PLA filament, any colour (black looks like the real unit) | 2 spools of 1 kg (the parts need about 1.2 kg) | any | 44 |
| - | A little white or natural PLA for the two light parts (5 g; in black the light ring does not show) | a sample or a leftover | any | 0 |
| - | Head circuit board, assembled (M-E01) | 2 (the smallest order) | JLCPCB: [board files](proto/order/JLCPCB/head_board/P1_M-E01_head-board_gerbers.zip), [parts list](proto/order/JLCPCB/head_board/P1_M-E01_head-board_bom_jlc_r4.csv), [placement](proto/order/JLCPCB/head_board/P1_M-E01_head-board_cpl_jlc.csv) | their quote: ____ |
| - | Fan circuit board, assembled (M-E02) | 2 (the smallest order) | JLCPCB: [board files](proto/order/JLCPCB/fan_board/P1_M-E02_fan-board_gerbers.zip), [parts list](proto/order/JLCPCB/fan_board/P1_M-E02_fan-board_bom_jlc.csv), [placement](proto/order/JLCPCB/fan_board/P1_M-E02_fan-board_cpl_jlc.csv) | their quote: ____ |

**Total without the boards: about USD 332 (estimates)**

### Optional

| # | Part | Buy | Link | Price USD |
|---|---|---|---|---|
| 22 | Food-safe grease, Super Lube (a drop on the twist-lock makes it turn smoother) | 1 | [Zoro](https://www.zoro.com/super-lube-3-oz-multipurpose-grease-tube-translucent-white-21030/i/G5124366/) | 11 |
| 31 | Soldering iron 40 W (only if you have none) (for the brass inserts) | 1 | [Zoro](https://zoro.com/weller-corded-soldering-iron-kit-40-w-sp40nkus/i/G205297837) | 30 |

## 2. Print these parts

**[Download all STL files (zip)](build_proto/P1_proto_stl.zip)**

Every file lies in its print position and already carries the supports it needs (they are drawn into the file; the pictures in the last column show them in orange). Slicer settings for all files:

- PLA, nozzle 0.4 mm, layer 0.2 mm, 3 walls, 5 top and 5 bottom layers, infill 25 %, wall generator Arachne (the default).
- **Supports: OFF.** No raft. No brim unless the row says so. Do not turn, scale or mirror a file.
- Print each file once. Where Qty says more (files 15, 16 and 29), the file holds ONE piece: add copies in the slicer up to the Qty.

**Print files 00a, 00b and 00c first (about one hour).**

Files 00a, 00b and 00c are three small test pieces, printed together on one plate (71 minutes for the three in PrusaSlicer, est.). They tell you whether your printer makes holes and threads the size the lid needs. Try each fit below. If one is wrong, change one setting in the slicer (PrusaSlicer: Print Settings > Advanced > "XY Size Compensation", 0 at the start), in steps of 0.05, and print the three again.

Bambu Studio and OrcaSlicer: two boxes, "X-Y contour compensation" = the same value and "X-Y hole compensation" = the same value with the sign turned round; Cura: "Horizontal expansion" = the same value.

Write the value that works on the printer and use it for every other file.

- **Ring (00b) on the bolt (00a):** starts by hand and turns down to the flange (the flat collar) with two fingers; it rocks a little on the thread and stops rocking on the flange. Binds or will not start: -0.05. So loose that it starts crooked: +0.05. The hub and the clamp nut have the same thread.
- **Bolt's pin in the plate's 20.4 hole (00c):** the plate goes on by hand without pushing and rocks a little. Must be pushed or twisted on: -0.05.
- **Pin in the 20.6 hole:** goes on and off loosely, turns without force, rocks clearly more than in the 20.4 hole. No easier than the 20.4 hole: -0.05.
- **Pin in the ribbed hole (the thick boss at the plate's right end, three small ribs inside):** the bolt's pin pushes into it with a thumb and does not fall out when the plate is turned over. If it needs a tool: -0.05. Nine kinds of fit in the lid are made with ribs like these (pilot sleeve, plugs, screw caps, hat, shroud, button keeper, USB plug, window segments, top grid).
- **Ring's lug in the plate's slot, edge-on:** slides in and out with no force and rattles. Must be pushed: first raise "Elephant foot compensation" by 0.1, then -0.05. Play clearly over 1 mm: +0.05.
- **Inserts:** set an M3 insert (#5g) and an M2 insert (#5h) as steps 24 and 25 say (iron at about 200 C, est.), light pressure, flush. Then an M3 x 5 (#5d) into the M3 insert and an M2 x 6 (#5f) into the M2 insert, by hand, until the head sits and the screw stops turning easily, then stop. Plastic bulges round an insert: -0.05. An insert turns with the screw or pulls out by hand: +0.05.
- **Self-cut holes:** an M3 x 8 socket head (#5c, 2.5 mm key) into the small M3 hole and an M2 x 6 (#5f) into the small M2 hole cut their thread at a firm, steady turn; each until the head sits and the screw stops turning easily, then stop. They do not pull out by hand. The M3 needs a hard push to start: -0.05. A screw turns with almost no resistance or does not hold: +0.05.

**Then the dome's test slice (file 01, about 3 hours):** print it before the dome (file 04, about 32 hours) and take its web (the support drawn into the file, orange in the pictures) out as step 6 says.

| # | Part | Qty | File | Print time each | PLA g each | Special setting | Supports to pull off |
|---|---|---|---|---|---|---|---|
| 00a | Fit test, bolt (M-X20a) | 1 | [00a_M-X20a_fit-test-bolt.stl](build_proto/stl/00a_M-X20a_fit-test-bolt.stl) | 20 min | 5 | print the three fit test pieces together, before anything else | - |
| 00b | Fit test, ring (M-X20b) | 1 | [00b_M-X20b_fit-test-ring.stl](build_proto/stl/00b_M-X20b_fit-test-ring.stl) | 10 min | 3 | with 00a | - |
| 00c | Fit test, plate (M-X20c) | 1 | [00c_M-X20c_fit-test-plate.stl](build_proto/stl/00c_M-X20c_fit-test-plate.stl) | 35 min | 6 | with 00a | - |
| 01 | Dome test slice (M-D01) | 1 | [01_M-D01_dome-test-slice.stl](build_proto/stl/01_M-D01_dome-test-slice.stl) | 3.0 h | 34 | brim 5 mm; print it before the dome (file 04) | 1 piece ([picture](proto/cad/p1/fdm/out/png/M-D01_dome-test-slice.png), [from below](proto/cad/p1/fdm/out/png/M-D01_dome-test-slice_below.png)) |
| 02 | Seat ring, rim under the dome (M-D02) | 1 | [02_M-D02_seat-ring.stl](build_proto/stl/02_M-D02_seat-ring.stl) | 9.6 h | 134 | clean bed; let it cool on the bed | - |
| 02b | Seat ring, trimmed for a 320 mm bed (M-D02) | 1 | [02b_M-D02_seat-ring_for-320-bed.stl](build_proto/stl/02b_M-D02_seat-ring_for-320-bed.stl) | 8.6 h | 117 | **only if your bed is 320 mm deep: print this INSTEAD of file 02 (pans up to 318 mm across); clean bed; let it cool on the bed** | - |
| 03 | Top ring, rim over the dome (M-D05) | 1 | [03_M-D05_top-ring.stl](build_proto/stl/03_M-D05_top-ring.stl) | 2.5 h | 32 | brim 5 mm | - |
| 04 | Dome (printed stand-in for the glass) (M-D01) | 1 | [04_M-D01_dome.stl](build_proto/stl/04_M-D01_dome.stl) | 32 h | 410 | brim 5 mm; the longest print; clean bed | 6 pieces ([picture](proto/cad/p1/fdm/out/png/M-D01_dome.png), [from below](proto/cad/p1/fdm/out/png/M-D01_dome_below.png)) |
| 05 | Hub (M-H01) | 1 | [05_M-H01_hub.stl](build_proto/stl/05_M-H01_hub.stl) | 2.7 h | 30 | infill 99 %; 4 walls; 10 C hotter than your usual PLA setting | 3 pieces ([picture](proto/cad/p1/fdm/out/png/M-H01_hub.png)) |
| 06 | Clamp nut (M-H02) | 1 | [06_M-H02_clamp-nut.stl](build_proto/stl/06_M-H02_clamp-nut.stl) | 2.7 h | 32 | - | 6 pieces ([picture](proto/cad/p1/fdm/out/png/M-H02_clamp-nut.png)) |
| 07 | Cartridge cap (M-C01) | 1 | [07_M-C01_cartridge-cap.stl](build_proto/stl/07_M-C01_cartridge-cap.stl) | 9.7 h | 98 | - | 18 pieces ([picture](proto/cad/p1/fdm/out/png/M-C01_cartridge-cap.png)) |
| 08 | Nozzle ring (M-C02) | 1 | [08_M-C02_nozzle-ring.stl](build_proto/stl/08_M-C02_nozzle-ring.stl) | 35 min | 7 | - | - |
| 09 | Basket (M-K01) | 1 | [09_M-K01_basket.stl](build_proto/stl/09_M-K01_basket.stl) | 6.1 h | 66 | - | 12 pieces ([picture](proto/cad/p1/fdm/out/png/M-K01_basket.png)) |
| 10 | Filter frame (M-C10) | 1 | [10_M-C10_filter-frame.stl](build_proto/stl/10_M-C10_filter-frame.stl) | 4.2 h | 38 | brim 5 mm; clean bed, glue stick | 22 pieces ([picture](proto/cad/p1/fdm/out/png/M-C10_filter-frame.png)) |
| 11 | Filter top grid (M-C11) | 1 | [11_M-C11_top-grid.stl](build_proto/stl/11_M-C11_top-grid.stl) | 5 min | under 1 | - | - |
| 12 | Lower drum (M-FW01) | 1 | [12_M-FW01_lower-drum.stl](build_proto/stl/12_M-FW01_lower-drum.stl) | 8.0 h | 79 | brim 5 mm | 15 pieces ([picture](proto/cad/p1/fdm/out/png/M-FW01_lower-drum.png), [from below](proto/cad/p1/fdm/out/png/M-FW01_lower-drum_below.png)) |
| 13 | Pilot sleeve (M-F02) | 1 | [13_M-F02_pilot-sleeve.stl](build_proto/stl/13_M-F02_pilot-sleeve.stl) | 20 min | 5 | brim 5 mm | - |
| 14 | Inlet guard (M-F01) | 1 | [14_M-F01_inlet-guard.stl](build_proto/stl/14_M-F01_inlet-guard.stl) | 15 min | 2 | - | - |
| 15 | Plunger plug (M-F04) | 3 | [15_M-F04_plunger-plugs_x3.stl](build_proto/stl/15_M-F04_plunger-plugs_x3.stl) | under 5 min | under 1 | with the caps (file 16) | - |
| 16 | Screw cap (M-F05) | 4 | [16_M-F05_screw-caps_x4.stl](build_proto/stl/16_M-F05_screw-caps_x4.stl) | under 5 min | under 1 | print the 4 caps and the 3 plugs together on one plate | - |
| 18 | Drum top (M-T01) | 1 | [18_M-T01_drum-top.stl](build_proto/stl/18_M-T01_drum-top.stl) | 11 h | 89 | clean bed, glue stick | 20 pieces ([picture](proto/cad/p1/fdm/out/png/M-T01_drum-top.png)) |
| 19 | Motor hat (M-T02) | 1 | [19_M-T02_hat.stl](build_proto/stl/19_M-T02_hat.stl) | 35 min | 6 | - | 1 piece ([picture](proto/cad/p1/fdm/out/png/M-T02_hat.png)) |
| 20 | Fan wheel (M-FW02) | 1 | [20_M-FW02_fan-wheel.stl](build_proto/stl/20_M-FW02_fan-wheel.stl) | 1.8 h | 16 | - | 1 piece ([picture](proto/cad/p1/fdm/out/png/M-FW02_fan-wheel.png)) |
| 20b | Fan wheel shroud (M-FW02b) | 1 | [20b_M-FW02b_fan-shroud.stl](build_proto/stl/20b_M-FW02b_fan-shroud.stl) | 15 min | 3 | - | - |
| 23 | Head base (M-G01) | 1 | [23_M-G01_head-base.stl](build_proto/stl/23_M-G01_head-base.stl) | 1.6 h | 15 | - | 5 pieces ([picture](proto/cad/p1/fdm/out/png/M-G01_head-base.png), [from below](proto/cad/p1/fdm/out/png/M-G01_head-base_below.png)) |
| 24 | Latch bolt (M-G09) | 1 | [24_M-G09_latch-bolt.stl](build_proto/stl/24_M-G09_latch-bolt.stl) | under 5 min | under 1 | - | - |
| 26 | Spreader plate (M-G05) | 1 | [26_M-G05_spreader-plate.stl](build_proto/stl/26_M-G05_spreader-plate.stl) | 10 min | 3 | - | - |
| 27 | Light tray (M-G06) | 1 | [27_M-G06_light-tray.stl](build_proto/stl/27_M-G06_light-tray.stl) | 25 min | 4 | white or natural PLA | - |
| 28 | Head cap (M-G02) | 1 | [28_M-G02_head-cap.stl](build_proto/stl/28_M-G02_head-cap.stl) | 1.2 h | 12 | the bed face is the seen top: use your best sheet | 8 pieces ([picture](proto/cad/p1/fdm/out/png/M-G02_head-cap.png), [from below](proto/cad/p1/fdm/out/png/M-G02_head-cap_below.png)) |
| 29 | Window segment (M-G08) | 3 | [29_M-G08_window-segment_x3.stl](build_proto/stl/29_M-G08_window-segment_x3.stl) | under 5 min | under 1 | white or natural PLA; the three on one plate; brim 3 mm | - |
| 30 | Button (M-G03) | 1 | [30_M-G03_button.stl](build_proto/stl/30_M-G03_button.stl) | under 5 min | under 1 | - | - |
| 31 | Button keeper (M-G03b) | 1 | [31_M-G03b_button-keeper.stl](build_proto/stl/31_M-G03b_button-keeper.stl) | under 5 min | under 1 | - | - |
| 32 | USB plug (M-G07) | 1 | [32_M-G07_usb-plug.stl](build_proto/stl/32_M-G07_usb-plug.stl) | under 5 min | under 1 | - | - |
| 33 | Hub spanner (tool) (M-X06a) | 1 | [33_M-X06a_hub-spanner.stl](build_proto/stl/33_M-X06a_hub-spanner.stl) | 3.0 h | 44 | - | - |
| 34 | Nut key (tool) (M-X06b) | 1 | [34_M-X06b_nut-key.stl](build_proto/stl/34_M-X06b_nut-key.stl) | 2.3 h | 30 | - | - |
| 35 | Practice block (tool) (M-X10) | 1 | [35_M-X10_practice-block.stl](build_proto/stl/35_M-X10_practice-block.stl) | 55 min | 9 | - | - |

**All parts for one lid: about 106 hours of printing and 1.2 kg of PLA (est. by the slicer PrusaSlicer; your printer may differ).**

## 3. Assembly

Nothing has been built yet. If a step does not work as written, stop and write down what happened.
"#5a" is line 5a of section 1 (the same line as in BUILD.md); "file 04" is line 04 of the print table in section 2. "J1" to "J5" are the sockets printed on the circuit boards.
This build is dry: no silicone, sealant, gasket, foil, thread glue or paint, and no filter to make. It comes apart again.

### Tools

- Hex keys 1.3, 1.5, 2.0 and 2.5 mm (#32). Check that the 1.3 mm key is in the set.
- Soldering iron with a 1/4 in tip socket (#31 if you have none) and the two insert tips (#5j for M3, #5k for M2).
- Flat pliers, a flat blade (a paint scraper or a wide chisel), a sharp knife, a 2 mm flat screwdriver, a multimeter, a sewing needle, a black marker, masking tape, a torch, a fine file, a steel ruler, a pencil.
- From the house: printer paper, paper towel, a bowl 20 to 26 cm across with a folded towel in it (the "bowl stand"), a mug, a 5 V USB-C phone charger, a cold, empty pan that the lid fits.
- Fake smoke: a fog machine or a smoke pen; or an incense stick and a lighter.
- Superglue (any): only if you fix the fan's shroud with glue instead of the iron, or to mend a broken part.
- Printed tools: hub spanner (file 33), nut key (file 34), practice block (file 35).
- **How hard to turn a screw (every screw in this lid):** turn it in until the head sits and the screw stops turning easily, then stop. Never more: a plastic thread strips.
- **Push-in terminals (on both boards):** press the terminal's button with the 2 mm screwdriver, push the wire in (8 mm stripped), let go, tug: it must not move.

### Before you start

1. Six-wire cable (#3): with the meter, pin 1 must beep to pin 1, and so on to pin 6. If pin 1 beeps to pin 6, re-pin one plug with the needle: swap 1 and 6, then 2 and 5, then 3 and 4, and check again.
2. Link plug (#3b): with the needle, pull all five wires out of one plug, and one wire out of the other plug. Push that wire's two ends into holes 2 and 3 of the empty plug until they click. Check: hole 2 beeps to hole 3.
3. Battery (#2): meter across its wires: 3.0 to 4.2 V, red is plus. Keep it away from the lid until the head.
4. Motor (#1): with the ruler: the four screw holes in its base are 12 mm apart across the middle (centre to centre), the two in the face of its turning can 5 mm apart, and the can is no more than 27 mm across. If not, stop and report before you print files 19 and 20.

### After printing

Take the support pieces off each part once it has cooled (the pictures show them orange; your print is one colour). Pull them; never cut or lever against a face the part fits on. The number of pieces is the one in the print table.

5. Fit test (files 00a, 00b, 00c): try it as section 2 says, before you print anything else; keep the slicer setting it gives you for every other file.
6. Dome test slice (file 01), printed before the dome, 1 piece: cut the brim off. Turn the slice over. Grip the web's tab with flat pliers, twist the web a little along the ring to break it free, then pull it straight out along the dome's axis. Do not rock it. A ring that stays comes out alone with the pliers. Pass: it came out by hand, no web is left on the land (the flat ring round the hole), and the stair's edges (the small steps in the underside, outside the web) are not curled up. If not, stop and report before you print the dome. The slice is not part of the lid.
7. Seat ring (file 02, or 02b): let it cool on the bed before you take it off. No supports.
8. Top ring (file 03): cut the brim off the seen edge with the knife.
9. Dome (file 04), 6 pieces: cut the brim off the foot and run the knife round the foot's lower outer edge. Turn the dome over. Take the 6 web pieces out one by one: grip the tab with flat pliers, twist the piece a little along the ring to break it free, then pull it straight out along the dome's axis. Do not rock it: a stiff piece presses its rings into the dome. A ring that stays comes out alone with the pliers, outer rings first. Never lever on the flat land round the hole: scrape it clean with the flat blade.
10. Hub (file 05), 3 pieces: lift the hub straight up out of its pieces; pull out any piece that stays by its tab. Scrape whiskers off the undersides of the three lugs (the small hooks round its edge) with the flat blade; never sand the lug tops or the ball track.
11. Clamp nut (file 06), 6 pieces: lift the nut straight up off its pieces; pull out any piece that stays by its tab.
12. Cartridge cap (file 07), 18 pieces: the 12 inside pull down by their tabs (reach in through the chimney), the 3 on the shoulder off by their tabs, the 3 small ones under the ears with flat pliers. Scrape whiskers off the ears' undersides with the flat blade.
13. Basket (file 09), 12 pieces: lift the basket off the bed and turn it over. Pull each piece straight away from the flange by its tab: straight up out of the turned-over basket, not outward. Then run the flat blade once through the slit under each of the three arms: each arm must spring out by finger pressure.
14. Filter frame (file 10), 22 pieces: lift the frame off the bed with its brim and turn it over. Cut the 4 thin round bed ears and the brim off the ends of the two finger tabs with the knife, the blade flat on the tab's end. Then pull off the other 18 by their tabs: the 12 round the ring off the flange's underside, the 3 down from under the spokes, the 3 down out of the cup.
15. Lower drum (file 12), 15 pieces: cut the brim off the outside edge with the blade. Turn the drum over and pull the 12 big pieces out by their tabs in the open centre (flat pliers, straight out). Then in each of the three lug channels (the slots the hub's lugs run in) grip the inner fin of the small piece on the foot and slide it inward out. Scrape any whisker off the pocket roofs.
16. Pilot sleeve (file 13): cut the brim off.
17. Drum top (file 18), 20 pieces: turn it over. Cut the 4 thin round bed ears off the column ends with the knife held flat on the column end. Lift out the 12 web pieces by their grip bars (flat pliers); then the 4 small combs under the pilasters (the four ribs inside the drum top's wall).
18. Motor hat (file 19), 1 piece: press the round tab in the centre hole from the top: the piece drops out of the motor pocket.
19. Fan wheel (file 20), 1 piece: pull the small piece out of the cup by its middle bar with flat pliers (it comes out towards the back plate).
20. Head base (file 23), 5 pieces: the 4 small combs from under the four keys (outward, pliers), the 1 out of the USB window (outward). Then press the spring tongue in its slit with a finger: it must move freely; if its first layer stuck to the floor, free it with the knife.
21. Head cap (file 28), 8 pieces: the 4 combs in the pockets by the edge of their strip on the inside (flat pliers, inward); the 3 in the window slots and the 1 in the USB opening by their tabs, outward (peel them off the bed side first). Do not scrape the lip faces.
22. Set the head cap on the head base (file 23) once and turn it: any rub is a stub to file off.
23. Window segments (file 29): cut the brim off each of the 3.

### Inserts (do these first, on the bare parts)

24. How to set an insert: iron at about 200 C (est.; PLA melts much lower than the nylon of the real parts) with the right tip; insert on the hole, knurled end down; let it sink by its own heat with a light push, iron upright; stop when it stands a hair proud.
25. At once press the steel ruler flat on it and hold one minute while it cools (not a printed tool). Trim any raised ring of plastic flat with the knife. Check: a screw turns in by hand.
26. Practise first on the practice block (file 35), long side towards you. Back row, left to right: two M3 inserts (#5g), two M2 inserts (#5h). Front row: an M3 x 8 (#5c, 2.5 mm key) into the first hole and an M2 x 6 (#5f, 1.3 mm key) into the second: each cuts its thread; turn it until the head sits and the screw stops turning easily, then stop.
27. Practice block, the two countersunk holes at its right end: one rim screw (#5a, 2.0 mm key) into each, until the head sits and the screw stops turning easily, then stop. Feel how that is: the 12 rim screws are done once that way, with no dry run.
28. Practice block, third hole of the front row: one ball plunger (#5i), with the 2 mm screwdriver. Note which end of the plunger has the slot, then turn it out again: it is one of the three for the lid.
29. Drum top (file 18), upside down: four M3 inserts (#5g) into the ends of the four round columns, flush.
30. Drum top, right way up: four M3 inserts (#5g) into the four holes on top of the neck: flush or up to 0.1 mm proud, never below.
31. Head base (file 23): four M2 inserts (#5h) into the four posts, flush or up to 0.1 mm below, never proud. Go slowly: the post wall is thin; if it bulges, shave it with the knife.

### Lower lid

32. Rim check, no screws: top ring (file 03) face down on a towel; lower the seat ring (file 02) onto it, walls down; turn the seat ring clockwise until it stops. Press it down by hand. Check: printer paper does not enter the joint all round; through three screw holes with the torch, the top ring's hole is in the middle of the seat ring's hole.
33. Stick one strip of masking tape across the joint on the outside and cut it along the joint (the "tape mark"). Lift the rings apart.
34. Rim: seat ring on the table, walls up; dome (file 04) on it, hole up: its foot drops inside the wall, without force.
35. Top ring on, bosses (the raised screw blocks) down, its half of the tape mark 1 to 3 mm right of the seat ring's half. Turn it clockwise until it stops: the two halves line up.
36. Tape the rings together with four strips of masking tape round the edge. Turn the lid over into the bowl stand. Check through one screw hole with the torch: the hole is in the middle.
37. 12 rim screws (#5a), no grease, 2.0 mm key: start all 12, 3 turns each, before you tighten any.
38. Tighten in a star pattern: each until its head sits in its seat and the screw stops turning easily, then stop. Pull the tape off. Check: no gap in the joint; no head stands out of its hole in the flat underside (lay the ruler across).
39. Turn it right way up for a last look: the dome sits evenly and does not move when pushed.
40. Hub spanner (file 33) flat on the table, the face with the chamfered edges up. Hub (file 05) on it, sleeve up, its three blocks dropped into the notches (the wide notch takes the wide block: it goes on one way only).
41. Lower the rim upside down over the hub's sleeve until the dome's hole sits on the hub's flange. Keep a hand on the rim while you work: the lid stands on the hub only.
42. Clamp nut (file 06), its six posts up: run it onto the hub's sleeve by hand, clockwise, until it touches the dome. The thread is coarse (3 mm a turn).
43. Hold the spanner's handle down on the table with one hand. With the other, put the nut key (file 34) on the nut's six posts from above, tongue up and away from the dome, press it down and turn it clockwise in short strokes.
44. After each stroke, let go of the key and try to twist the lid by its dome: as soon as the dome no longer turns on the hub by hand, stop. Never hang your weight on the printed tools, never use a lever on them.
45. Lock: turn the nut on a little until one of its three lump holes lines up with a notch of the hub (one meets a notch every 10 degrees). Look down the hole: you must see the notch's slot, not the end of the hub's sleeve.
46. Set screw (#6a) into that hole, 1.5 mm key; it cuts its own thread. Stop when its end is flush with the lump's face it went in from. If it stops before that, turn it back out, move the nut a hair and try again.
47. Lid still upside down on the spanner: lay the nozzle ring (file 08) in the dome round the nut, ribs towards the dome.
48. Cartridge cap (file 07), chimney first, through the ring: ears into the nut's three openings, push, turn 20 degrees clockwise until it stops. Upside down it cannot lock yet: keep it at the stop.
49. Top grid (file 11) into the frame's cup: press it in at each of its three tabs in turn, with a thumb (the small ribs crush a little the first time). A knife tip under its rim takes it out.
50. Filter frame (file 10) into the cap, cup first, any angle: it drops in empty and lies loose. No filter, no carbon.
51. Basket (file 09) on: notches over the keys, push it straight down until the three arms click. Do not twist it.
52. Hold the cap at its stop with one hand (by the basket: it is keyed to the cap), lift the lid off the spanner and turn it right way up: the cap drops into its locked place and the nozzle ring onto the cap's six rests. The ring lies loose and may move a little: that is right for this test. Check now: the cap does not turn back without being lifted first.

### Upper lid

53. Fan wheel shroud (file 20b): lay the fan wheel (file 20) on its back plate; press the shroud, flat face down, onto the eleven tenons (the small pegs on the blade tips) with both thumbs, round the ring, until it sits on every blade.
54. Touch each tenon's tip with the iron, about 200 C (est.); the M3 insert tip is fine. Press it flat into its pocket (or one small drop of superglue on each tip). Check: run a fingernail over the shroud's outer face: nothing stands above it. Never run the fan before this is done.
55. Drum top (file 18) upside down on a mug. Press the motor hat (file 19) into the opening, key into the notch, pushing on the hat's own flange until it stops (a firm push).
56. Motor (#1) into the hat's pocket, leads through the slot. Hold it in with a strip of masking tape across the pocket, stand the drum top right way up on the mug (the motor hangs inside the mug), and drive four M2 x 4 screws (#6b) down through the neck into the motor, 1.3 mm key: each until its head sits flush and the screw stops turning easily, then stop. One that stops early is too long: do not force it. Then pull the tape off.
57. Fan circuit board (M-E02, section 1) over the neck, motor leads up through its slot, onto the three posts: three M3 x 5 screws (#5d) with washers (#5e), 2.0 mm key: each until the head sits and the screw stops turning easily, then stop. No thermal pad.
58. Motor leads into fan board socket J1 (MOTOR), any order. A U of red wire (#4) 30 mm long into socket J3 (THERMOSTAT). The link plug into socket J5 (DRUM CABLE) until it clicks. The motor never runs without these two.
59. Six-wire cable into fan board socket J4 (HEAD CABLE). Two 140 mm supply wires (#4) into socket J2 (SUPPLY IN): red into +, black into −. Tug each wire.
60. Drum top upside down on the mug again. Set the fan wheel's cup over the motor's bell (it is loose round it by design); turn it until its two holes meet the bell's two threads.
61. Two M2 x 3 screws (#6c) through the wheel into the bell, 1.3 mm key: both in loosely first, then each until its head sits and the screw stops turning easily, then stop. The heads stand a little proud (about 0.4 mm): that is right. If a screw stops turning before its head sits, do not force it: stop and report.
62. Check: hold a pencil tip just clear of the wheel's rim and spin the wheel by hand: the gap must not visibly open and close, and no sound. If it does, loosen both screws, turn the wheel half a turn, and tighten them again the same way.
63. Lower drum (file 12) upside down. Inlet guard (file 14) into its recess, pips towards the drum; centre it by eye. It stays a little loose.
64. Pilot sleeve (file 13), flange first, straight into the drum's bore until its flange stops (a firm push, no turning). Check: the sleeve cannot be moved by hand.
65. Ball plungers (#5i): the lower drum has three plunger holes. Each goes right through: from the drum's flat top face (the face the drum top covers later) to the end of a small round post inside the drum, beside a lug channel.
66. Slot at the other end from the ball (you saw it on the practice block): drum right way up, plunger into the hole in the top face, ball first. Slot at the ball end: drum upside down, plunger into the post's end, plain end first.
67. Turn each plunger in with the 2 mm screwdriver, slowly, until the ball's end is level with the end of the post (look at it from inside the drum). It cuts its own thread: do this once only.
68. Set the plungers, once and for good: this is the last time you can reach them without opening the drum. Lower drum alone onto the finished lower lid's hub: set it on the hub and turn it slowly until it drops (it drops at one place only), then clockwise to the stop. Press the drum's edge above one plunger: you feel a small knock.
69. Turn that plunger in a quarter turn at a time until the knock is gone, then stop. Expect two or three quarter turns before the knock goes (est.). Never keep turning until it goes hard: it sits in a thread it cut in the plastic. The same at the other two.
- Slot at the back end (it shows at the top of the hole): turn it from above, through the hole, with the drum on the hub.
- Slot at the ball end: lift the drum off, turn the plunger from below a quarter turn, put the drum back and feel again.
70. Check: twist the drum off and on three times: free turn, rising resistance, clack, firm stop; no knock. If the twist is stiff or will not start, back each plunger out a quarter turn. Draw a marker line across each plunger's end and the drum's top face.
71. Plunger plugs (file 15): press one into the top of each plunger hole until its head sits down. A plug that is loose may be left out.
72. Close the drum: twist the lower drum off the lower lid and set it onto the drum top (still upside down on the mug), wires inside. In each of the four pockets an M3 x 8 low-head screw (#5b), 2.0 mm key: until the head sits and the screw stops turning easily, then stop.
73. Check: a ruler across each pocket does not touch the screw head. Then press a screw cap (file 16) into each pocket by thumb, ribs first, flush.

### Head

74. Latch bolt (file 24) into its guide on the head base (file 23) from above, pushing the spring tongue back with it. Check: pushed in with a finger, it springs back out by itself.
75. Head base onto the top of the neck: supply wires up the back slot, six-wire cable up the front slot.
76. At each of its four bosses a washer (#5e) and an M3 x 8 socket-head screw (#5c), 2.5 mm key: until the head sits on its washer and the screw stops turning easily, then stop. No spacers, no silicone. Check: the base does not rock.
77. Spreader plate (file 26) flat on the floor's recess (no sponge, no silicone under it).
78. Head circuit board (M-E01, section 1): with the marker, blacken a 10 mm strip on its underside beside the USB socket, and its edge over the socket.
79. Supply wires into head board socket J3 (FAN): red into +, black into −. Six-wire cable into socket J5 (the six-pin socket) from below. Check: head board J3 + beeps to fan board J2 +.
80. Battery (#2), USB unplugged: meter it again (red is plus). Into its pocket, wire end left. The pack lies loose in its pocket. Red into socket J2 +, black into J2 −.
81. Lay a small folded piece of paper towel on top of the pack, so that it cannot rattle. Never clamp or squeeze the pack.
82. Fold the wire slack beside the posts. Lower the board onto the four posts 1.2 mm towards the cook, then slide it back until it stops. Check: no wire outside the rim wall.
83. Light tray (file 27) on the board. It must lie flat: each small wall stands just outside an LED; if a wall sits on an LED, pare its inner face with the knife. Four M2 x 6 screws (#5f) through tray and board into the posts, 1.3 mm key: each until the head sits flush and the screw stops turning easily, then stop.
84. Head cap (file 28) upside down: press the three window segments (file 29) into their slots from inside, ends first. No foil, no glue.
85. Button (file 30) into the cap's hole from inside, cone up; press the button keeper (file 31) into the recess round it until it sits flat. Check: the button rattles freely and does not fall out when the cap is turned over.
86. USB plug (file 32) into the cap's opening from outside, tab out.
87. Cap on: hold it 12 degrees clockwise of home (the USB opening about 8 mm left of the socket), lower it straight down, turn it anti-clockwise until it clicks. Check: a shadow line all round (it may be a little uneven: the printed cap has some play); the button may rattle, that is by design.
- If the cap is stiff in its last bit of turn: a few strokes of the fine file on each of the four small lands on the base.
- The light tray and the window segments show the lit band only if they are printed in white or natural PLA.

### First fitting

88. Hold the upper lid by the head. Set it down on the lower lid with the word LOCK a little to the right of centre (about 30 degrees: two finger-widths at the drum's edge), let it drop (if it stays high, turn it slowly clockwise until it drops), then turn it clockwise until LOCK faces the cook and it clicks.
89. Check: it drops in at one place only; locked, pressing the drum's edge and pushing the head sideways gives no knock; lifted gently by the head, nothing moves.
90. Twist it off and on five times. If it is too stiff: first a drop of grease (#22, optional) under each of the hub's three blocks. If it is still stiff, open the drum as in the last step of this section, pull the three plugs with the knife tip under their heads, back each plunger out a quarter turn (from its slotted end, as when you set it), put the plugs back and close the drum. Check: no screw head shows anywhere.
91. The next day, check the 12 rim screws (lower lid upside down in the bowl stand). If one has gone slack, turn it until its head sits again, then stop. The 2 wheel screws are checked once after the first run (last step of this section). The head, light tray, fan board and motor screws: the first time that part is opened for another reason; or if something rattles or feels loose: then open that part and seat its screws again the same way.
92. Opening the head: USB plug out, push the 1.3 mm key straight into the pinhole on the cap's left side, about 3 mm (est.); with the key in, turn the cap clockwise about 12 degrees and lift it off. It goes back on as in the last step of "Head".
93. First power-on, only once the firmware exists (it is not written yet): head's cap off, a 5 V USB-C charger into the head board's socket: the lights fill one after another. Unplug when it is full. Cap back on.
94. Hold the button 0.6 s (press the button in its middle): the fan starts. Upper lid off and upside down, at Low: seen from below the wheel turns clockwise. If not, change the direction in the firmware.
95. After this first run, check the two wheel screws once: upper lid upside down in the bowl stand, the 4 screw caps out with a knife tip, the 4 drum screws out, lift the lower drum off. If a wheel screw has gone slack, turn it until its head sits again, then stop. Close the drum again as in "Upper lid": the four drum screws are seated again the same way, then the caps back in.

### Using it

96. **Cold tests only. PLA softens at 55 C. Nothing is cooked under this lid.**
97. Room-temperature air only: never on a warm pan, never over a hob. Stop the fan at once if the wheel rubs or does not spin up. If the drum top over the motor is too warm to keep a finger on, stop and let it cool.
98. The fan only runs once the firmware exists. Press the button in its middle. Hold it 0.6 s: on. Short press: next speed (one, two, three lights). Hold 2 s: off.
99. Fake smoke: a fog machine or a smoke pen aimed into the cold, empty pan; or a lit incense stick lying in it, its glowing tip at least 5 cm below the lid. Lid on, fan on at the highest speed. Watch where the smoke goes: in through the middle, out at the drum's seam. Note any that escapes at the rim. Then fan off, lid off, smoke out.
100. Lift the lid by the head gently; never yank it: the hub's lugs and the drum's three feet are printed plastic. A lug that snaps: superglue, or print the hub again (about 3 hours).
101. Upper lid off: turn the head anti-clockwise and lift.
102. Basket off (lower lid upside down): pull it straight off, do not twist it; lift the frame out by both its tabs together.
103. Charging: open the head as in "First fitting" and charge with the head's cap off, so that the charger's heat can get out (the real unit has a metal plate for that). Any 5 V USB-C charger. Unplug when it is full. The fan never runs while it is plugged in.
104. No water on the upper lid, no printed part in the dishwasher or in hot water (it warps). Wipe with a damp cloth.

## 4. What is different from the real unit

| Part | What is different from the real unit |
|---|---|
| Seat ring, top ring (files 02, 03) | PLA instead of aluminium; no red pan seal (the underside is flat plastic, so it does not seal on the pan), and the 12 rim screws cut their own thread in the plastic. |
| Dome (file 04) | Solid PLA instead of glass: you cannot see through it, and it sits on printed ledges instead of soft gaskets and tube. |
| Hub, clamp nut (files 05, 06) | A coarse printed thread instead of a fine machined one; they clamp the dome plastic on plastic with no gaskets; the hub's lugs are weaker than aluminium: lift gently. |
| Cartridge cap, nozzle ring (files 07, 08) | Wider ears for PLA; rigid rests instead of soft pads, so the nozzle ring lies loose; the nozzle gap may print 5 to 14 % wider than the real one. |
| Basket, filter frame, top grid (files 09, 10, 11) | No filter paper, carbon or mesh: the frame goes in empty and lies loose; the basket clicks on with three spring arms instead of a cord, and its cone is steeper. |
| Lower drum, pilot sleeve, inlet guard, plugs, caps (files 12 to 16) | No steel sleeves or silicone: solid plastic columns and crush ribs; the inlet guard lies a little loose; the fresh-air ring beside the sleeve is about 8 % smaller (est.); the drum's three feet are weaker than the real ones: lift gently. |
| Drum top, motor hat (files 18, 19) | No sponge pads, thermal pad or paste; PLA does not take the motor's heat away like aluminium. |
| Fan wheel and shroud (files 20, 20b) | Printed in two pieces and joined; centred by its two screws, not on the shaft, so it is not balanced like the real one (about 1 N of shaking force at 8000 rpm if it is 0.1 mm off centre, est.) and hums more. |
| Head base, latch bolt, spreader plate (files 23, 24, 26) | No spacers, silicone, sponge or foil (solid plastic in their place); the latch spring is a printed tongue; the battery lies loose under paper towel. |
| Light tray, window segments (files 27, 29) | White PLA instead of white nylon: the light band looks different; the segments are held by ribs, not glue. |
| Head cap, button, keeper, USB plug (files 28, 30, 31, 32) | A hard button that rattles a little instead of a soft sealed one; a push-in plug that is not tied on; the cap has a little play; nothing in the head is sealed; no metal plate takes the charger's heat away: charge with the cap off. |
| Hub spanner, nut key, practice block (files 33, 34, 35) | Thick PLA instead of steel; the lid stands upside down on the spanner while the nut is tightened. |

**What this test tells you:** whether every part prints and goes together with your hands and the listed keys; how the twist-lock, the cap, the basket and the head's cap feel to open and close; whether the screws, inserts and boards sit where they should; and, once the firmware exists, where fake smoke goes with the fan on.

**What it cannot tell you:**
- How much smoke the real filter catches: there is no filter, so the fan moves more air than the real lid will, and the smoke capture looks better than it will be. Smell removal is not tested at all.
- How the real parts feel and sound: PLA is not aluminium or nylon; stiffness, weight and sound differ. The printed fan wheel hums more, and three parts lie loose and may tick when you shake the lid (the empty filter frame, the nozzle ring and the inlet guard; in the real unit the filter's seal and soft pads hold them).
- What you see through the lid: the printed dome is not see-through.
- Anything about heat: the test is cold, PLA softens at 55 C, and the head is charged with its cap off.

## 5. Cost of the test

| What | USD |
|---|---|
| Parts to buy (they are used again in the real unit) | 288 (est.) |
| PLA filament | 44 (est.) |
| Two circuit boards, assembled | from the JLCPCB quote: ____ |
| **Total** | **____** |

<!-- Written by build_proto/make_build_proto_md.py. Do not edit by hand: change the data or the three texts in build_proto/ and run it again. -->
