# Order sheets: one per made part (release r3, 29 Nov 2026: simplified design of brief 10.12 with the appearance corrections of brief 10.14)

Rev r3 = the part changed or is new in release r3 (upload the _r3 files); r2 = unchanged since release r2 (its files keep _r2).

Each sheet gives the service, process, material, colour, finish, quantity with spares, the files to upload, the remarks to paste and
what to look at on arrival by eye and ruler only. Nothing is ordered until `python3 checks.py` ends with 0 FAILED.
Boards (head board M-E01, fan board M-E02) are ordered from JLCPCB with the files in `proto/pcb/` (the board job's order notes).

| Part | Name | Rev | Service | Qty | Sheet |
|---|---|---|---|---|---|
| M-D01 | glass-dome | r2 | pan-lid glass factory (quote request) | per the quote request (samples first) | `M-D01_glass-dome.md` |
| M-D02 | seat-ring | r3 | JLCCNC machining | 2 | `M-D02_seat-ring.md` |
| M-D05 | top-ring | r3 | JLCCNC machining | 2 | `M-D05_top-ring.md` |
| M-H01 | hub | r3 | JLCCNC machining | 2 | `M-H01_hub.md` |
| M-H02 | clamp-nut | r3 | JLCCNC machining | 2 | `M-H02_clamp-nut.md` |
| M-C01 | cap | r3 | JLCCNC machining | 2 | `M-C01_cap.md` |
| M-C02 | nozzle-ring | r3 | JLCCNC machining | 2 | `M-C02_nozzle-ring.md` |
| M-C04 | filter-frame | r3 | JLCCNC machining | 4 | `M-C04_filter-frame.md` |
| M-K01 | basket | r2 | JLCCNC machining | 2 | `M-K01_basket.md` |
| M-T02 | hat | r3 | JLCCNC machining | 2 | `M-T02_hat.md` |
| M-FW03 | hub-cup | r3 | JLCCNC machining | 2 | `M-FW03_hub-cup.md` |
| M-FW05 | clamp-ring | r3 | JLCCNC machining | 2 | `M-FW05_clamp-ring.md` |
| M-S01 | column-sleeve | r2 | JLCCNC machining | 6 | `M-S01_column-sleeve.md` |
| M-S02 | floor-spacer | r2 | JLCCNC machining | 6 | `M-S02_floor-spacer.md` |
| M-FW01 | lower-drum | r3 | JLC3DP (3D printing) | 2 | `M-FW01_lower-drum.md` |
| M-F02 | inlet-sleeve | r2 | JLC3DP (3D printing) | 3 | `M-F02_inlet-sleeve.md` |
| M-T01 | drum-top | r3 | JLC3DP (3D printing) | 2 | `M-T01_drum-top.md` |
| M-FW02 | wheel | r3 | JLC3DP (3D printing) | 2 | `M-FW02_wheel.md` |
| M-G01 | head-base | r3 | JLC3DP (3D printing) | 2 | `M-G01_head-base.md` |
| M-G02 | head-cap | r3 | JLC3DP (3D printing) | 2 | `M-G02_head-cap.md` |
| M-G06 | light-arcs | r3 | JLC3DP (3D printing) | 6 (3 used, 3 spare) | `M-G06_light-arcs.md` |
| M-G07 | usb-cover | r3 | JLC3DP (3D printing) | 3 (1 used, 2 spare) | `M-G07_usb-cover.md` |
| M-G03 | button-cap | r3 | JLC3DP (3D printing) | 3 | `M-G03_button-cap.md` |
| M-F01 | inlet-guard | r2 | JLCCNC sheet metal | 3 | `M-F01_inlet-guard.md` |
| M-G05 | spreader-plate | r3 | JLCCNC sheet metal | 2 | `M-G05_spreader-plate.md` |
| M-X01 | disc-guide (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X01_disc-guide.md` |
| M-X03A | template-A (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X03A_template-A.md` |
| M-X03B | template-B (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X03B_template-B.md` |
| M-X03C | template-C (assembly aid) | r3 | JLCCNC sheet metal | 1 | `M-X03C_template-C.md` |
| M-X03D | template-D (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X03D_template-D.md` |
| M-X03E | template-E (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X03E_template-E.md` |
| M-X06a | hub-spanner (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X06a_hub-spanner.md` |
| M-X06b | nut-key (assembly aid) | r2 | JLCCNC sheet metal | 1 | `M-X06b_nut-key.md` |
| M-X02a | press-female (assembly aid) | r2 | JLC3DP (3D printing) | 1 | `M-X02a_press-female.md` |
| M-X02b | press-male (assembly aid) | r2 | JLC3DP (3D printing) | 1 | `M-X02b_press-male.md` |
| M-X02c | press-holding-comb (assembly aid) | r3 | JLC3DP (3D printing) | 1 | `M-X02c_press-holding-comb.md` |

Made parts by service: pan-lid glass factory (quote request) 1; JLCCNC machining 13; JLC3DP (3D printing) 12; JLCCNC sheet metal 10.
