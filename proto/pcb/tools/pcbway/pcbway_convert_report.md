# PCBWay order option for the two boards: conversion and comparison report

Made by `proto/pcb/tools/pcbway/make_pcbway_files.py` from the released files (read only). Each row below is a check the script ran; FAIL rows stop nothing by themselves but must be read.

## Head board M-E01 (r4 list: all 18 LEDs white)

Written: `head_board/fab/P1_M-E01_head-board_bom_pcbway_r4.csv` (38 placed lines, 121 parts; 16 DNP lines, 18 parts) and `head_board/fab/P1_M-E01_head-board_pos_pcbway.csv` (121 rows, 9 on the bottom).

| # | Check | Result | Evidence |
|---|---|---|---|
| B1 | every placed designator in exactly one row | PASS | 121 designators in 38 placed rows; twice: none |
| B2 | no designator both placed and DNP | PASS | 18 DNP designators in 16 rows; in both: none |
| B3 | same designators as the released JLC list | PASS | JLC list `P1_M-E01_head-board_bom_jlc_r4.csv`: 121; PCBWay list: 121 |
| B4 | row by row: same designators, quantity, value, footprint and stock number as the JLC line | PASS | 38 rows compared; differing: none |
| B5 | maker and part number equal the reference's own bom_full row (where its stock number is unchanged) | PASS | differing: none |
| B6 | every placed line has one maker's part number from bom_full | PASS | all lines have one |
| B7 | lines whose part differs from bom_full's own row for those references (the r4 change) | INFO | D2, D5, D8, D11, D14, D17: released [('AMBER', '19-217/Y5C-AM1N2B/3T'), ('RED', 'KT-0603R')] -> WHITE KT-0603W; R102, R105, R108, R111, R114, R117: released [('68', '0603WAF680JT5E')] -> 33 0603WAF330JT5E |
| B8 | placed + DNP = every reference of bom_full | PASS | bom_full: 139 parts |
| P1 | placement file holds the same designators as the JLC placement file | PASS | PCBWay 121 rows, JLC 121 rows |
| P2 | no JLC rotation correction in the released files (bom_full column JLC_Rotation) | PASS | lines with a correction: none |
| P3 | all parts: JLC placement x, y = board file (origin at the outline's bottom-left, y up), within 0.001 mm | PASS | 121 parts; differing: none; origin used (12.7, 87.3) in the board's frame |
| P4 | all parts: JLC side = board file side | PASS | differing: none |
| P5 | top parts: JLC rotation = board file rotation | PASS | 112 top parts; differing: none |
| P6 | bottom parts: JLC rotation = board file rotation | PASS | 9 bottom parts; differing: none |
| P7 | KiCad's own export (what JLC's file was made from) = board file rotation | PASS | differing: none |

Ten polarised or pin-1 parts, position and rotation read from the board file and from both placement files:

| Part | Side | Board file (at x y rot), board frame | Board file in placement frame: x, y (mm), rot (deg) | PCBWay file: x, y, rot | JLC file: x, y, rot | Agree |
|---|---|---|---|---|---|---|
| D20 | bottom | (40.7000 17.5500 0) | 28.0000, 69.7500, 0 | 28.0000, 69.7500, 0 | 28.0000, 69.7500, 0 | yes |
| J2 | bottom | (37.3500 23.8500 0) | 24.6500, 63.4500, 0 | 24.6500, 63.4500, 0 | 24.6500, 63.4500, 0 | yes |
| J3 | bottom | (62.6500 23.8500 180) | 49.9500, 63.4500, 180 | 49.9500, 63.4500, 180 | 49.9500, 63.4500, 180 | yes |
| J4 | bottom | (50.0000 15.7300 0) | 37.3000, 71.5700, 0 | 37.3000, 71.5700, 0 | 37.3000, 71.5700, 0 | yes |
| J5 | bottom | (59.1900 78.3000 90) | 46.4900, 9.0000, 90 | 46.4900, 9.0000, 90 | 46.4900, 9.0000, 90 | yes |
| RT2 | bottom | (68.0000 52.0000 270) | 55.3000, 35.3000, 270 | 55.3000, 35.3000, 270 | 55.3000, 35.3000, 270 | yes |
| TH1 | bottom | (68.0000 48.0000 270) | 55.3000, 39.3000, 270 | 55.3000, 39.3000, 270 | 55.3000, 39.3000, 270 | yes |
| U1 | bottom | (47.4000 78.5000 270) | 34.7000, 8.8000, 270 | 34.7000, 8.8000, 270 | 34.7000, 8.8000, 270 | yes |
| U5 | bottom | (57.5500 17.4500 270) | 44.8500, 69.8500, 270 | 44.8500, 69.8500, 270 | 44.8500, 69.8500, 270 | yes |
| D1 | top | (81.2640 68.0500 60) | 68.5640, 19.2500, 60 | 68.5640, 19.2500, 60 | 68.5640, 19.2500, 60 | yes |

## Fan board M-E02

Written: `fan_board/fab/P1_M-E02_fan-board_bom_pcbway.csv` (33 placed lines, 59 parts; 9 DNP lines, 22 parts) and `fan_board/fab/P1_M-E02_fan-board_pos_pcbway.csv` (59 rows, 22 on the bottom).

| # | Check | Result | Evidence |
|---|---|---|---|
| B1 | every placed designator in exactly one row | PASS | 59 designators in 33 placed rows; twice: none |
| B2 | no designator both placed and DNP | PASS | 22 DNP designators in 9 rows; in both: none |
| B3 | same designators as the released JLC list | PASS | JLC list `P1_M-E02_fan-board_bom_jlc.csv`: 59; PCBWay list: 59 |
| B4 | row by row: same designators, quantity, value, footprint and stock number as the JLC line | PASS | 33 rows compared; differing: none |
| B5 | maker and part number equal the reference's own bom_full row (where its stock number is unchanged) | PASS | differing: none |
| B6 | every placed line has one maker's part number from bom_full | PASS | all lines have one |
| B7 | lines whose part differs from bom_full's own row for those references (the r4 change) | INFO | none |
| B8 | placed + DNP = every reference of bom_full | PASS | bom_full: 81 parts |
| P1 | placement file holds the same designators as the JLC placement file | PASS | PCBWay 59 rows, JLC 59 rows |
| P2 | no JLC rotation correction in the released files (bom_full column JLC_Rotation) | PASS | lines with a correction: none |
| P3 | all parts: JLC placement x, y = board file (origin at the outline's bottom-left, y up), within 0.001 mm | PASS | 59 parts; differing: none; origin used (25.157294, 75.0) in the board's frame |
| P4 | all parts: JLC side = board file side | PASS | differing: none |
| P5 | top parts: JLC rotation = board file rotation | PASS | 37 top parts; differing: none |
| P6 | bottom parts: JLC rotation = board file rotation | PASS | 22 bottom parts; differing: none |
| P7 | KiCad's own export (what JLC's file was made from) = board file rotation | PASS | differing: none |

Ten polarised or pin-1 parts, position and rotation read from the board file and from both placement files:

| Part | Side | Board file (at x y rot), board frame | Board file in placement frame: x, y (mm), rot (deg) | PCBWay file: x, y, rot | JLC file: x, y, rot | Agree |
|---|---|---|---|---|---|---|
| Q1 | bottom | (40.3100 33.2800 270) | 15.1527, 41.7200, 270 | 15.1527, 41.7200, 270 | 15.1527, 41.7200, 270 | yes |
| Q2 | bottom | (39.9500 29.6400 180) | 14.7927, 45.3600, 180 | 14.7927, 45.3600, 180 | 14.7927, 45.3600, 180 | yes |
| Q3 | bottom | (38.2500 66.9800 180) | 13.0927, 8.0200, 180 | 13.0927, 8.0200, 180 | 13.0927, 8.0200, 180 | yes |
| U4 | bottom | (29.8200 46.0600 0) | 4.6627, 28.9400, 0 | 4.6627, 28.9400, 0 | 4.6627, 28.9400, 0 | yes |
| J1 | top | (60.3500 39.6500 270) | 35.1927, 35.3500, 270 | 35.1927, 35.3500, 270 | 35.1927, 35.3500, 270 | yes |
| J2 | top | (49.9000 38.0500 90) | 24.7427, 36.9500, 90 | 24.7427, 36.9500, 90 | 24.7427, 36.9500, 90 | yes |
| J3 | top | (39.2500 59.9500 90) | 14.0927, 15.0500, 90 | 14.0927, 15.0500, 90 | 14.0927, 15.0500, 90 | yes |
| J4 | top | (53.8000 63.6000 0) | 28.6427, 11.4000, 0 | 28.6427, 11.4000, 0 | 28.6427, 11.4000, 0 | yes |
| J5 | top | (65.3000 57.1000 0) | 40.1427, 17.9000, 0 | 40.1427, 17.9000, 0 | 40.1427, 17.9000, 0 | yes |
| U1 | top | (49.1000 52.4000 180) | 23.9427, 22.6000, 180 | 23.9427, 22.6000, 180 | 23.9427, 22.6000, 180 | yes |

**Result: 0 failed rows.**
