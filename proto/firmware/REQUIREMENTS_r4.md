# P1 firmware: the rules for release r4

1 December 2026. The firmware is **not written yet**. This page collects every rule the r4 definitions and the lead's
rulings set for it, one rule per row, each with its source. Where two sources differ, the later ruling wins (brief
10.35 over the head definition's first patterns; 10.34 over the cartridge definition's open question). Values marked
(first value) are to be tuned on the first board; (est.) = estimate; UNCONFIRMED = nobody has confirmed it.

Hardware in this build (brief 10.12, `pcb/SIMPLIFIED_BUILD.md` section 8): head board M-E01 (ESP32-C3, AW9523B LED
driver at 0x58, charger BQ24075 with its own thermistor TH1, cell thermistor RT2 on GPIO1, button on GPIO4 active low,
USB present on GPIO5 low, fan enable GPIO10, speed PWM GPIO21, FG/fault GPIO7); fan board M-E02 (MCF8316A driver at 0x01,
INA219 at 0x40). No other sensors: the board thermistor RT1, the probes, the Hall board, the buzzer and the
accelerometer are not placed. All eighteen LEDs are white (r4 parts list, brief 10.35 item 2).

**Sources, short names:** B = `PROTO_BRIEF.md` section; HD = `docs/r4/R4_head.md` 10.5; LP = `docs/r4/R4_head_light_port.md`
C5; CU = `docs/r4/R4_cartridge_use.md` 5 and 8.3; PL = `pcb/head_board/R4_PARTS_LIST_CHANGE.md` 6; SB =
`pcb/SIMPLIFIED_BUILD.md` 8; RV = `pcb/REVIEW.md` 10; AR = `docs/P1_architecture_r2.md` 5.10 and 5.11 (only the rows
that the simplification of B 10.12 keeps).

| # | Group | Rule | Value | Source |
|---|---|---|---|---|
| **Button** | | | | |
| 1 | Button | Debounce: a press counts after the switch has been closed for 30 ms; a release after 50 ms open | 30 ms / 50 ms | HD 1 |
| 2 | Button | **From Off the fan starts only after the button is held 0.6 s.** During the hold the front segment fades up (the cook sees the press being taken). A shorter press from Off does nothing | 0.6 s | B 10.19 item 2, B 10.31 item 4, HD 2 |
| 3 | Button | Start speed after the 0.6 s hold | **Low** (quiet start; one more press gives Medium) | B 10.43 item 1 |
| 4 | Button | **Short presses step the speed** while running: Low, Medium, High, then Low again. **A short press never switches off**: Off is only the 2 s hold (row 5) or the auto-off (row 7) | - | B 10.19 item 2, HD 2, B 10.43 item 1 |
| 5 | Button | **A hold of 2 s switches off** | 2 s | B 10.19 item 2, HD 2 |
| 6 | Button | **Stuck button:** if the button is still held 5 s after the press began, the fan is off and the button is ignored until it has been open for 1 s (a utensil lying on it can run the fan for 1.4 s at most). Not applied while USB power is present | 5 s / 1 s | HD 3, HD 5 |
| 7 | Button | **Auto-off:** the fan switches off by itself after 45 minutes without a button press | 45 min (first value) | B 10.31 item 4, HD 4 |
| **Light** (white only; three segments: front F = LEDs D13 to D18, right R = D1 to D6, left L = D7 to D12; the back stays dark) | | | | |
| 8 | Light | Each segment is three AW9523B ports, always set together: F = P0_0 (4 LEDs) + P0_3 + P1_0; R = P0_1 (4) + P0_7 + P1_6; L = P0_2 (4) + P0_5 + P1_2 | - | PL 6, SB 8 |
| 9 | Light | **Hold level 2.5 mA per LED** (4-LED port 10 mA, single-LED ports 2.5 mA each); **show level up to 5 mA per LED** (20 / 5 / 5 mA) for 5 s after a button press or a change of state, then fade to hold in 0.5 s. 5 mA is "up to": in the worst corner a white LED cannot reach it and is simply dimmer | 2.5 / 5 mA | B 10.31 item 8, B 10.36 note, LP 1, PL 6 |
| 10 | Light | Every LED change fades over 0.2 s or more (a step looks harsh on a milky band). Never hold the show level for more than 10 s | 0.2 s; 10 s | LP 5, LP 6 |
| 11 | Light | **Speed:** Low / Medium / High = one / two / three segments steady, lit in the order front, then right, then left | - | B 10.35 item 2, PL 6, LP 4 |
| 12 | Light | **Charging (USB in):** the segments fill one after the other: front, front + right, all three, each step 0.7 s, then all off 0.7 s, repeat. **Full:** all three steady at 2.5 mA | 0.7 s steps | B 10.35 item 2, PL 6 |
| 13 | Light | **Battery low:** the front segment blinks twice (0.2 s off, 0.2 s on, twice) every 4 s, over whatever else is lit | every 4 s | B 10.35 item 2, PL 6 (replaces HD 6's "every 10 s") |
| 14 | Light | **Change filter:** all three segments pulse slowly (2 s per pulse, dark to 2.5 mA and back) for 10 s after switching on. **Overdue** (twice the due value): the pattern also once every 10 min while the fan runs | 10 s at switch-on | B 10.35 item 2, PL 6, CU 5 (overdue) |
| 15 | Light | **Fault:** all three blink fast (4 times a second), nothing else lit | 4 Hz | B 10.35 item 2, PL 6 |
| 16 | Light | **Filter reset confirmed:** all three segments on at show level for 1 s, then off | 1 s | CU 5, B 10.43 item 2 |
| 17 | Light | Ports are set before the switched 3.3 V (+3V3_SW) is switched on | - | RV R4, SB 8 |
| **Filter counter** | | | | |
| 18 | Filter | **Counted:** each second the fan runs adds **4 at Low, 5 at Medium, 7 at High** | 4 / 5 / 7 | B 10.34 item 4 |
| 19 | Filter | **Due at 360,000 units** (20 h at Medium; about 25 h Low only, 14 h High only). One constant `FILTER_DUE_UNITS`, so the life can be changed in one line after the founder's smell test | 360,000 | B 10.24 item 5, B 10.34 item 4, CU 8.3 |
| 20 | Filter | **Stored:** a 32-bit count in the head board's non-volatile memory, written at every switch-off and every 10 min of running; it stops at its top value and never wraps to zero | - | CU 5 |
| 21 | Filter | **Reset: hold the button 10 s while USB power is present** (on its charger the lid is off the pan); one confirming pattern (row 16); the count goes to zero. No clash with the 0.6 s start, the 2 s stop or the 5 s stuck rule | 10 s with USB | B 10.24 item 5, HD 5, CU 5 |
| 22 | Filter | **Never** slow or stop the fan because the filter is due (a lid without suction pushes steam out at the rim) | - | CU 5 |
| 23 | Filter | Idea to test, **not a requirement:** with no cartridge in, the fan runs measurably faster at a fixed drive (it misses the cartridge's 44 Pa) | - | B 10.29 item 7 |
| **Fan and motor** | | | | |
| 24 | Fan | **The fan never runs while USB is plugged in** (hardware veto pulls FAN_EN low; the firmware shows charging) | - | AR 5.10, r3 guide |
| 25 | Fan | Speed by PWM on GPIO21 at about 5 kHz, duty = rpm / 12,000; first values Low 4,295, Medium 5,116, High 6,756 rpm (clean filter), replaced by the measured fan curve | first values | AR 5.11 item 3, RV 10 |
| 26 | Fan | GPIO21 is set as the speed output at 0 % before FAN_EN goes high; FAN_EN is never high while GPIO21 is not the speed output | - | RV R1 |
| 27 | Fan | The driver (MCF8316A) is talked to **only at standstill**, at 0x01, bit-banged; its settings are written and read back after every fan power-up; never burn its memory, never set its self-test bit | - | RV R3, B 10.8 item 4 |
| 28 | Fan | Nine SCL clocks at start; SDA and SCL never driven low at reset (strapping pins) | - | RV R2 |
| 29 | Fan | **Fan board not found** (no answer on the bus): FAN_EN off within 1 s; fault pattern. A missing link plug in fan J5 also gives "no 9 V, not responding": the guide says check the plug | 1 s | RV R5, SB 8 |
| 30 | Fan | **Driver fault** (its own over-current, **over-temperature** or supply protection pulls nFAULT low): FG/nFAULT low for more than 50 ms with the motor commanded = stop; read its fault registers only after the stop; fault pattern | 50 ms | RV R5, AR 5.10, B 10.12 item 1 |
| 31 | Fan | **Wheel stalled or rubbing:** FG under half the command for 2 s: stop, three tries 5 s apart, then a latched fault | 2 s; 3 tries | AR 5.10 |
| 32 | Fan | A supply wire out: INA219 reads no voltage with FAN_EN on: fault | - | AR 5.10 |
| 33 | Fan | Watchdog: a hung controller restarts with the fan off (hardware keeps FAN_EN low while it is erased or in reset) | - | AR 5.10 |
| **Battery and charging** (the protections that stay from brief 10.12: one cell thermistor RT2, the charger's own TH1 window, the driver's own over-temperature) | | | | |
| 34 | Battery | **Battery current held at 2.0 A** (the pack plug's rating) by lowering the speed command; logged as "limited". Hardware behind it: step-up limit about 3 A peak, e-fuse about 0.92 A on the 9 V side | 2.0 A | AR 5.10, B 10.7 |
| 35 | Battery | **Flat pack:** speeds stop at 3.10 V; the run stops at 3.00 V (Jauch pack setting); the battery-low pattern (row 13), then sleep. The pack's own protection trips at about 2.5 to 2.8 V | 3.10 / 3.00 V | AR 5.10 |
| 36 | Battery | **Cell temperature (RT2, GPIO1):** warnings at 45 / 50 C: **battery hot** pattern = the right and the left segment blink in turn, once a second each, for as long as the cell is over 45 C (B 10.43 item 3; the battery-low pattern is not used for heat); Low becomes Medium at 55 C; **fan off at 58 C** (the Jauch pack is rated to 60 C), fault pattern | 45 / 50 / 55 / 58 C | AR 5.11 (`CELL_*` rows for the 60 C pack), B 10.12 item 1 |
| 37 | Battery | **No automatic restart after a heat stop:** only after a press, with the cell under 45 C | 45 C | AR 5.11 `RESTART` |
| 38 | Charging | **No charging with the cell over 43 C or under 5 C** ("waiting to charge"; starts by itself when back in range). The charger's own window on TH1 (0 to about 50 C) stays as the hardware backstop | 5 to 43 C | AR 5.11 `CHG_MAX_C`, B 10.12 item 1 |
| 39 | Charging | Input limit 0.5 A at start; 1.29 A only when no USB data host has appeared within 2 s. Stop at 4.10 V; an 8 h backstop | 0.5 / 1.29 A; 4.10 V; 8 h | AR 5.11 item 16 |
| 40 | Unused | GPIO0 (RT1 not placed): output low. GPIO20 (no accelerometer): input with pull-up. AW9523B P1_4 (no buzzer): output low | - | SB 3, SB 8 |
| 41 | Removed | **No** gas mode, exhaust / intake / deck / fan-board temperature rules, cartridge-sensor rules, buzzer, balancing routine or thermostat-open detection: the parts they used are gone (brief 10.12). The rows of AR 5.11 that read those sensors do not apply | - | B 10.12 items 1 to 3 |
| 42 | Sleep | Light sleep with a timer to sample the cell (a hot lid is noticed); wake on the button and on USB; the switched 3.3 V off while asleep | 8 s timer (first value) | AR 5.11 item 19 |

## Open for the firmware job (not ruled)

1. Rows 3, 4, 16 and 36 were ruled on 1 December (brief 10.43): start at Low; a short press never switches off; reset pattern; battery-hot pattern.
2. (closed by brief 10.43 item 3.)
3. The LED headroom at 5 mA in the lowest supply corner is UNCONFIRMED (`R4_PARTS_LIST_CHANGE.md` section 7 item 4): if
   it fails, the 5 s show level is run at a lower current (firmware only).
4. The fan curve and the filter life are measured on P1; both are single constants.
