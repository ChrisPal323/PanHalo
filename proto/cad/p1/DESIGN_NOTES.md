# P1 CAD package: design notes (release r4 at the top; older releases below)

## Release r4 (round r4, 1 December 2026; brief 10.15 to 10.42): what changed in the budgets

(Older headings below say "Revision 3 / 4": those are the steps of release r3. This section is release r4.)

- **Height, nominal: 127.60 mm** (model: head cap M-G02 top z 54.60 above the seat plane z -73.0; `checks.py` section 7 measures it).
  Nothing of round r4 rises above the head's top. The head's stack changed (R4_head section 2): foot of the base 2.0, pack 10.5 and
  0.84 to swell, head board 1.0, tray pads 1.7 on the board, cap plate 1.0.
- **Worst case (brief 10.15: only tolerances that add height, each at its worst):** hub +0.10, lower drum +0.30, drum top +0.30,
  head base +0.30, head board +0.10, tray pads (tallest select-fit tray +0.2, home printing +0.1) +0.30, cap plate +0.30 = +1.70 over
  the upper lid. With the design glass 3.0 to 3.2 mm (lower lid +3.5): **132.80 mm** (limit 133.0). With the most unfavourable
  glass the drawing allows (lower lid +4.226): **133.53 mm**, stated as brief 10.15 asks; brief 10.31 item 6 rules that the design
  glass counts. `params.height_budget()` still holds the r3 stack (133.226 / 132.50): finding I-3 in
  `proto/docs/r4/INTEGRATION_findings.md`; `checks.py` uses the r4 table `HEIGHT_R4_WORST`.
- **Mass (model, `out/masses.json`):** 1,455 g with 3.0 mm glass (lower lid 1,212 g, upper lid 205 g, boards and wiring 28 g, 10 g of
  sealants and tapes not drawn, est.); 1,626 g with 4.0 mm glass. Release r3: 1,440 g / 1,611 g. Accepted for P1: about 1.42 kg
  within 5 % (brief 10.8 D-13): met. One replacement cartridge about 58 g (HANDOVER_cart).
- **Flow areas:** every row of `checks.py` section 6 against its r3 value within 2 %, or with the ruling that accepts it: carbon face
  32.67 cm2 (r3 33.65, -2.9 %, brief 10.29 item 5); the cartridge's plenum rows K12a-c (brief 10.39 item 10, 10.41 item 1); the
  joint's under-deck rows (brief 10.28 item 2). The packages' rows are in `checks.py` section 11.
- **Counts:** new made parts M-C10, M-C11, G11 (cartridge), M-F02 pilot sleeve (turned aluminium), M-F04 plugs, M-F05 caps,
  M-G08 segments, M-G09 bolt, M-X08 / M-X09 / M-X10 tools; renamed M-G03 button, M-G06 light tray; deleted M-C04, G7, G8, the carbon
  plug, the printed inlet sleeve and its sponge ring, the nuts BP-18, the cap screws, the post nuts, the aerogel disc, the coring jig
  M-X04 (`revision.py` R4_CHANGED / R4_NEW / R4_DELETED). New bought parts: brass inserts BP-70 (94459A130) and BP-71 (94459A120),
  plungers BP-72 (85015A46); every screw is a McMaster number (`out/fasteners_r4.csv`), except the stated exceptions and the two sets
  of finding I-2.

## Revision 4, upper lid (brief 10.14, appearance): what changed in the budgets

- **Height, nominal: unchanged, 127.60 mm** (model, head cap M-G02 top z 54.60; the stack below is the same, the "top ring" row is
  now the head cap's bosses 1.2 + top plate 1.5). **Worst case: 133.226 mm, 0.25 more than revision 3**, because the head cap is
  printed (MJF +-0.3) where the definition's ring was machined (+0.05): 0.226 over the 133.0 limit; 132.50 with the 3.0-3.2
  glass. OPEN for the lead (INTERFACES P-14).
- **Mass:** head base 9.1 + head cap 9.5 + light arcs 0.4 + USB cover 0.25 = 19.3 g against the shell 13.7 + ring 5.8 = 19.5 g;
  drum top 26.7 g (27.5); clamp ring 1.4 g. The whole lid changes by less than 1 g on the upper side.
- **Flow areas:** unchanged within 2 % (the seam lips' R0.3 rounds widen the seam's exit edge by a fraction of its 3.92).
- **Counts:** made parts of the upper lid +2 (M-G06 light arcs, 3 per lid; M-G07 USB cover), the polycarbonate ring gone (one
  machined plastic part fewer); bought: the four cap screws are black (purchase line 7b).

## Revision 3 (brief 10.12, simplified design): what changed in the budgets

- **Height** is unchanged: **127.60 mm** nominal (model, top ring top), **132.976 mm** worst case (limit 133.0), 132.25 with the
  3.0-3.2 glass. Nothing was added; the head stack holds the Jauch pack at its listed 10.5 (pack top z 50.06; 0.40 to the
  thermistor pads under the head board, 0.84 to the board).
- **Mass** from the model (every part drawn, CAD volume x density or the bought mass, plus 10 g of sealants and tapes, est.):
  **1,412 g with 3.0 mm glass, 1,584 g with 4.0 mm glass** (D-13 accepted about 1.42 kg). The lighter Jauch pack (35 g against
  55 g), no magnets, thermostat, sensor boards or drum cable.
- **Counts:** made parts 23 in the lid (machining 14, printing 6, sheet 2, glass 1; the supplier of the made parts is PCBWay since 1 Dec 2026, brief 10.50) and 13 assembly aids
  (8 sheet, 5 printed); 2 boards; bought lines in the model 27 (of which 11 are pieces cut from bought sheet, tube or cord);
  screws M3 24 and M2 13, nuts 12, washers 7 (`PART_LIST.md`).
- Sections 1 to 4 below are the skeleton's budgets; where they name the USE pack, the Hall board, the probe boards, magnets,
  the thermostat or the hat files, read revision 3 above.

Revision 2.0, 28 November 2026 (CAD skeleton job). Every number below comes from `params.py` alone, before any part is modelled (`python3 params.py` prints the same budgets). Sources: [arch] `docs/P1_architecture_r2.md`, [lid] `docs/P1_r2_lid_group.md` and its numbers file, [brief] `PROTO_BRIEF.md`. All masses and all tolerances of bought or printed parts are estimates until the parts are measured.

## 1. Height budget: seat plane to the head top

**In plain words:** the lid stands **127.6 mm** above the pan rim with every part at its nominal size (target 128, limit 133.0). With every tolerance that makes it taller at its limit at the same time, and the thickest, tallest, widest glass the lid ruling accepts, it reaches **132.976 mm**: 0.024 mm under the limit. With the 3.0 or 3.2 mm glass that is asked for first: **132.25 mm**. Nothing may be added to the stack.

### 1.1 Nominal, layer by layer (3.0 mm glass, dia 281.0, nominal height; cartridge locked)

| Layer | Thickness (mm) | z from | z to | Above the seat plane (top of layer) |
|---|---|---|---|---|
| S1 pan silicone (solid 2.0) | 2.00 | -73.00 | -71.00 | 2.00 |
| seat-ring web M-D02 | 1.20 | -71.00 | -69.80 | 3.20 |
| S2 glass seat gasket 1.6, squeezed | 1.55 | -69.80 | -68.25 | 4.75 |
| glass: from its inner edge corner to the outer sphere at r 46 (3.0 mm glass, dia 281, C nominal) | 68.25 | -68.25 | 0.00 | 73.00 |
| drum: foot z 0.3 riding on the hub; top at the neck | 27.00 | 0.00 | 27.00 | 100.00 |
| neck | 10.00 | 27.00 | 37.00 | 110.00 |
| head floor, nylon (1.0 over the neck bore in a dia 54 x 0.5 recess); foil tape 0.1 under it | 1.50 | 37.00 | 38.50 | 111.50 |
| silicone sheet 0.5 on the outer floor; aerogel disc 1.0 in the recess | 0.50 | 38.50 | 39.00 | 112.00 |
| aluminium spreader plate M-G05 (polyimide tape 0.06 on it) | 0.50 | 39.00 | 39.50 | 112.50 |
| battery pack (first choice 10.0 at most) | 10.00 | 39.50 | 49.50 | 122.50 |
| room for the pack to swell (1.34 over the tape) | 1.40 | 49.50 | 50.90 | 123.90 |
| head board M-E01 | 1.00 | 50.90 | 51.90 | 124.90 |
| top ring M-G02 on its four bosses: bosses 1.2 above the board, ring 1.5 | 2.70 | 51.90 | 54.60 | 127.60 |
| **Head top (top ring M-G02)** | | | **54.60** | **127.60** |
| Beside the ring: switch 1.5 on the board, button cap 1.0 on it | 2.5 | 51.90 | 54.40 | 127.40 (0.2 under the ring) |

The lower lid's four layers come to 73.0: S1 2.0 + web 1.2 + S2 squeezed 1.55 + 68.25 from the glass's inner edge corner (it stands on S2) to its outer sphere at r 46 [lid 3]. The drum rides on the hub's lugs (hook tops at z 3.0) with its foot at z 0.3, so z 0 to 27.0 is the drum's own height.

### 1.2 Worst case (only the tolerances that make the lid taller count)

| Tolerance, each at its worst | Adds (mm) |
|---|---|
| lower lid: glass 4.2 thick, +2.0 tall, +1 wide, and its sheets [lidN] | +4.226 |
| hub: lug underside to the hub top, machined [arch 3.1] | +0.100 |
| lower drum, printed: hook-foot top to the column face [arch 3.1] | +0.300 |
| drum top with neck, printed: column face to collar top [arch 3.1] | +0.300 |
| head shell, printed: floor underside to the post tops [arch 3.1] | +0.300 |
| head board 1.0 [arch 3.1] | +0.100 |
| top ring with its bosses, machined [arch 3.1] | +0.050 |
| **Worst case above the seat plane** | **132.976** (limit 133.0: margin 0.024) |
| The same with the design glass 3.0 to 3.2 mm (lower lid +3.5) | 132.25 |

- The lower lid's share (+4.226: glass 4.2 thick, +2.0 tall, +1 wide = +3.386, its silicone sheets +0.84) is read from `P1_r2_lid_numbers.json` (`height.tallest_with_our_sheet_tolerances`); the upper lid uses 1.15 of the 1.174 it leaves [arch 3.1].
- The button cap is a printed part (+-0.3): without its arrival check (centre pad 1.00 to 1.05, filed if thicker) it could reach 133.13 [arch 3.1, 6.2]. The ring stays the head top.
- Root-sum-square of the upper lid's five printed and machined tolerances: +-0.54 (likely spread; the glass adds most of the rest).
- `checks.py` repeats the nominal and the worst case and, once `puck_head.py` exists, measures the head top on the model.

## 2. Mass budget (from the two definitions; replaced part by part by CAD volume x density as parts are modelled)

**In plain words:** the whole lid weighs about **1448 g with 3.0 mm glass** (1202 g lower lid, 245 g upper lid), about **1619 g with 4.0 mm glass**. The lead accepted about 1.42 kg for P1 (decision D-13); the 1,300 g target stays the product's. The glass alone is 528 g.

| Half | Part | What | g (est.) |
|---|---|---|---|
| lower lid | M-D01 | glass dome 3.0 mm | 528.0 |
| lower lid | M-D02 | seat ring, 6061 | 158.4 |
| lower lid | M-D05 | top ring, 6061 | 63.5 |
| lower lid | S1 | pan silicone 2.0 | 83.5 |
| lower lid | S2 | seat gasket 1.6 | 18.6 |
| lower lid | S3 | edge tube 6 x 4 | 16.7 |
| lower lid | BP-17 | 12 x M3 x 10 countersunk, RTV | 14.0 |
| lower lid | M-H01 | hub, 6061 | 36.1 |
| lower lid | M-H02 | clamp nut with bayonet ring, 6061 | 44.8 |
| lower lid | G1 G2 G6 S7 | gaskets, band, spring ring, lock screw | 10.0 |
| lower lid | M-C01 | cap with chimney, 6061 | 80.7 |
| lower lid | M-C02 | nozzle ring, POM-C (PEEK: x 0.93) | 8.5 |
| lower lid | M-C04 | filter frame, 6061 | 16.4 |
| lower lid | BP-06 | carbon plug dia 66 x 19.5 | 24.5 |
| lower lid | BP-05 | pleat pack and sealant | 21.0 |
| lower lid | - | pads, cord, bands, magnets | 5.0 |
| lower lid | M-K01 | basket, 6061 (first CAD run, rim 2.8 shorter) | 67.3 |
| lower lid | BP-28 | mesh sleeve bonded with RTV | 5.5 |
| **lower lid, 3.0 mm glass** | | | **1202.5** (4.0 mm: 1374) |
| upper lid | M-FW01 | lower drum | 27.3 |
| upper lid | M-F01 | inlet guard | 7.7 |
| upper lid | M-F02 | inlet sleeve with its sponge ring | 1.6 |
| upper lid | M-T01 | drum top with neck and collar | 27.8 |
| upper lid | M-T02 | hat | 11.1 |
| upper lid | BP-50 | motor with leads (Flash 2004) | 16.6 |
| upper lid | M-FW03 | hub cup | 5.0 |
| upper lid | M-FW05 | wheel clamp ring | 1.3 |
| upper lid | M-FW02 | wheel A | 9.6 |
| upper lid | M-E02 | fan board with parts, thermal pad, thermostat | 11.1 |
| upper lid | M-E03/E04 | Hall board, two probe boards, three cables, two supply wires | 6.6 |
| upper lid | M-G01 | head shell | 15.2 |
| upper lid | M-G02 | top ring (1.5 thick) | 5.9 |
| upper lid | M-G03 | button cap | 2.1 |
| upper lid | M-G05 | spreader plate, aerogel disc, silicone ring | 7.6 |
| upper lid | M-E01 | head board with parts | 14.0 |
| upper lid | BP-53 | pack USE-104060 (the Jauch pack: 35) | 55.0 |
| upper lid | hardware | screws, nuts, spacers, sleeves, washers | 17.7 |
| upper lid | consumables | tapes, sealant | 2.0 |
| **upper lid** | | | **245.2** |
| **whole lid** | | | **1448** (4.0 mm glass: 1619) |

Modelled so far (CAD volume x density against the definition): glass M-D01 528.0 g (0.0 %), hub M-H01 36.7 g (+1.7 %), basket M-K01 66.5 g (-1.1 %), hat M-T02 10.2 g (-8.2 %): all inside the 15 % rule of arch 8.2.
## 3. Part count (both definitions)

| | Lower lid [lid 2] | Upper lid [arch 2.3 to 2.5] | P1 |
|---|---|---|---|
| Made designs fitted to the lid | 9 (M-D01 glass from a lid factory; M-D02, M-D05, M-H01, M-H02, M-C01, one nozzle ring, M-C04, M-K01) | 16 (M-FW01, M-F01, M-F02, M-T01, M-T02, M-FW02, M-FW03, M-FW05, M-G01, M-G02, M-G03, M-G05, M-E01 to M-E04) | **25** (26 pieces: two M-E04 fitted) |
| Further made designs (spares, variants) | 2 (three nozzle-ring designs, one fitted at a time: M-C02p PEEK, M-C02 acetal, M-C02b acetal 1.5) | 1 (wheel B, M-FW02b) and 4 more hat files of M-T02 | 3 designs + 4 files |
| Tools and test parts (made) | 7 designs, 11 pieces (M-X01, M-X02, M-X03 A to E, M-X04, M-X06a, M-X06b, M-X07) | 3 (M-X08, M-X09, M-X10) | 10 designs |
| Silicone parts cut by the founder | 12 (S1, S1x, S2, S3, S4, S5, S7, G1, G2, G6, G7, G8) | about 8 (seal ring, 4 pilaster pads, kidney and deck plugs, aerogel disc, floor ring, guard ring, washers) | about 20 |
| Bought lines | 17 | 24 | **39** (BP-20 and BP-42 are shared) |
| Screws | 12 M3 x 10 countersunk + 1 M3 x 6 set screw | 11 M3, 13 M2 | 24 M3, 13 M2 |

## 4. What this skeleton holds, and what the two halves add

- **Built and checked (real):** glass dome M-D01, hub M-H01, basket M-K01 with its bonded mesh, hat M-T02 with its five seat files. **Placed bought models:** motor (worst case), its leads and M2 screws, the thermostat. **Board envelopes:** M-E01 to M-E04 from arch 5.2 to 5.4, and the fan board's plug zones.
- **`python3 checks.py`:** 103 checks, 0 failed, 2 open (INTERFACES B-0 and the plug reach), 18 pending until the parts they test exist. Interference between every pair, sweeps, key paths, clearances, process rules, flow areas against CAD V4 and the definitions, heights, the joint, mass.
- **`python3 export.py`:** one STEP per part and per hat file, the assembly STEP, masses, part list, bought report, unconfirmed list, `PARAMS_P1.md`.
- **Lower-lid engineer next:** `lid_rim.py`, the nut, gaskets and lock screw in `lid_hub_nut.py`, `lid_cartridge.py`, `lid_tools.py`; drawings (2D, threads stated, ISO 2768-m, "Type II, NO bead blasting"); order sheets. Gate G3 (the factory's written section) before any part that follows the dome's shape.
- **Puck engineer next:** `puck_drum.py`, `puck_top.py`, the hub cup, clamp ring and wheels in `puck_fan.py`, `puck_head.py`, `harness.py`; drawings and order sheets. Gate G1 (motors measured) before the hat, hub cup and wheel; G2 (packs) before the head's pocket is final.

## 5. Open items found by the skeleton (details in INTERFACES.md)

1. **B-0 (blocker for the fan board and the drum top):** the fan board's underside sockets cannot mate along the rim. Lead and board job.
2. C-1 the nozzle ring's baseline material (PEEK outside shop or acetal from the machining shop): lead.
3. C-2 bought-part numbers BP-50, BP-51 and BP-52 are used twice: purchase list.
4. C-4 which part carries the drum's column clamp (steel sleeves or the printed joint faces that set the seam): lead.
5. C-5 M2 countersinks: corrected on the hat (Ø4.4); the hub cup's to re-check at G1 (bore edge, nose height).
6. The PicoBlade plug with its bend may need 6.8 mm in front of a mouth against the 6.0 kept free (estimate; Molex 51021 drawing).
