# r4 board models: every placed part of both boards (brief 10.20)

Made by `proto/cad/p1/board_models.py` (`python3 board_models.py table`; 30 Nov 2026, round r4, after the independent check
`boards_check.md`). One row per placed part of the simplified build (`proto/pcb/SIMPLIFIED_BUILD.md` section 2a; the placement
files hold exactly these). Position: the placement file `*_cpl_jlc.csv` (x, y from the board centre, mm). Turn: the quarter
turn of the placement file's rotation whose drawn leads land on the footprint's pads in the released KiCad board file
(column 'turn': degrees added to the placement file's rotation; '-' = placed by the outline note or to the released box).
Body: drawn in CadQuery from the package size in the column 'body', in true colours. 'Height' is the drawn (nominal) height
above the board face; 'max' is the package drawing's largest height where it is more (used for every clearance, BRD-60).
'Released STEP' says what the board program's STEP had for that part: 'at its place' (used only as a check of position
and height, rows BRD-20/21), or 'placeholder (envelope box)' (replaced). Sizes marked 'recalled' or '(est.)' are standard
package sizes not read from the maker's drawing here: UNCONFIRMED.

## Head board M-E01 (white mask, ENIG; r4 parts list: all 18 LEDs white): 121 placed parts

| Ref | Value | Footprint | Face | x, y (mm) | Body L x W x H (mm) | Height | Max | Turn | Colours | Released STEP | Source of the size |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 10uF | C_0603_1608Metric | top | 14.25, 10.87 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C3 | 100nF | C_0603_1608Metric | top | 11.81, 8.51 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C4 | 47nF | C_0603_1608Metric | top | 20.35, 17.00 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C6 | 1uF | C_0603_1608Metric | top | 11.60, 28.90 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C7 | 10uF | C_0603_1608Metric | top | 13.60, 25.50 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C8 | 10uF | C_0603_1608Metric | top | 6.40, 25.50 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C9 | 10uF | C_0603_1608Metric | top | -7.60, 24.60 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C10 | 100nF | C_0603_1608Metric | top | -4.57, 25.58 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C11 | 22uF | C_0603_1608Metric | top | -13.40, 24.60 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C12 | 22uF | C_0603_1608Metric | top | -13.40, 27.90 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C13 | 10uF | C_0603_1608Metric | top | -2.30, -22.60 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C14 | 100nF | C_0603_1608Metric | top | -2.24, -21.10 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C15 | 1uF | C_0603_1608Metric | top | 1.76, -21.10 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C16 | 100nF | C_0603_1608Metric | top | -4.63, 1.25 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C18 | 100nF | C_0603_1608Metric | top | 8.21, -24.00 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C20 | 1nF | C_0603_1608Metric | top | 10.94, -22.98 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C21 | 47nF | C_0603_1608Metric | top | -6.98, -11.03 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C22 | 1uF | C_0603_1608Metric | top | 10.88, -21.43 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C23 | 1uF | C_0603_1608Metric | top | 9.60, -3.61 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C24 | 100nF | C_0603_1608Metric | top | 7.25, -2.80 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| D1 | WHITE | LED_0603_1608Metric | top | 31.26, -18.05 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D2 | WHITE | LED_0603_1608Metric | top | 34.33, -11.16 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D3 | WHITE | LED_0603_1608Metric | top | 35.90, -3.77 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D4 | WHITE | LED_0603_1608Metric | top | 35.90, 3.77 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D5 | WHITE | LED_0603_1608Metric | top | 34.33, 11.16 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D6 | WHITE | LED_0603_1608Metric | top | 31.26, 18.05 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D7 | WHITE | LED_0603_1608Metric | top | -31.26, 18.05 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D8 | WHITE | LED_0603_1608Metric | top | -34.33, 11.16 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D9 | WHITE | LED_0603_1608Metric | top | -35.90, 3.77 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D10 | WHITE | LED_0603_1608Metric | top | -35.90, -3.77 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D11 | WHITE | LED_0603_1608Metric | top | -34.33, -11.16 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D12 | WHITE | LED_0603_1608Metric | top | -31.26, -18.05 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D13 | WHITE | LED_0603_1608Metric | top | -18.05, -31.26 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D14 | WHITE | LED_0603_1608Metric | top | -12.94, -33.70 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D15 | WHITE | LED_0603_1608Metric | top | -3.77, -35.90 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D16 | WHITE | LED_0603_1608Metric | top | 3.77, -35.90 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D17 | WHITE | LED_0603_1608Metric | top | 11.16, -34.33 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D18 | WHITE | LED_0603_1608Metric | top | 18.05, -31.26 | 1.6 x 0.8 x 1.1 | 1.10 |  | +0 | LED_BODY, TIN, LED lens WHITE | body at its place | 0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1) |
| D20 | SMAJ22A | D_SMA | bottom | -9.30, 32.45 | 4.3 x 2.6 x 2.2, leads to 5.0 | 2.22 |  | +0 | CHIP, TIN | body at its place | JEDEC DO-214AC (SMAJ22A) |
| F2 | 5A | Fuse_1206_3216Metric | top | -16.50, 22.40 | 3.2 x 1.6 x 0.55 | 0.55 |  | +0 | FUSE_WHITE, TIN | body at its place | 1206 chip fuse (released STEP height; colour UNCONFIRMED) |
| J2 | PACK WIRES | WAGO_2060-452_998-404 | bottom | -12.65, 26.15 | released STEP box | 4.50 |  | - | LED_BODY, WAGO_BUTTON | body at its place | WAGO 2060-452 (released STEP box 13.1 x 7.9 x 4.5) |
| J3 | FAN SUPPLY | WAGO_2060-452_998-404 | bottom | 12.65, 26.15 | released STEP box | 4.50 |  | - | LED_BODY, WAGO_BUTTON | body at its place | WAGO 2060-452 (released STEP box 13.1 x 7.9 x 4.5) |
| J4 | USB4105-GF-A | USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal | bottom | 0.00, 34.27 | 8.94 x 7.35 x 3.31 | 3.31 |  | - | CAN, CHIP | body at its place | GCT USB4105 drawing (outline note box) |
| J5 | HEAD CABLE | Molex_PicoBlade_53398-0671_Vertical_TightCrtYd | bottom | 9.19, -28.30 | released STEP box | 4.70 |  | - | PICO_NATURAL, TIN | body at its place | Molex 53398-0671 vertical (released STEP box 4.2 x 12.65 x 4.7) |
| L1 | 2.2uH | L_1008_2520Metric | top | -10.50, 22.70 | 2.5 x 2.0 x 1.2 | 1.20 |  | +0 | IND_GREY, TIN | body at its place | 1008 power inductor (released STEP) |
| Q1 | CSD25402Q3A | VSON-8_3.3x3.3mm_P0.65mm_NexFET | top | 17.60, 17.60 | 3.3 x 3.3 x 1.0 | 1.00 | 1.05 | +90 | CHIP, TIN | body at its place | TI DQG/DNH SON 3.3 x 3.3 (CSD25402Q3A, CSD17581Q3A) |
| Q2 | CSD17581Q3AT | VSON-8_3.3x3.3mm_P0.65mm_NexFET | top | 3.50, 6.50 | 3.3 x 3.3 x 1.0 | 1.00 | 1.05 | +90 | CHIP, TIN | body at its place | TI DQG/DNH SON 3.3 x 3.3 (CSD25402Q3A, CSD17581Q3A) |
| Q4 | DMG1013UW-7 | SOT-323_SC-70 | top | -6.00, -9.00 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q5 | 2N7002W | SOT-323_SC-70 | top | 8.31, 7.01 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q6 | 2N7002W | SOT-323_SC-70 | top | 6.38, 3.51 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q7 | 2N7002W | SOT-323_SC-70 | top | 10.85, 5.91 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q8 | 2N7002W | SOT-323_SC-70 | top | 14.19, 17.99 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q10 | 2N7002W | SOT-323_SC-70 | top | 10.00, 21.60 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q12 | 2N7002W | SOT-323_SC-70 | top | 7.55, -20.93 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| Q13 | 2N7002W | SOT-323_SC-70 | top | 12.49, -19.43 | 2.0 x 1.25 x 1.0, leads to 2.1 | 1.00 | 1.10 | +270 | CHIP, TIN | body at its place | JEDEC SC-70 (SOT-323), max height 1.1 |
| R1 | 10k | R_0603_1608Metric | top | 3.09, 9.33 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R2 | 1M | R_0603_1608Metric | top | 0.82, 8.32 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R3 | 100k | R_0603_1608Metric | top | 12.00, 10.00 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R4 | 100k | R_0603_1608Metric | top | 11.81, 11.49 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R5 | 100k | R_0603_1608Metric | top | 19.67, 13.92 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R6 | 10k | R_0603_1608Metric | top | 21.18, 13.46 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R7 | 10k | R_0603_1608Metric | top | 21.95, 16.60 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R8 | 5.1k | R_0603_1608Metric | top | -1.90, 28.90 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R9 | 5.1k | R_0603_1608Metric | top | 1.90, 28.90 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R10 | 10k | R_0603_1608Metric | top | 6.38, 10.82 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R11 | 22k | R_0603_1608Metric | top | 4.03, 11.50 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R12 | 1k | R_0603_1608Metric | top | 8.40, 28.90 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R15 | 1.2k | R_0603_1608Metric | top | 15.90, 25.50 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R16 | 68k | R_0603_1608Metric | top | 5.20, 28.90 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R17 | 100k | R_0603_1608Metric | top | 6.40, 22.40 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R18 | 100k | R_0603_1608Metric | top | 13.60, 22.30 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R19 | 100k | R_0603_1608Metric | top | 6.64, 20.81 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R20 | 100k | R_0603_1608Metric | top | 15.40, 22.30 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R21 | 100k | R_0603_1608Metric | top | 17.20, 22.30 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R22 | 10 | R_0603_1608Metric | top | -6.12, 25.14 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R23 | 0 | R_0603_1608Metric | top | -13.29, 21.30 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R25 | 10k | R_0603_1608Metric | top | 1.70, -22.60 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R26 | 10k | R_0603_1608Metric | top | 6.06, -26.34 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R27 | 10k | R_0603_1608Metric | top | -2.56, 3.57 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R28 | 1k | R_0603_1608Metric | top | -2.44, 5.08 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R30 | 10k | R_0603_1608Metric | top | 2.55, -25.00 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R31 | 4.7k | R_0603_1608Metric | top | -4.00, -17.00 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R32 | 4.7k | R_0603_1608Metric | top | -3.94, -15.50 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R33 | 1k | R_0603_1608Metric | top | 9.57, 10.25 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R34 | 100k | R_0603_1608Metric | top | 8.06, 10.50 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R35 | 100k | R_0603_1608Metric | top | 13.22, -22.66 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R37 | 100k | R_0603_1608Metric | top | 0.96, 11.19 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R38 | 470 | R_0603_1608Metric | top | 0.67, -27.28 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R39 | 1k | R_0603_1608Metric | top | 10.81, -24.53 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R40 | 100k | R_0603_1608Metric | top | -5.02, -6.97 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R41 | 10k | R_0603_1608Metric | top | -8.61, -8.14 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R43 | 100k | R_0603_1608Metric | top | 14.76, -21.86 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R44 | 4.7k | R_0603_1608Metric | top | 4.94, -20.57 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R45 | 4.7k | R_0603_1608Metric | top | 9.81, -18.70 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R46 | 10k | R_0603_1608Metric | top | 5.75, -2.84 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R101 | 33 | R_0603_1608Metric | top | 28.84, -16.65 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R102 | 33 | R_0603_1608Metric | top | 31.67, -10.29 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R103 | 33 | R_0603_1608Metric | top | 33.12, -3.48 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R104 | 33 | R_0603_1608Metric | top | 33.12, 3.48 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R105 | 33 | R_0603_1608Metric | top | 31.67, 10.29 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R106 | 33 | R_0603_1608Metric | top | 28.84, 16.65 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R107 | 33 | R_0603_1608Metric | top | -28.84, 16.65 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R108 | 33 | R_0603_1608Metric | top | -31.67, 10.29 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R109 | 33 | R_0603_1608Metric | top | -33.12, 3.48 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R110 | 33 | R_0603_1608Metric | top | -33.12, -3.48 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R111 | 33 | R_0603_1608Metric | top | -31.67, -10.29 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R112 | 33 | R_0603_1608Metric | top | -28.84, -16.65 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R113 | 33 | R_0603_1608Metric | top | -15.89, -29.26 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R114 | 33 | R_0603_1608Metric | top | -18.62, -27.61 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R115 | 33 | R_0603_1608Metric | top | 0.00, -33.70 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R116 | 33 | R_0603_1608Metric | top | 3.52, -33.52 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R117 | 33 | R_0603_1608Metric | top | 10.41, -32.05 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R118 | 33 | R_0603_1608Metric | top | 16.65, -28.84 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| RT2 | 10k B3950 | R_0402_1005Metric | bottom | 18.00, -2.00 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| SW1 | USER BUTTON | SW_Push_1P1T_XKB_TS-1187A | top | 0.00, 0.00 | 5.1 x 5.1 x 1.5, legs to 7.0 | 1.50 |  | +0 | CHIP, CAN, BUTTON_BLACK, TIN | body at its place | XKB TS-1187A drawing (released STEP 7.0 x 5.1 x 1.5) |
| TH1 | 10k B3950 | R_0402_1005Metric | bottom | 18.00, 2.00 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| U1 | ESP32-C3-MINI-1-H4X | ESP32-C3-MINI-1 | bottom | -2.60, -28.50 | 16.6 x 13.2 x 2.4 | 2.40 |  | - | CARRIER_BLACK, CAN | body at its place | Espressif ESP32-C3-MINI-1 datasheet (R8 item 7; outline note box) |
| U2 | BQ24075RGTR | VQFN-16_3x3_BQ24075_Vias | top | 10.00, 25.50 | 3.0 x 3.0 x 0.8 | 0.80 | 1.00 | +0 | CHIP, TIN | body at its place | TI RGT VQFN-16 (BQ24075) |
| U3 | TPS63001DRCR | Texas_DRC0010J_NoVias | top | -10.50, 26.15 | 3.0 x 3.0 x 1.0 | 1.00 |  | +90 | CHIP, TIN | body at its place | TI DRC VSON-10 (TPS63001) |
| U4 | AW9523BTQR | QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm | top | 7.00, -7.00 | 4.0 x 4.0 x 0.75 | 0.75 | 0.80 | +0 | CHIP, TIN | body at its place | JEDEC QFN-24 4 x 4 (AW9523B data sheet) |
| U5 | USBLC6-2SC6 | SOT-23-6 | bottom | 7.55, 32.55 | 2.9 x 1.6 x 1.45, leads to 2.8 | 1.45 |  | +90 | CHIP, TIN | body at its place | SOT23-6L, USBLC6-2SC6 data sheet (A max 1.45) |

In the released STEP but NOT placed (not drawn): BZ1, C17, C25, C26, C27, C28, D21, F1, J1, Q9, R29, R47, R48, R49, R50, RT1, U6, U7.

Bare gold (ENIG) drawn from the released solder-mask gerbers (`board_artwork.py` -> `proto/pcb/for_cad/P1_M-E01_head-board_r4_artwork.json`): every mask opening that holds no pad of a placed part, 62 on the top face and 20 underneath (of 355 and 127 openings; the rest are under placed parts), inlaid 0.035 deep. Every one of the 486 KiCad pads falls on an opening (row BRD-34).

## Fan board M-E02 (green mask, ENIG ring underneath): 59 placed parts

| Ref | Value | Footprint | Face | x, y (mm) | Body L x W x H (mm) | Height | Max | Turn | Colours | Released STEP | Source of the size |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 10uF | C_1206_3216Metric | top | -5.50, 16.30 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C2 | 10uF | C_1206_3216Metric | top | -7.80, 16.30 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C3 | 100nF | C_0402_1005Metric | top | -12.20, 10.80 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C4 | 2.2uF | C_0603_1608Metric | top | -13.10, 4.05 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C5 | 100nF | C_0603_1608Metric | top | -9.00, 3.45 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C6 | 22nF | C_0402_1005Metric | top | -14.30, 10.80 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C7 | 22nF | C_0402_1005Metric | bottom | -17.20, 4.00 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C8 | 100pF | C_0402_1005Metric | bottom | -17.50, 5.95 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C9 | 10uF | C_1206_3216Metric | top | -18.75, 9.25 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C10 | 10uF | C_1206_3216Metric | top | -21.30, 5.60 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C11 | 10uF | C_1206_3216Metric | top | -21.05, 9.05 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C12 | 100nF | C_0603_1608Metric | top | -16.55, 9.50 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C13 | 100nF | C_0603_1608Metric | bottom | -18.29, -7.19 | 1.6 x 0.8 x 0.8 | 0.80 | 0.90 | +0 | CER_TAN, TIN | body at its place | EIA 0603 MLCC (recalled) |
| C14 | 100nF | C_0402_1005Metric | bottom | -21.26, 6.11 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C15 | 100nF | C_0402_1005Metric | top | 2.55, 0.10 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C16 | 10uF | C_1206_3216Metric | top | 5.40, 1.00 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C17 | 10uF | C_1206_3216Metric | bottom | -15.04, -15.05 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C19 | 1uF | C_0402_1005Metric | top | 2.10, -7.30 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C20 | 10uF | C_1206_3216Metric | top | 4.90, -8.40 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C21 | 10uF | C_1206_3216Metric | bottom | 17.28, -4.22 | 3.2 x 1.6 x 1.6 | 1.60 | 1.80 | +0 | CER_TAN, TIN | body at its place | EIA 1206 MLCC 10 uF (released STEP height 1.6) |
| C22 | 47nF | C_0402_1005Metric | top | 2.70, -2.40 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C23 | 1uF | C_0805_2012Metric | top | 4.90, -1.35 | 2.0 x 1.25 x 1.25 | 1.25 | 1.40 | +0 | CER_TAN, TIN | body at its place | EIA 0805 MLCC (recalled) |
| C24 | 1uF | C_0402_1005Metric | top | -4.45, -2.15 | 1.0 x 0.5 x 0.5 | 0.50 |  | +0 | CER_TAN, TIN | body at its place | EIA 0402 MLCC (recalled) |
| C25 | 1uF | C_0805_2012Metric | top | -0.98, -9.91 | 2.0 x 1.25 x 1.25 | 1.25 | 1.40 | +0 | CER_TAN, TIN | body at its place | EIA 0805 MLCC (recalled) |
| J1 | MOTOR U V W | WAGO_2060-453_998-404 | top | 10.35, 10.35 | released STEP box | 4.50 |  | - | LED_BODY, WAGO_BUTTON | placeholder (envelope box) | WAGO 2060-453 (released STEP envelope 11.9 x 13.1 x 4.5) |
| J2 | SUPPLY IN (+ / -) | WAGO_2060-452_998-404 | top | -0.10, 11.95 | released STEP box | 4.50 |  | - | LED_BODY, WAGO_BUTTON | body at its place | WAGO 2060-452 (released STEP box 13.1 x 7.9 x 4.5) |
| J3 | THERMOSTAT | WAGO_2060-452_998-404 | top | -10.75, -9.95 | released STEP box | 4.50 |  | - | LED_BODY, WAGO_BUTTON | body at its place | WAGO 2060-452 (released STEP box 13.1 x 7.9 x 4.5) |
| J4 | HEAD CABLE | Molex_PicoBlade_53261-0671_TightCrtYd | top | 3.80, -13.60 | released STEP box | 3.40 |  | - | PICO_NATURAL, TIN | body at its place | Molex 53261-0671 side entry (released STEP box) |
| J5 | DRUM CABLE | Molex_PicoBlade_53261-0571_TightCrtYd | top | 15.30, -7.10 | released STEP box | 3.40 |  | - | PICO_NATURAL, TIN | body at its place | Molex 53261-0571 side entry (released STEP box) |
| L1 | 3.3uH | L_Sunlord_MWSA0603S | top | -7.72, 9.40 | 7.0 x 6.6 x 2.8 | 2.80 |  | +0 | IND_GREY, TIN | body at its place | Sunlord MWSA0603S (R8 item 10: 2.8 to 3.0; STEP body 7.01 x 6.6 x 2.8) |
| Q1 | 2N7002 | SOT-23 | bottom | -9.69, 16.72 | 2.9 x 1.3 x 1.1, leads to 2.4 | 1.10 | 1.12 | +270 | CHIP, TIN | body at its place | JEDEC TO-236 (SOT-23) |
| Q2 | 2N7002 | SOT-23 | bottom | -10.05, 20.36 | 2.9 x 1.3 x 1.1, leads to 2.4 | 1.10 | 1.12 | +270 | CHIP, TIN | body at its place | JEDEC TO-236 (SOT-23) |
| Q3 | 2N7002 | SOT-23 | bottom | -11.75, -16.98 | 2.9 x 1.3 x 1.1, leads to 2.4 | 1.10 | 1.12 | +270 | CHIP, TIN | body at its place | JEDEC TO-236 (SOT-23) |
| R1 | 301k | R_0402_1005Metric | top | -10.30, 3.90 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R2 | 90.9k | R_0402_1005Metric | bottom | -15.80, 3.60 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R3 | 200k | R_0402_1005Metric | bottom | -17.65, 6.95 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R4 | 30.9k | R_0402_1005Metric | bottom | -16.20, 8.00 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R5 | 10k | R_0402_1005Metric | bottom | -17.15, 5.00 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R6 | 100k | R_0402_1005Metric | top | -12.05, 2.85 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R7 | 1.00k | R_0603_1608Metric | bottom | -19.34, -5.72 | 1.6 x 0.8 x 0.45 | 0.45 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0603 thick-film chip (recalled) |
| R8 | 100k | R_0402_1005Metric | bottom | -18.07, -11.28 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R9 | 22k | R_0402_1005Metric | bottom | -17.83, -10.31 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R10 | 100k | R_0402_1005Metric | bottom | -18.53, -4.51 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R11 | 10k | R_0402_1005Metric | bottom | -9.33, -16.62 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R12 | 20mR | R_1206_3216Metric | bottom | -22.03, -6.08 | 3.2 x 1.6 x 0.55 | 0.55 |  | +0 | RES_BLACK, TIN | body at its place | EIA 1206 chip (released STEP height 0.55) |
| R13 | 22 | R_1206_3216Metric | top | 4.90, -6.00 | 3.2 x 1.6 x 0.55 | 0.55 |  | +0 | RES_BLACK, TIN | body at its place | EIA 1206 chip (released STEP height 0.55) |
| R14 | 10k | R_0402_1005Metric | top | -4.79, 1.52 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R15 | 1k | R_0402_1005Metric | top | -5.79, 0.11 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R16 | 10k | R_0402_1005Metric | top | -3.40, -7.25 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R17 | 10k | R_0402_1005Metric | top | -3.25, -8.25 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R18 | 10k | R_0402_1005Metric | top | -5.73, -2.55 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R19 | 100k | R_0402_1005Metric | top | -5.79, -4.43 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R20 | 10k | R_0402_1005Metric | top | -5.88, -6.30 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R21 | 4.7k | R_0402_1005Metric | bottom | -7.44, 17.66 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| R22 | 4.7k | R_0402_1005Metric | bottom | -7.62, 19.53 | 1.0 x 0.5 x 0.35 | 0.35 |  | +0 | RES_BLACK, TIN | body at its place | EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled) |
| U1 | MCF8316A1VRGFR | TI_RGF0040E_MCF8316A | top | -0.90, -2.40 | 5.0 x 7.0 x 0.9 | 0.90 |  | +0 | CHIP, TIN | placeholder (envelope box) | TI RGF VQFN-40 5 x 7 (MCF8316A; STEP envelope) |
| U2 | TPS61088QRHLRQ1 | TPS61088_RHL-20 | top | -13.60, 7.50 | 3.5 x 4.5 x 0.9 | 0.90 |  | +0 | CHIP, TIN | placeholder (envelope box) | TI RHL VQFN-20 3.5 x 4.5 (TPS61088; STEP envelope) |
| U3 | TPS259621DDAR | TPS2596_DDA-8 | top | -18.70, -8.50 | 4.9 x 3.9 x 1.6, leads to 6.0 | 1.60 |  | +90 | CHIP, TIN | placeholder (envelope box) | TI DDA HSOIC-8 (TPS2596; STEP envelope) |
| U4 | INA219AIDCNR | SOT-23-8 | bottom | -20.18, 3.94 | 2.9 x 1.6 x 1.15, leads to 2.8 | 1.15 | 1.45 | +90 | CHIP, TIN | body at its place | TI DCN (SOT-23-8) package drawing (INA219) |

In the released STEP but NOT placed (not drawn): C26, C27, C28, C29, C30, C31, C32, C33, C34, J6, R23, R24, R25, R26, R27, R28, R29, R30, R31, RT1, U5, U6.

Bare gold (ENIG) drawn from the released solder-mask gerbers (`board_artwork.py` -> `proto/pcb/for_cad/P1_M-E02_fan-board_r4_artwork.json`): every mask opening that holds no pad of a placed part, 48 on the top face and 39 underneath (of 209 and 96 openings; the rest are under placed parts), inlaid 0.035 deep. Every one of the 312 KiCad pads falls on an opening (row BRD-34).

## Colours (sRGB 0..1)

| Use | Colour |
|---|---|
| MASK_BLACK | 0.07 0.07 0.08 |
| MASK_WHITE | 0.93 0.91 0.86 |
| MASK_GREEN | 0.09 0.40 0.19 |
| GOLD | 0.85 0.68 0.25 |
| SILK | 0.95 0.95 0.95 |
| CHIP | 0.11 0.11 0.12 |
| TIN | 0.78 0.78 0.80 |
| CER_TAN | 0.74 0.60 0.40 |
| RES_BLACK | 0.10 0.10 0.10 |
| NTC_GREY | 0.30 0.30 0.32 |
| FUSE_WHITE | 0.90 0.89 0.85 |
| IND_GREY | 0.28 0.28 0.30 |
| CAN | 0.82 0.83 0.85 |
| CARRIER_BLACK | 0.09 0.09 0.10 |
| LED_BODY | 0.96 0.96 0.94 |
| WAGO_BUTTON | 0.85 0.85 0.83 |
| PICO_NATURAL | 0.93 0.89 0.78 |
| BUTTON_BLACK | 0.08 0.08 0.08 |
| LED lens WHITE | 0.98 0.96 0.80 |
| LED lens AMBER | 1.00 0.72 0.10 |
| LED lens RED | 0.85 0.15 0.15 |

UNCONFIRMED colours: the 1206 fuse body (white ceramic assumed), the 0402 NTC bodies (dark grey assumed), the WAGO 2060 buttons
(white like the housing; drawn a shade darker so they read).

Round r4: the head board is ordered with white solder mask and black print (brief 10.31 item 7) and its LEDs come from the
r4 parts list `head_board/fab/P1_M-E01_head-board_bom_jlc_r4.csv` (all 18 white, brief 10.35 item 2); the amber and red
lens colours above belong to the released list (the alternative) and are not used in the model.

**The print (silkscreen: black on the head board, white on the fan board) is not drawn** (brief 10.27): its polygons are read from the released gerbers
and kept in the artwork files (head board 505 polygons with 9600 vertices, fan board 308 with 6300), but inlaid as solids they
made the head board's STEP alone 145 MB (measured, 30 Nov) and cost 90 s of booleans per build. The pads cost 4 s.
