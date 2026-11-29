# P1 verification record (one page)

28 November 2026. Simplified build, brief 10.12. Nothing has been built, quoted or measured yet.

## What was checked, and how

| What | Kind of check | Result |
|---|---|---|
| Height, mass, clearances, fits, threads, walls and holes against JLC's rules, cable lengths and bends | Interference check in the 3D model (`cad/p1/checks.py`: every part pair, the wheel swept through a turn, the drum through its 30 deg lock turn, the button through its travel, key access for every screw) | 402 checks, 402 ok, 0 failed (`cad/p1/out/checks_p1.txt`). Height 127.6 mm nominal, 132.98 worst (limit 133.0). Mass 1,412 g with 3.0 mm glass |
| The finished CAD package | Independent review, one reviewer (`cad/p1/review/REVIEW.md`) | 8 findings, all corrected (below); 6 open items |
| The two boards | Independent review (`pcb/REVIEW.md`) and the release checks (DRC, ERC, JLC file checks) | No copper error found; head 44 pass, fan 43 pass, 0 fail. Gerber archives unchanged (SHA-256 in `pcb/SIMPLIFIED_BUILD.md`) |
| Upper-lid design (fit; power, heat, air) | Two independent checks by calculation (`docs/review/P1_r2_check_fit.md`, `P1_r2_check_power.md`) | Corrected into the design |
| Lower-lid design | Two independent checks (`docs/review/P1_r2_lid_check_A.md` with a small simulation of the silicone seals, `..._B.md`) | Corrected into the design (brief 10.9) |
| Air flow, temperatures, gas hob | Simulation (CFD) and calculation (`analysis/cfd/`, `docs/P1_gas_thermal.md`) | Basis of the induction / electric-only rule |
| Order tree | Count against `cad/p1/PART_LIST.md`; sheet-part holes and sizes against JLCCNC's rules (this job) | 36 parts, none missing a file; holes 2.4 to 3.6 mm, all within the rules |

## Found and corrected (most serious first)

- Board review: reversed-pack protection fails with USB-C plugged in (F1): **accepted as a rule** (connect the battery only with USB unplugged, after a meter check). Speed signal on the chip's serial pin (F2): firmware rule.
- CAD review R-1: the fan board's link plug (J5) and wire link (J3), without which the motor never runs, were missing: now modelled and in the assembly.
- R-2: the battery's 70 mm wires could not reach the way the board was to be fitted: shorter route and a new fitting order (board tilted 60 deg). Still tight (O-2).
- R-3: wheel 0.06 mm from the drum top at the worst stack: 0.30 mm relief added (now 0.30 mm).
- R-4: coring jig and honeycomb carbon dropped; carbon is two 67 mm pad discs; MERV 13 media re-folded in the press.
- R-5 to R-8: hat drawing corners, hub cup needs real M2 threads (no nut fall-back), key access checked, button cap checked with a ruler instead of calipers.

## Proven only by calculation or simulation (a real lid must confirm)

Air flow and fumes captured; the air-wash keeping the glass clear; every temperature (battery, boards, head, glass, seals); battery run time and current; the motor reaching speed with the printed wheel; the seals holding; the motor's screw patterns and thread depths (read from listings, not a maker's drawing); the battery's wire gauge; the driver capacitor, e-fuse and charger behaviour (datasheet checks below). Accepted limits (brief 10.11): cable wire rated 80 C (inspect after the first cook), foil tape 149 C.

## Check before you pay

1. **Boards:** beep the six-wire cable; datasheet checks of `pcb/SIMPLIFIED_BUILD.md` section 6 (**F4/D4 e-fuse and D8 transistor pinouts stop the order if wrong**; F3/D3 may change one part number); every LCSC part number open on jlcpcb.com/parts, **matching its MPN and in stock on the day**; the **placement preview** (pin 1 of every chip, LED cathodes, no part on the left-out pads).
2. **Glass:** a glass factory's **written confirmation of the dome section** before the six machined parts that follow the dome (M-D02, M-D05, M-H01, M-H02, M-C01, M-C02).
3. **Motor in hand** before the hat M-T02, hub cup M-FW03 and wheel M-FW02: ruler check of the screw pattern (O-1).
4. **JLCCNC answers "yes, we tap M2"** before the hub cup (O-5).
5. **Battery:** read the Jauch datasheet for the wire gauge and length tolerance before buying (O-2).
6. Bought parts: stock and the shop page on the day (`order/PURCHASE_LIST.md`; most lines are "not confirmed").

## Not in the package yet

- **The firmware for these two boards.** It is needed when the boards arrive (nothing can be powered or tested without it), not to order them. Its pins, addresses and rules are in `pcb/SIMPLIFIED_BUILD.md` section 8.
- Any test of a real part. No shop quote.

## Verdict per order

| Order | Verdict | What stands in the way |
|---|---|---|
| Glass dome (quote request) | **Send now** | Nothing. It is the longest lead and gates six machined parts |
| Boards (JLCPCB) | **Ready to place after the pre-pay checks** | Cable beep, datasheet checks F4 and D8, LCSC stock, placement preview. Firmware is needed on arrival |
| Printed parts (JLC3DP) | **Ready to place**, except the wheel M-FW02 | The wheel waits for the motor check (O-1) |
| Sheet parts (JLCCNC) | **Ready to place** | Nothing (confirm on the form that 1.5 and 2.0 mm sheet is offered) |
| Machined parts (JLCCNC) | **Not ready as one order.** M-C04, M-K01, M-FW05, M-G02, M-S01, M-S02 are ready now | M-T02 and M-FW03: motor check and the M2-tapping answer. M-D02, M-D05, M-H01, M-H02, M-C01, M-C02: the glass factory's written confirmation |
| Bought parts | **Ready**, motor, battery and cables first | Battery: datasheet check O-2 |
