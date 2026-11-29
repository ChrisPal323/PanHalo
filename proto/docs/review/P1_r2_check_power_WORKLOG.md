# Worklog: power/heat/air/control check of P1_architecture_r2
Started 2026-11-28. If restarted: read this, then continue.
- [ ] read brief s10
- [x] read brief (all), architecture r2 (all), author worklog
- [ ] R6 + calc, R3 driver, R7, R8, E-B6/B7 + e1_rev3_calcs, head/power board DESIGN, firmware 0.4, gas files, lid interface
- [x] read R6 (all), R6_motor_calc, R3_motor_sizing, P1_airpath_check, author script (heat/power/i2c parts), E-B7 + e1_rev3_calcs model
- Candidate findings so far (to verify with numbers):
  1 outer head underside NOT foiled in doc (only over bore) but author model uses eps 0.05 on whole underside A_UNDER
  2 wires conductance uses 150 mm, real 100-110 mm
  3 hat stop 115 C > 105 C rating of WAGO/PicoBlade on the fan board (gas limits)
  4 gas minutes use x1 outside coefficients though P1_gas_thermal says x3-5 on gas
  5 ESC fall-back bypasses Hall interlock -> drive eFuse EN from Hall too
  6 bench mode via USB with dummy pack: fan switch fed from VBAT? (no cell -> no source?) CHECK head_board DESIGN
  7 BQ24075 TS on RT1 (board) not cell; RT1 also on ESP ADC divider? CHECK
  8 charger EN1/EN2/ISET fold-back need pins; pin map has none -> CHECK (AW9523B ports?)
  9 balancing ODR 400 Hz: 11x blade pass at 4800 rpm aliases near 1x
  10 hat sensor RT1 at (0,8) between driver and inductor -> reads hot spot
  11 eFuse 0.92 A on 9 V allows 2.5-3.4 A battery at low cell (plug 2 A, PCM?)
  12 firmware I_bat estimate uses fixed 0.92 eff; no battery current sense
  13 '110 C exhaust -> High' on gas raises hat heat; preempted by hat stop
  14 h_gap to back plate ignores back-plate + underside convection resistance (hat cooling optimistic)
  15 GPIO21 = U0TXD boot log toggles SPEED line at boot (benign: driver unpowered)
  16 PWM ripple at 60 kHz with 37 uH motor at 9 V fixed
- head_board DESIGN read: B2 had TH1 (B3950, under pack, TS 75 uA current source, window 3.5-47 C) SEPARATE from ADC probes.
  r2 puts charger TS on RT1 (board, beside charger) AND RT1 has 10k pull-up to 3.3V into GPIO0 -> TS window wrecked (calc: ~23.5 C to 95 C). STRONG
  Fan switch Q1 is from BAT_P (battery rail). USB bench mode with dummy pack (no cell, CE high) -> no fan supply. STRONG
  B2 charge: 0.89 A / 0.41 A via USB500 (no ISET switch); r2 text says 1.0/0.5 A (minor)
- power_board DESIGN read: eFuse TPS259621 ILIM ~ 910 ohm.A / R_ILM, tolerance about +-10.5 % (0.76: 0.68-0.84); TJ 125 C. TPS61088RHLR (commercial) TJ 125 C; -Q1 150 C. MWSA0603S inductor 125 C incl self-heat, Isat 9.5 A. INA219/ADS1115 TA 125 C. MCF8316A TA 125, TJ 150. DEV_MODE standby needed.
- R10 read (MCF8316A): A variant NO clock stretching, TI wants 100 us between bytes; I2C while motor turns reported to stop A variant -> R10 says command by PWM on SPEED, read FG, faults over I2C only when stopped. r2 says speed over I2C + rpm from driver each second -> MAJOR. Buck factory 5.0 V/0.6 A: fit 22 ohm (standing 25-28 mA -> ~0.24 W at 9 V) or 47 uH (~11 mA). nFAULT not wired (R10 asks to bring it). MAX_SPEED reg = Hz x 6; TI range to 1500 Hz.
- R7: USE pack max continuous discharge UNCONFIRMED (maybe 0.5 C = 1.5 A), PCM OC trip 2-5 A; Jauch LP103450JH: PCM+PTC, 70 mm bare wires, max discharge UNCONFIRMED (Jauch LP675365JU is 1.0 C) -> 'jauch 2.0 A' > likely 1C 1.92 A; PTC derates hot.
- P1_gas_thermal.md read (post-r2, r2 layout): head h x4 on gas fan-on (31-35 top, 13-16 side/under), x1.7 fan off; fan board on hat 180-186 C steady medium flame; hat rule stops fan in 3-5.5 min; cell 60 C in ~8 min as designed; spreader plate heats cell on gas.
- gas_interior: medium flame Medium: intake 130.5 C, exhaust 149.7 C. Induction coupled exhausts 76.6/68.3/59.9.
- v2_fix verified: 89/125.4/216 Pa clean, 128/174/283 due; Q_hot 4.03/5.10/7.21; custom_bc80_v2 9.286 L/s, 200.833 Pa at 4500 rpm.
- NEXT: write /home/user/panhalo/proto/docs/review/P1_r2_check_power.py in parts A (air) B (motor) C (power) D (hat) E (head 4-node) F (gas) G (pins/I2C/TS) H (materials) I (firmware)
- 07:xx script parts A-C written and run: air/motor/power reproduce the doc (same model family). New: 8 W point -> 2.5-4.0 A battery, head 1.3-3.2 W; eFuse (0.82-1.02 A at 9 V) lets 3.2-5.0 A from a 3.1-3.3 V cell -> no hardware cap near 2 A plug; 2 s ramp to High needs +2.2 W -> over eFuse low limit. VREF -2 % -> 27 % headroom corner.
- NEXT: parts D (hat), E (head 4-node), F (gas), G (pins), H (materials), I (firmware), main, then report
- parts D, E run. D: hat doc-method reproduces 88/83.5/82; back plate in series -> pess 95.6 C at High (limit 95). E: four-node model with doc assumptions -> 57.8/53.9/54.1 (doc 57.7/53.9/54.3) = AGREES; as built (black outer underside, real wires, back plate series) -> 59.4/55.3/55.3 central, pess 60.9/57.8/59.6; foil on whole underside takes 1.0 K off. USE pack (55 C) stops at ~60 min central (doc: never), 39 min pess. Jauch Medium 55.6 (58.2 pess).
- part F run: doc basis reproduced (60 C at 19/13/9 min); with gasT x4/x1.7: 60 C at 11.0/7.4/5.2 min (dummy, 0.15 W). Hat stop at 130 C air ~7.3-7.8 min.
- extra findings: no head-board (RT1) temperature rule; 85 C head parts (BQ24075, AW9523B, LIS2DH12, TPS63001, JST PH) exceed on gas soak; PicoBlade 15134 cable insulation rating UNCONFIRMED (maybe 80 C) lies in neck at 80-96 C.
- NEXT: G pins/TS/I2C, H materials, I firmware, main(); then report
- full script runs (58 comparisons, 55 agree; 3 differ = as-built cell temps). Foil on whole underside -> USE no stop (peak 54.3); black -> USE stops at 60 min central.
- firmware I_bat formula underestimates by 5-7 % (loaded V) / 12-15 % (open-circuit V) -> real current 2.1-2.35 A at 'limit'.
- balance aliasing: 4800 rpm @400 Hz: 11x -> 80 Hz = 1x; 6000 rpm: 7x and 11x -> 100 Hz = 1x. 4500 rpm clean.
- NEXT: add runtime/balance lines, run, then WRITE REPORT P1_r2_check_power.md (save in chunks)
- 08:xx REPORT WRITTEN (findings 1-26, numbers found right, unconfirmed, files). NEXT: final proof-read, StructuredOutput
