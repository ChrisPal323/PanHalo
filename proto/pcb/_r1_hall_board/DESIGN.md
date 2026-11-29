# Hall board M-E03: design note

PanHalo P1, **revision C, 28 November 2026** (the first released revision of this small board). Folder
`proto/pcb/hall_board/`. The field numbers come from the power board's `calcs.py` section 12
(`../power_board/reports/calcs.txt`). Tags as in `../power_board/DESIGN.md`: [WEB] seen in a web-search result,
[IF] `proto/cad/p1/INTERFACES.md`, [ARCH] the architecture, [rec] recalled, (est.) estimate, **UNCONFIRMED** to be
checked before ordering. Every LCSC number is UNCONFIRMED until checked on jlcpcb.com/parts on the day.

## 1. What it does, in plain words

The Hall board is a thumb-sized strip (24 x 12 mm) that lies flat on the drum's deck, right above one of the three
small magnets in the cartridge's chimney. When the cartridge is in and locked, the magnet sits under the sensor
and the sensor's output goes low: "cartridge present". Take the cartridge out, or turn it 20 degrees to unlock
it, and the output goes high: the head board then blocks the fan in hardware, so the fan can never blow hot
fumes through an empty hub. A broken wire, an unpowered board or a missing cartridge all read "no cartridge".

It has three parts: the magnetic switch, a small capacitor and a 3-way plug for the cable to the power board.
Nothing to set up.

## 2. Where it sits [IF B4, IF-4]

- Radially at 270 degrees on the deck top, inner end at r 30.0, outer end at r 54.0, in a 0.5 mm pocket (top face
  z 12.0). Tab frame used in the files: x along the tab from its inner end, y across it.
- The switch on the top side at r 33.25 (x 3.25), over the magnet's axis; it senses **through** nothing: the magnet
  is 4.3 mm below the sensing element [IF-4].
- **Height:** every part inside r 39.5 is 0.6 mm tall or less (that zone was under the blower; with Module W it is
  under the wheel): the switch is 0.4 mm, the capacitor 0.5 mm.
- The locating hole Ø3.2 at r 41.0 (x 11.0) takes a printed peg, not a screw.
- The cable connector at the outer end (x 13.8..24.0 with its housing), its cable leaving outward (toward the drum
  wall) and then up through the plate's notch to the power board's J4.
- **Change (HB3-1, `../board_interfaces.md`):** the tab is **12.0 mm wide**, not 10.0: the SMD connector's fixing
  pads (1.5 x 3.4 mm at y ±4.35) need 0.9 mm of laminate beyond them; the pocket in the deck grows by 1 mm per side.
- **Bottom side flat:** only surface-mount parts, no through-hole pins (the tab lies in its pocket).

## 3. Parts and why

| Ref | Part | Why | LCSC | Rating |
|---|---|---|---|---|
| U1 | **TI TMAG5231C1DQDMRR**, omnipolar Hall switch, X2SON-4 1.1 x 1.4 x 0.4 mm | 125 C ambient part in a 0.4 mm package (a SOT-23 Hall switch is 1.1 mm and does not fit under the 0.6 mm limit); omnipolar (either magnet pole); low power (20 Hz sampling, about 1-2 uA, est.); push-pull output, active low | **C5220594** [WEB, 27 Nov: about 150 in stock at LCSC, about 5,500 at DigiKey: a stock risk] | -40 to +125 C [WEB] |
| C1 | 100 nF X7R 0402, 16 V | Supply decoupling at the switch (TI's usual 0.1 uF [rec]) | C1525 [rec], JLC basic | -55 to +125 C |
| J1 | **JST S3B-PH-SM4-TB**, PH 2.0 mm, 3-way, side entry, surface mount | Plug-in cable with no through-hole pins; low (about 4.8 mm with its housing, est.) | C157929 (LOW confidence: search the MPN) | -25 to +85 C incl. self-heating [rec] |
| H1 | Ø3.2 plain hole (no part) | Printed locating peg | - | - |

**TMAG5231 pins** [WEB, TI SLYS042 search summaries, 27 Nov]: 1 GND, 2 NC, 3 OUT, 4 VCC, thermal pad NC (may float
or go to GND; left floating here). **C1D** variant: operate point B_OP 2.0 / 3.0 / 4.0 mT (min / typ / max),
hysteresis about 0.8 mT, omnipolar, active-low push-pull output, 20 Hz [WEB]. Second choice TMAG5231B1D (1.9-3.8
mT, same pins [rec]): it would leave only about 1.1 x margin with the cartridge unlocked, so C1D is preferred.
**The footprint (`../lib_power/pwr.pretty/PWR_TMAG5231_X2SON-4`, KiCad's Texas X2SON-4 land pattern) and pin 1's
position must be checked against TI's DMR drawing and in JLC's placement preview (U1 is placed at 180 degrees).**

## 4. Calculations ({calc 12} of the power board)

- Field from the N42SH 3.18 x 1.59 mm magnet 4.3 mm below the element: 17.8 mT at 25 C, 15.8 mT at 120 C; worst
  locked case (1.0 mm off axis, 0.5 mm further away, 120 C) **11.0 mT against a 4.0 mT maximum operate point:
  2.8 x margin**.
- Cartridge unlocked (turned 20 degrees, magnet 11.5 mm away): 0.33 mT against an estimated 1.0 mT minimum
  release point: **3.0 x margin** (the release-point table and its temperature drift were not read: UNCONFIRMED).
- Reaction time: 20 Hz sampling, so within about 50 ms of the cartridge turning.
- Supply: 3.3 V through the power board's 100 Ohm (R13): about 1-2 uA average, peaks of about 1-2 mA during each
  sample (est.): 0.2 V drop at most, inside the 1.65-5.5 V range [rec].
- Output: push-pull into CART through the power board's 1 k (R15) against the head's 100 k pull-up: low about
  0.03 V, high 3.3 V.

## 5. Temperatures

The deck sits in the fan's inlet gas: about 70-80 C on induction and up to about 125 C on gas (lead's working
figure for the fan's gas, 27 November), with nothing on this board making heat.

| Part | Rating | At 125 C |
|---|---|---|
| TMAG5231 | -40 to +125 C [WEB] | at its limit |
| C1 X7R | 125 C | at its limit |
| J1 JST PH | 85 C incl. self-heating [rec] | **40 K over** (the same issue as every JST connector in the lid: DESIGN.md 7 of the power board, issue for the lead) |
| FR-4 | Tg 130-140 C (standard) | inside; order TG155 if the board is panelled with the power board's order |

## 6. Connector and cable

| Ref | Pin: signal | Mates with | Order |
|---|---|---|---|
| E3-J1 | 1 VCC (3.3 V via the power board's 100 Ohm), 2 GND, 3 OUT | A 3-wire cable: two JST PHR-3 housings and three double-ended pre-crimped PH wires, about 120 mm [IF-7] (bought, BP-34 changed) | Straight through, pin 1 to pin 1, to the power board's E2-J4 (same order: 1 HALL_VCC, 2 GND, 3 CART_IN) |

The RIG ONLY plug of the power board (a PHR-3 with one wire from position 2 to position 3) goes into E2-J4 in place
of this cable; this board is then unplugged.

## 7. Faults

| Fault | Result | Safe? |
|---|---|---|
| Cable unplugged or broken (any wire) | VCC or GND missing: the output cannot go low; OUT broken: CART pulled high at the head. Reads "no cartridge": fan blocked | Yes |
| Cable short VCC-GND | Power board's 100 Ohm limits it to 33 mA; +3V3_SW stays up; "no cartridge" | Yes |
| OUT shorted to GND, or the RIG ONLY plug left in | "Cartridge present" always: **interlock bypassed** | Not prevented by hardware; found by the first power-on test (magnet in, magnet out) [ARCH 6.2] |
| Cable plugged into the probe socket (J5) by mistake | Different housings (PH vs XH): it does not fit | Yes |
| Magnet weakened by heat (N42SH above about 150 C) | Less field: still 2.8 x margin at 120 C (est.) | Yes, with margin |

## 8. Layout

- 24.0 x 12.0 mm, 0.8 mm FR-4, 2 layers, corners R1.0; drill/place origin at the bottom-left corner of the outline
  (KiCad page (100, 112)); in the tab frame U1 at (3.25, 0) rotated 180 degrees, C1 at (3.25, -2.1), H1 at
  (11.0, 0), J1 at (18.9, 0) rotated 90 degrees (its mating face toward +x, the tab's outer end).
- Three 0.3 mm tracks drawn by script (the X2SON pads are 0.25 mm wide), the supply and output on either side of
  the locating hole; ground poured on both layers and stitched by vias; no copper within 0.8 mm of the hole.
- Silkscreen: "M-E03 C", pin 1 of J1; on the bottom the board's name, revision and date.

## 9. Check results (28 November 2026)

| Check | Result |
|---|---|
| ERC | 0 errors, 0 warnings |
| DRC with schematic parity (JLC 2-layer rules, rules guard and canary) | 0 findings, 0 unconnected, 0 differences |
| Release (`../tools/jlc/jlc_fab.py hall_board.kicad_pro --layers 2`) | **40 PASS, 2 WARN, 0 FAIL** (`reports/fab_report.md`) |
| WARN 1 | 3 LCSC numbers not yet verified on the website (C1, J1, U1) |
| WARN 2 | Orientation to confirm in JLC's placement preview: J1 (90 degrees), U1 (180 degrees) |
| STEP | `fab/hall_board.step`: board body 24.00 x 12.00 x 0.71 mm (dielectric; the real board is 0.8 mm), tallest part 4.9 mm (the connector's envelope with its housing) |

Two defects in the release checks themselves were found on this board and fixed (TOOLING.md progress log, 28 Nov):
the STEP check took the largest solid as the board, and keep-out rule areas were counted as unfilled pours.

## 10. What is not confirmed (the founder's and the reviewer's list)

1. TMAG5231C1DQDMRR: stock on the day (about 150 seen), pin 1 position on the X2SON drawing, the release point
   B_RP and its temperature drift, the thermal pad's recommendation.
2. JST S3B-PH-SM4-TB: the LCSC number (C157929 recalled with low confidence), its height with the housing (4.8 mm
   recalled), its temperature rating.
3. The tab's position under Module W's wheel (the CAD for Module W is not drawn yet): 0.6 mm or less above the board
   inside r 39.5, and room for the connector and its housing beyond r 43.5.
