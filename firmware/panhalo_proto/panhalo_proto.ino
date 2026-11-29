// =============================================================================
//  PanHalo V2 - prototype firmware for the module build (Rev A and Rev B)
//  File: firmware/panhalo_proto/panhalo_proto.ino
//  Companion document: docs/electronics.md (Part A). Read sections A11 and A12 first.
// =============================================================================
//
//  Board   : Seeed Studio XIAO RP2040
//  Core    : "Raspberry Pi Pico/RP2040" by Earle F. Philhower III (arduino-pico),
//            Tools > Board > "Seeed XIAO RP2040"
//  Library : "Adafruit NeoPixel" (Library Manager). EEPROM comes with the core.
//
//  STATUS: NOT YET COMPILED FOR THE TARGET (still true at version 0.4).
//  arduino-cli was not installed where this was written. The file was
//  desk-checked line by line, then compiled on a desktop PC against small
//  stand-in ("mock") versions of the Arduino, NeoPixel, EEPROM and pico-sdk
//  headers, where scripted scenarios exercised the state machine (button,
//  speeds, step-up, run-on, fire stop, low battery, USB, faults). It has not
//  run on a XIAO. Expect a few small fixes at the first real compile.
//  The desktop harness lives in firmware/host_test (run.sh); re-run it after
//  every change to this file.
//  Review (0.2): the fire latch survives a reset or power cycle; the 4-wire
//  fan's PWM line is held at 0 % while the fan is off; automatic wakes are
//  locked out once the run-on reserve is used up; fire stops are logged with
//  their cause.
//  Version 0.3 (spec D3, lead decisions 3 and 9.3 to 9.7) and version 0.4
//  (lead decisions 12.1 items 5 and 6: cell-temperature step-up, "waiting to
//  charge"): see the revision notes at the end of this file. Version 0.4 is
//  still NOT compiled for the XIAO (no arduino-cli or arduino-pico core on the
//  machine where it was written); the desktop harness was re-run and extended.
//
//  WHAT IT DOES (lead decisions, sections 3 and 9.3 to 9.6)
//   - One button. First short press: fan on at MEDIUM. Further short presses:
//     MEDIUM -> HIGH -> LOW -> MEDIUM. Hold 1 s: off (or run-on if the lid is hot).
//   - Ring of addressable LEDs in three segments: 1 / 2 / 3 white segments =
//     LOW / MEDIUM / HIGH. The ring always shows the speed actually running.
//     Slow breathing = run-on. Amber = filter due (pulses at switch-on), or no
//     cartridge (one segment). Red blink = low battery or a fault. Moving
//     segment = USB charger connected. One white segment breathing slowly =
//     waiting to charge (cell outside 5-43 C; needs the CE wire, lead 12.1 item 6).
//     With the CE wire the charge current also folds back to half above 38 C.
//   - Silent protection: one speed step-up when the exhaust passes 85 C (up to
//     HIGH); LOW -> MEDIUM when the cell passes 52 C (lead 12.1 item 5, 12.6
//     item 5: never above MEDIUM); the battery derating outranks both; run-on
//     while the lid is hot, fire stop (level or
//     rate of rise) that latches, cell temperature rules, battery derating and
//     low-battery cut-off, no fan while USB power is present, cartridge (Hall)
//     interlock.
//   - 1 Hz CSV log on the USB serial port for the test plan.
//
//  SAFETY: this firmware is a comfort and early-warning layer. The hardware
//  layers (protected cell, 5 A fuse, 72 C cut-off, charger thermistor window,
//  170 C thermostat in the fan supply, pull-down plus VBUS and Hall gates on
//  the fan boost enable, and the high-side switch Q5 if the boost passes the
//  cell voltage when disabled) must work with this program erased. Never rely
//  on it alone, and never leave the prototype unattended on a hot stove.
//  The fire-stop thresholds are provisional: NO GAS COOKING with the fire stop
//  enabled until the gas-stove test A3 has set them (lead decisions 9.4).
// =============================================================================

#include <Arduino.h>
#include <Adafruit_NeoPixel.h>
#include <EEPROM.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "hardware/gpio.h"
#include "hardware/pwm.h"
#include "hardware/clocks.h"

#define FW_VERSION "E1-proto 0.4 (23 Nov 2026, lead 12.1 cell step-up and waiting to charge, not yet compiled for target)"

// =============================================================================
// 1. BUILD OPTIONS - edit these to match what is wired up
// =============================================================================

// Which fan is connected (docs/electronics.md section A6, lead decisions 9.7).
enum FanType : uint8_t {
  FAN_7530_4WIRE    = 0,  // Same Sky CBM-7530BF-150-493-22, 12 V, PWM + tach (Rev A puck;
                          // also Rev B under the taller swap-in cap, the fallback)
  FAN_V1_2WIRE      = 1,  // founder's V1 blower, 12 V 0.25 A, 2 wires, low-side MOSFET (bench)
  FAN_NIDEC_24H     = 2,  // Nidec 24H motor + printed 80 mm wheel, 24 V bench supply (bench option)
  FAN_OUTRUNNER_ESC = 3   // Rev B planned route: printed 80 mm wheel on a small outrunner,
                          // sensorless RC ESC on the 12 V rail, servo pulses on J9
};
const FanType FAN_TYPE = FAN_7530_4WIRE;

// Which cell is in the holder. Sets the discharge stop temperature.
// 30Q: discharge rated to 75 C (flat top + separate 1S protection board).
// 35E: discharge rated to 60 C only (P03): cold bench work only.
enum CellType : uint8_t { CELL_30Q = 0, CELL_35E = 1 };
const CellType CELL_TYPE = CELL_35E;      // default to the stricter cell

const bool CLOSED_LOOP_RPM   = false;  // true: hold rpm targets using the tach (PI loop)
const bool USE_HALL          = true;   // Hall cartridge sensor wired to PIN_HALL
const bool USE_CE_PIN        = false;  // charger CE pad wired to PIN_CHG_CE (see A8). With it the
                                       // firmware holds charging off outside 5-43 C and shows
                                       // "waiting to charge"; without it, it can only warn (red)
const bool USE_VBUS_SENSE    = true;   // VBUS divider wired to PIN_VBUS
const bool HOT_LID_WAKE_DEFAULT = true;// "guardian": start run-on from OFF on a hot lid.
                                       // Serial command 'g' toggles it until the next reset.
                                       // For the fan-off abuse test S2 (K11 section 12.1)
                                       // set this to false and upload again: any reset
                                       // (watchdog, low cell, power switch) restores this default.
// Gas-stove test A3 only (lead decisions 9.4; spec 9.3 A3: "on gas the fire stop
// only logs"). With this true, the serial command "gasA3" makes the fire stop
// log-only UNTIL THE NEXT RESET: fire conditions are logged and the ring blinks
// red, but the fan is not stopped. Every power-up starts with the fire stop on.
// Dummy cell, a second person at the hob, fire kit at hand. Set it back to
// false after A3.
const bool ALLOW_GAS_SURVEY_MODE = false;

const bool    RING_IS_RGBW   = true;   // Adafruit 24-pixel RGBW ring; false for RGB rings
const uint8_t NUM_PIXELS     = 24;     // 24 (65.5 mm ring, lead 9.6) or 16 (44.5 mm ring)
const uint8_t RING_ROTATE    = 0;      // rotate the segment pattern by this many pixels

// Medium is a firmware set-point (lead decisions 9.3, 12.4). Lead 12.4: Medium is
// 4.0 L/s and the prototype starts there. The 3.60-4.00 L/s window stays for the
// prototype, but go lower only on measured data (noise above 45 dBA at Medium AND,
// at the lower flow, exhaust 73 C or less, rule S1 passing with 3 K to spare and
// the fog test passing). Write a measured choice here. The serial command
// m<L/s> (for example m3.80) changes it until the next reset.
constexpr float MEDIUM_LPS_MIN     = 3.60f;
constexpr float MEDIUM_LPS_MAX     = 4.00f;
constexpr float MEDIUM_LPS_DEFAULT = 4.00f;   // lead 12.4 (was 3.65 in 0.3)

static_assert(MEDIUM_LPS_DEFAULT >= MEDIUM_LPS_MIN && MEDIUM_LPS_DEFAULT <= MEDIUM_LPS_MAX,
              "MEDIUM_LPS_DEFAULT must be inside the lead 9.3 range 3.60-4.00 L/s");
static_assert(NUM_PIXELS >= 6 && NUM_PIXELS <= 60, "NUM_PIXELS out of range");

// =============================================================================
// 2. PIN MAP (GPIO numbers; XIAO pad names in the comments). Confirm against
//    the Seeed pinout card before soldering.
// =============================================================================
const uint8_t PIN_NTC_EXH  = 26;  // pad D0/A0: exhaust NTC divider (2.2 k pull-up)
const uint8_t PIN_NTC_CELL = 27;  // pad D1/A1: cell NTC divider (10 k pull-up)
const uint8_t PIN_VBAT     = 28;  // pad D2/A2: cell voltage, 100 k / 100 k divider
const uint8_t PIN_VBUS     = 29;  // pad D3/A3: USB VBUS, 100 k / 33 k divider
const uint8_t PIN_CHG_CE   = 6;   // pad D4: charger CE pad (HIGH = charging inhibited)
const uint8_t PIN_TACH     = 7;   // pad D5: fan tach / encoder A, via the tach network
const uint8_t PIN_FAN_PWM  = 0;   // pad D6: gate of Q3 (4-wire PWM) and Q4 (2-wire MOSFET);
                                  //         ESC signal on J9 for FAN_OUTRUNNER_ESC
const uint8_t PIN_FAN_EN   = 1;   // pad D7: drives the 12 V boost EN (and Q6/Q5 if fitted)
                                  //         through R1 (1 k). HIGH = fan rail allowed
                                  //         (if Hall and VBUS agree). LOW, reset or no MCU
                                  //         = off (R2 4.7 k pull-down on the EN node).
const uint8_t PIN_RING     = 2;   // pad D8: NeoPixel DIN through 330 ohm
const uint8_t PIN_BUTTON   = 4;   // pad D9: button to GND, internal pull-up
const uint8_t PIN_HALL     = 3;   // pad D10: Hall output node (LOW = magnet = cartridge in)

// =============================================================================
// 3. FAN PROFILES. Speed points: [0] LOW 3.0 L/s, [1] MEDIUM at 3.60 L/s,
//    [2] MEDIUM at 4.00 L/s, [3] HIGH 6.0 L/s (lead decisions D5, 9.3).
//    MEDIUM runs at MEDIUM_LPS, interpolated between [1] and [2].
//    All duty and rpm values are STARTING POINTS. Replace them with the values
//    measured on the flow rig in test A1, with a clean cartridge, ON THE HOT
//    RUN (230 C pan): the same duty moves about a quarter less air (referred to
//    25 C) when the gas is hot, so cold-rig duties under-deliver in cooking.
// =============================================================================
struct FanProfile {
  const char* name;
  bool     hasPwm;          // a speed signal on D6 (false = 2-wire on/off through Q4)
  bool     servo;           // RC ESC: 1000-2000 us pulses at pwmHz instead of a duty cycle
  bool     hasTach;         // tach or encoder output wired to PIN_TACH
  bool     pwmInverted;     // true: Q3 inverts, fan reads "high = run" (4-wire standard)
  uint32_t pwmHz;           // PWM (or servo pulse) frequency
  uint8_t  tachPpr;         // tach pulses per revolution
  uint32_t tachMinUs;       // ignore tach edges closer together than this (noise)
  float    dutyPct[4];      // open-loop duty: LOW, MEDIUM@3.60, MEDIUM@4.00, HIGH (percent)
  float    rpmTarget[4];    // closed-loop rpm, same four points
  float    kickPct;         // minimum duty for the first KICK_MS after start
  uint32_t armMs;           // ESC: hold 0 % throttle this long after the rail comes on
  float    stallMinDutyPct; // stall check only above this duty
  float    stallRpm;        // below this rpm (for STALL_MS) = stalled
};

const FanProfile FAN_PROFILES[4] = {
  // CBM-7530BF-150: 5,000 rpm free air (P01). On the D3 stack at full speed it
  // moves about 5.25 L/s cold and 3.9 L/s hot (spec 4.4, est.): LOW and a
  // 3.6-3.65 L/s MEDIUM, not 4.0 L/s hot and not HIGH, so those points are 100 %.
  // With MEDIUM at 4.0 L/s (lead 12.4) MEDIUM and HIGH both run 100 % on this fan.
  // 2 pulses/rev is the usual 4-wire convention (recalled; check with a strobe app).
  { "CBM-7530BF-150-493-22", true, false, true, true, 25000, 2, 1000,
    {77.0f, 92.0f, 100.0f, 100.0f}, {3850.0f, 4600.0f, 5000.0f, 5000.0f},
    40.0f, 0, 30.0f, 300.0f },
  // V1 blower: 2 wires, no tach, no PWM input. On/off only through MOSFET Q4.
  // Its speed is set by the supply voltage on the bench (section A6).
  { "V1 2-wire blower", false, false, false, false, 0, 0, 0,
    {100.0f, 100.0f, 100.0f, 100.0f}, {0.0f, 0.0f, 0.0f, 0.0f},
    100.0f, 0, 101.0f, 0.0f },
  // Nidec 24H: 100-line encoder used as the tach (P01). PWM reported active-low
  // (P01, not confirmed): with Q3 in the line that means NO inversion here.
  // rpm targets = spec D3 5.1 hot operating points for the 80 mm wheel
  // (3,830 / 4,280 / 4,580 / 6,050 rpm, est.); the cold bench needs less.
  // PWM frequency not confirmed: try 20 kHz; one listing quoted in P01 used
  // 1 kHz, so if the motor ignores 20 kHz set pwmHz to 1000 (audible).
  { "Nidec 24H + printed 80 mm wheel", true, false, true, false, 20000, 100, 20,
    {50.0f, 56.0f, 60.0f, 80.0f}, {3830.0f, 4280.0f, 4580.0f, 6050.0f},
    30.0f, 0, 20.0f, 300.0f },
  // Rev B planned route (lead 9.7): printed 80 mm wheel on a small outrunner,
  // sensorless RC ESC powered from the 12 V rail (through TH1), signal from the
  // D6 node on J9. Standard servo pulses: 1000 us = stop, 2000 us = full
  // throttle, 50 Hz [recalled]. The ESC must see 1000 us for a few seconds
  // after power-up before it arms (armMs). No tach unless a Hall or optical
  // sensor is added on the wheel (then set hasTach true and tachPpr = number of
  // magnets or marks). Throttle points assume a motor that reaches about
  // 10,000 rpm unloaded at 12 V (est.); A1 replaces them.
  { "Outrunner + ESC + printed 80 mm wheel", true, true, false, false, 50, 1, 1000,
    {38.0f, 43.0f, 46.0f, 60.0f}, {3830.0f, 4280.0f, 4580.0f, 6050.0f},
    0.0f, 3000, 101.0f, 0.0f },
};
const FanProfile& FAN = FAN_PROFILES[FAN_TYPE];
const float SERVO_MIN_US = 1000.0f;   // ESC throttle range [recalled]: calibrate the ESC to
const float SERVO_MAX_US = 2000.0f;   // 1000-2000 us as its manual describes

// =============================================================================
// 4. THRESHOLDS. Every value is provisional. The comment names the test that
//    sets or confirms it: A, F, S, E1, E2 = spec section 9.3; E3-E10 = the
//    electrical bench tests in K08 section 8.9.
// =============================================================================
// --- Exhaust (glass-bead NTC in the clean plenum under the inlet guard)
const float    T_STEPUP_ON_C    = 85.0f;     // A3: lead 9.4 - step up one speed when the exhaust
                                             //     passes 85 C (hot-side parts rated 120 C continuous)
const float    T_STEPUP_OFF_C   = 82.0f;     // A3: 3 K hysteresis (spec 5.3.4)
const uint32_t STEPUP_DELAY_MS  = 60000UL;   // A3: above 85 C for 60 s before stepping up
const uint32_t STEPUP_DWELL_MS  = 30000UL;   // A3/A5: stay stepped up at least 30 s
const uint8_t  STEPUP_STEPS     = 1;         // lead s.3, 9.4: "step up one speed"
const float    T_RUNON_ENTER_C  = 45.0f;     // A3/S1: after "off", run on if exhaust >= this
const float    T_RUNON_EXIT_C   = 45.0f;     // A3: run-on ends below this (spec 5.3.4)
const uint32_t RUNON_MIN_MS     = 60000UL;   // A3: run-on lasts at least 60 s
const uint32_t RUNON_MAX_MS     = 600000UL;  // F2: 10 min cap (long run-on desorbs odour)
const uint32_t RUNON_MAX_HOT_MS = 900000UL;  // F2: 15 min cap if still above T_RUNON_HOT_C
const float    T_RUNON_HOT_C    = 60.0f;     // spec 5.3.4
const float    T_HOTLID_WAKE_C  = 50.0f;     // S1/S2: guardian wake level (spec 5.3.4)
const float    T_HOTLID_RATE_MIN_C = 40.0f;  // S2: rate wake only above this (placeholder)
const float    HOTLID_RATE_KPS  = 0.5f;      // S2: "rising fast" - spec gives no number (placeholder)
const uint32_t HOTLID_RATE_MS   = 20000UL;   // S2: rate must hold this long
const float    T_FIRE_LEVEL_C   = 150.0f;    // A3 (gas max) + S3. Provisional (lead 9.4)
const float    T_FIRE_RATE_ARM_C= 120.0f;    // A3/S3: rate trip armed only above this (lead 9.4).
                                             //        A sensor lost while it last read above
                                             //        this is also treated as fire.
const float    FIRE_RATE_KPS    = 5.0f;      // S3: rate of rise that trips (over 2 s; spec 5.3.4)
const uint8_t  FIRE_CONFIRM_TICKS = 3;       // S3: 0.3 s of consecutive trips (noise reject)
const float    T_FIRE_CLEAR_C   = 60.0f;     // S3: restart needs exhaust below this + a press
// --- Cell (NTC taped to the cell can)
// Cell-temperature step-up (lead 12.1 item 5, version 0.4; capped at MEDIUM by
// lead 12.6 item 5). PROVISIONAL: the lead sets the threshold from the Rev A and
// Rev B head-temperature logs. While active, a fan that would otherwise run at
// LOW (user LOW or run-on) runs at MEDIUM; MEDIUM and HIGH are unchanged, because
// a step from MEDIUM to HIGH does not reliably cool the cell (electronics.md B7:
// the cell's own I2R at 2 A and the fan board's heat offset the cooler pocket).
// The exhaust step-up (85 C) then adds its one speed on top and may reach HIGH;
// the battery derating caps still win. It does not act with the cell sensor
// faulty, nor in a fault state or the TEST state.
// The cell has minutes of thermal lag, so the 10 s confirmation times cost
// nothing and keep sensor noise from toggling the fan speed.
constexpr float T_CELL_STEPUP_ON_C   = 52.0f;   // S1/S2 logs: step up when the cell is above this ...
constexpr float T_CELL_STEPUP_OFF_C  = 48.0f;   // ... and return when it is below this (4 K hysteresis)
const int8_t   CELL_STEPUP_MAX_SPEED = 1;       // lead 12.6 item 5: the cell step-up lifts to MEDIUM at most
const uint32_t CELL_STEPUP_DELAY_MS  = 10000UL; // above 52 C for 10 s before stepping up
const uint32_t CELL_STEPUP_CLEAR_MS  = 10000UL; // below 48 C for 10 s before stepping back
const uint32_t CELL_STEPUP_DWELL_MS  = 60000UL; // stay stepped up at least 60 s (no audible hunting)
constexpr float T_CELL_WARN_C    = 55.0f;     // S1/S2: warning; live-cell tests ABORT here (lead 9.5)
const float    T_CELL_HOLD_C    = 60.0f;     // S2: 30Q only - fan held at >= LOW (it cools the cell)
// S2: stop discharge. 30Q: 65 C (lead 9.5). 35E: 58 C cell surface, 2 K under
// its 60 C discharge rating (P03 section 3.1 design rule).
constexpr float T_CELL_STOP_C    = (CELL_TYPE == CELL_30Q) ? 65.0f : 58.0f;
const float    T_CELL_CLEAR_C   = 50.0f;     // S2: cell-hot fault can be cleared below this
static_assert(T_CELL_STEPUP_OFF_C < T_CELL_STEPUP_ON_C && T_CELL_STEPUP_ON_C < T_CELL_WARN_C &&
              T_CELL_WARN_C < T_CELL_STOP_C, "cell thresholds must rise: release < step-up < 55 C abort < stop");
const float    T_CHG_MIN_C      = 5.0f;      // E1/E6: charge window 5-43 C (lead 9.5, 12.1 item 6).
const float    T_CHG_MAX_C      = 43.0f;     //        With USE_CE_PIN the firmware holds charging off outside
                                             //        it ("waiting to charge", white) and starts again by itself;
                                             //        without CE it can only warn (one red segment, unplug)
const float    T_CHG_HYST_C     = 2.0f;      // E6: starts again only inside 7-41 C
// Charge-current fold-back (lead 12.1 item 5, revised): 1.0 A -> 0.5 A while the
// cell is above 38 C (back below 36 C), so the charger's own heat does not push
// the cell out of the window. The prototype charger board's current is set by a
// fixed resistor and the XIAO has no free pin, so with the CE wire the firmware
// halves the AVERAGE current by holding CE off for half of each 60 s period
// (same average charger heat as 0.5 A; the cell's minutes of thermal lag smooth
// it). Without CE the firmware cannot fold back. Production switches the
// charger's current-set resistor instead (electronics.md B2.2).
const float    T_CHG_FOLD_ON_C  = 38.0f;     // E6: fold back above this ...
const float    T_CHG_FOLD_OFF_C = 36.0f;     // ... full current again below this
const uint32_t CHG_FOLD_PERIOD_MS = 60000UL; // E6: CE duty period during fold-back
const uint32_t CHG_FOLD_ON_MS   = 30000UL;   // E6: charging enabled 30 s of every 60 s (50 %)
// Every CE toggle restarts the charger's own safety timer [recalled], so the
// firmware keeps its own: charging enabled for 8 h in total since the cable went
// in, without reaching full, holds charging off until the cable is pulled
// (CHG_TIMEOUT). 8 h covers a 3 Ah cell from empty at 0.5 A with margin.
const uint32_t CHG_ON_LIMIT_MS  = 8UL * 3600000UL;
// --- Cell voltage (measured at the charger BAT pad, loaded)
const float    V_LOW_WARN       = 3.45f;     // E2: "low battery" warning (about 15 % left)
const float    V_CAP_MEDIUM     = 3.50f;     // E9: below this HIGH is not allowed (spec 8 W -> 5 W)
const float    V_CAP_LOW        = 3.30f;     // E9: below this LOW only (spec 3.5 W)
const float    V_CUT_USER       = 3.10f;     // E9/E2: user speeds stop (spec: < 3.1 V protective only)
const float    V_CUT_PROTECT    = 3.00f;     // E9: run-on stops too; the cell PCM is the backstop
const float    V_START_MARGIN   = 0.05f;     // E9: need V_CUT_USER + this to start
const float    V_WAKE_REARM     = 3.60f;     // E9: after run-on stops at V_CUT_PROTECT, automatic
                                             //     wakes stay locked out until USB power is seen
                                             //     or the cell reads above this (a charged cell)
const uint32_t V_FILTER_MS      = 5000UL;    // E9: a voltage limit must hold this long
// --- USB / charging
const float    V_BUS_PRESENT    = 4.00f;     // E1: VBUS above this = charger connected
const float    V_CHG_FULL       = 4.10f;     // E6: stop at 4.10 V under charge (spec 5.3.1), CE only
const float    V_CHG_RESUME     = 3.95f;     // E6: restart charging below this, CE only
const float    V_CHARGED_DETECT = 4.17f;     // E6: no CE - bq24074 terminates near 4.2 V
const uint32_t CHARGED_DETECT_MS= 120000UL;  // E6
const uint32_t CHARGED_SHOW_MS  = 10000UL;   // K14: full white ring for 10 s, then dark
// --- Fan control
const uint32_t KICK_MS          = 1500UL;    // start-up kick (K08 5.7)
const float    DUTY_SLEW_PCT_S  = 6.0f;      // A5: about 300 rpm/s on a 7530 (spec <= 300 rpm/s)
const float    RPM_SLEW_PER_S   = 300.0f;    // A5: spec 5.3.4
const float    PI_KP            = 0.005f;    // percent duty per rpm of error
const float    PI_KI            = 0.010f;    // percent duty per rpm-second; halve if it hunts
const uint32_t STALL_MS         = 3000UL;    // E10: no tach for 3 s above stallMinDutyPct
const uint32_t STALL_RETRY_MS   = 5000UL;    // E10
const uint8_t  STALL_RETRIES    = 3;         // E10
// --- Filter-due counter (weighted fan-hours, spec 5.3.4 backup signal)
const float    FILTER_DUE_WH    = 8.0f;      // F3: about 30 typical cooks (placeholder)
const float    FILTER_WEIGHT[3] = {0.6f, 1.0f, 1.5f};  // per hour at LOW / MEDIUM / HIGH
const uint32_t FILTER_SAVE_MS   = 360000UL;  // write to flash every 6 min of running
// --- Button
const uint32_t BTN_DEBOUNCE_MS  = 30UL;
const uint32_t BTN_LONG_MS      = 1000UL;    // lead s.3: hold 1 s = off
const uint32_t BTN_RESET_MS     = 5000UL;    // spec 5.3.4: hold 5 s inside the reset window = new filter
const uint32_t RESET_SWEEP_MS   = 1000UL;    // spec 5.3.4 (proposed): one white sweep after a
const uint32_t RESET_WINDOW_MS  = 10000UL;   // cartridge is detected, then one amber segment for 10 s

// =============================================================================
// 5. CALIBRATION (section A12.5 of the document)
// =============================================================================
const float ADC_VREF     = 3.30f;            // XIAO 3V3 rail; measure it and enter it here
const float R_PULL_EXH   = 2200.0f;          // exhaust NTC pull-up, 1 %
const float R_PULL_CELL  = 10000.0f;         // cell NTC pull-up, 1 %
const float VBAT_DIV     = 2.0f;             // (100 k + 100 k) / 100 k
const float VBUS_DIV     = 133.0f / 33.0f;   // (100 k + 33 k) / 33 k
const float VBAT_CAL     = 1.000f;           // multimeter reading / logged reading
const float VBUS_CAL     = 1.000f;
// Steinhart-Hart from three (temperature C, resistance ohm) points per NTC.
// Defaults are the plain 10 k / B3950 curve. Replace the exhaust points with
// the ATH10K1R25 datasheet R-T table (25 / 100 / 150 C) or your own ice-bath,
// room and boiling-water measurements.
const float NTC_EXH_CAL[3][2]  = { {25.0f, 10000.0f}, {100.0f, 697.5f}, {150.0f, 199.7f} };
const float NTC_CELL_CAL[3][2] = { { 0.0f, 33620.0f}, {25.0f, 10000.0f}, {60.0f, 2486.0f} };

// =============================================================================
// 6. RING APPEARANCE
//    Segment map (lead 9.6: 24-pixel prototype ring, 8 pixels per segment).
//    Segment k (0 = the LOW segment, 1 = MEDIUM, 2 = HIGH) lights pixels
//    k*8 to k*8+6; pixel k*8+7 sits under the black divider and stays dark.
//    RING_ROTATE turns the whole pattern so segment 0 lands where you want it.
//    With NUM_PIXELS = 16 the segments are pixels 0-3, 5-8 and 10-13.
// =============================================================================
const uint8_t RING_LEVEL   = 26;     // brightness cap, 0-255 (about 10 %, P03: a 24-pixel ring
                                     // at full white can pull about 1.4 A)
const float   RING_SMOOTH  = 0.12f;  // per 20 ms frame; gives ~0.4 s fades (K14: 300-600 ms)
const uint32_t WARN_PERIOD_MS = 10000UL; // low-battery / warm-cell reminder every 10 s
const uint32_t CHG_WAIT_BREATH_MS = 8000UL; // "waiting to charge": one segment breathing, 8 s period
                                         // (run-on breathes over 4 s)

// =============================================================================
// 7. TYPES AND STATE
// =============================================================================
enum State : uint8_t { ST_OFF, ST_LOW, ST_MEDIUM, ST_HIGH, ST_RUN_ON, ST_FAULT, ST_TEST };
enum Fault : uint8_t { F_NONE, F_FIRE, F_CELL_HOT, F_NTC_EXH, F_STALL, F_NTC_CELL, F_NO_CART };
const char* const STATE_NAME[] = { "OFF", "LOW", "MEDIUM", "HIGH", "RUN_ON", "FAULT", "TEST" };
const char* const FAULT_NAME[] = { "", "FIRE", "CELL_HOT", "NTC_EXH", "STALL", "NTC_CELL", "NO_CART" };
const char  SPEED_CHAR[] = { 'L', 'M', 'H' };

struct ShCoef { float a, b, c; };
typedef void (*PixelFn)(uint8_t, float);   // typedef keeps the Arduino prototype generator happy
ShCoef shExh, shCell;

State    state = ST_OFF;
Fault    fault = F_NONE;
bool     faultFanAllowed = false;    // sensor faults: the fan may run (exhaust NTC: HIGH; cell NTC: MEDIUM)
int8_t   userSpeed = 1;              // 0 LOW, 1 MEDIUM, 2 HIGH
int8_t   runSpeed  = -1;             // speed actually running, -1 = fan off
uint8_t  stepUp    = 0;                  // exhaust step-up (0 or 1)
uint32_t stepUpHotSince = 0, stepUpSince = 0;
uint8_t  cellStepUp = 0;                 // cell-temperature step-up (0 or 1, lead 12.1 item 5)
uint32_t cellHotSince = 0, cellCoolSince = 0, cellStepUpSince = 0;
int8_t   capSpeed  = 2;              // battery derating cap (only moves down while running)
uint32_t capLowSince = 0, capMedSince = 0;
uint32_t runOnStart = 0;
bool     hotLidWake = HOT_LID_WAKE_DEFAULT;
bool     hotLidBlocked = false;          // set by a fire stop; cleared when the exhaust is cool
bool     lowBattLockout = false;         // set when run-on stops at V_CUT_PROTECT; no automatic
                                         // wakes until USB power is seen or the cell is recharged
uint32_t hotLidRateSince = 0;
uint32_t stateSince = 0;
float    medLps = MEDIUM_LPS_DEFAULT;    // MEDIUM set-point in use (serial 'm' until reset)
bool     fireLogOnly = false;            // A3 gas test only; always false after a reset
bool     fireLogged = false;             // log-only: this fire episode already logged
bool     cellAbortLatched = false;       // CELL_55_ABORT logged for this warm-up

// sensors
float    tExh = NAN, tExhLastValid = NAN, dTdt = 0.0f;
bool     tExhValid = false;
uint8_t  exhBadTicks = 0, exhLostHotTicks = 0;
float    tCell = NAN;
bool     tCellValid = false;
uint8_t  cellBadTicks = 0;
float    vBat = NAN, vBus = 0.0f;
bool     usbPresent = false;
bool     cartPresent = true;
uint32_t cartChangeSince = 0;
bool     cartRaw = true;
float    exhHist[21];                // 2 s of exhaust history at 10 Hz
uint8_t  exhHistIdx = 0, exhHistCount = 0;
uint8_t  fireTicks = 0;
uint32_t lowUserSince = 0, lowProtSince = 0;

// fan
bool     railOn = false;
float    dutyPct = 0.0f;
float    rpmSet = 0.0f, piInteg = 0.0f;
uint32_t fanOnSince = 0, stallSince = 0, stallWaitUntil = 0;
uint8_t  stallCount = 0;
float    testDuty = 0.0f;
bool     sweepActive = false;
uint32_t sweepStart = 0;
uint32_t pwmTop = 0;

// tach (written in the interrupt)
volatile uint32_t tachCount = 0;
volatile uint32_t tachLastUs = 0;
uint32_t tachSlots[4] = {0, 0, 0, 0};
uint8_t  tachSlotIdx = 0;
uint32_t tachPrevCount = 0;
float    rpm = 0.0f;

// charging
bool     ceInhibit = false, chgTempInhibit = false, chargedLatched = false;
uint32_t fullSince = 0, chargedShowUntil = 0;
bool     chgFold = false, chgTimeout = false;    // fold-back active; charge-time limit reached
uint32_t chgFoldSince = 0, chgOnMs = 0;          // fold-back start; charging-enabled time on this cable

// filter counter
float    filterWh = 0.0f;
bool     filterDirty = false;
uint32_t filterRunMs = 0;
const uint32_t FILTER_MAGIC = 0x50484631UL;   // "PHF1"
struct FilterStore { uint32_t magic; float wh; uint32_t check; };
const int      EE_ADDR_FILTER = 0;            // flash-emulated EEPROM layout
const int      EE_ADDR_LATCH  = 32;
// Fire latch, kept in flash so that a watchdog reset, a brown-out or the power
// switch cannot clear a fire stop. Only a press with the exhaust below
// T_FIRE_CLEAR_C clears it. Uploading a new sketch does not clear it either.
const uint32_t LATCH_MAGIC = 0x50484632UL;    // "PHF2"
struct LatchStore { uint32_t magic; uint32_t fire; uint32_t check; };
// Low-battery wake lockout, also kept in flash (same record layout). Without it
// a brown-out reset of the logic boost on a nearly flat cell would forget the
// lockout, and the hot-lid wake could restart the fan, sag the cell, reset, and
// start again. Written only when the lockout changes.
const int      EE_ADDR_LOCKOUT = 48;
const uint32_t LOCKOUT_MAGIC = 0x50484633UL;  // "PHF3"

// button
bool     btnRaw = false, btnStable = false, btnArmed = true;
bool     btnLongSent = false, btnResetSent = false, btnBeganInOff = false, btnBeganInWindow = false;
uint32_t btnRawSince = 0, btnDownAt = 0, btnLastPoll = 0;
bool     evShort = false, evLong = false, evReset = false;

// ring
Adafruit_NeoPixel ring(NUM_PIXELS, PIN_RING,
                       RING_IS_RGBW ? (NEO_GRBW + NEO_KHZ800) : (NEO_GRB + NEO_KHZ800));
float    pixCur[NUM_PIXELS][4];
float    pixTgt[NUM_PIXELS][4];
uint32_t amberUntil = 0, confirmUntil = 0, refuseUntil = 0, lowBattShowUntil = 0;
uint32_t noCartShowUntil = 0, fireWarnUntil = 0;
uint32_t resetSweepStart = 0, resetWindowUntil = 0;   // new-cartridge reset window
uint32_t warnCycleStart = 0;

// timing and log
uint32_t lastTick = 0, lastFrame = 0, lastLog = 0, lastTachSlot = 0, bootMs = 0;
char     evBuf[120];
char     cmdBuf[24];
uint8_t  cmdLen = 0;

// =============================================================================
// 8. SMALL HELPERS
// =============================================================================
static float clampf(float x, float lo, float hi) { return x < lo ? lo : (x > hi ? hi : x); }

static void addEvent(const char* e) {
  size_t n = strlen(evBuf);
  if (n + strlen(e) + 2 >= sizeof(evBuf)) return;   // log line full; drop the event
  if (n > 0) { evBuf[n++] = ';'; evBuf[n] = 0; }
  strcat(evBuf, e);
}

static bool fanRunningState() {
  return state == ST_LOW || state == ST_MEDIUM || state == ST_HIGH || state == ST_RUN_ON;
}

// The fan is meant to run: a running state, or a sensor fault that keeps it running.
static bool fanOnState() {
  return fanRunningState() || (state == ST_FAULT && faultFanAllowed);
}

static bool timerActive(uint32_t until, uint32_t now) { return (int32_t)(until - now) > 0; }

static void setState(State s, uint32_t now) {
  if (s != state) { state = s; stateSince = now; }
}

// MEDIUM set-point (lead 9.3): position of medLps inside 3.60-4.00 L/s.
static float medFrac() {
  return clampf((medLps - MEDIUM_LPS_MIN) / (MEDIUM_LPS_MAX - MEDIUM_LPS_MIN), 0.0f, 1.0f);
}
// Open-loop duty and closed-loop rpm for speed s (0 LOW, 1 MEDIUM, 2 HIGH).
static float speedDuty(int8_t s) {
  if (s <= 0) return FAN.dutyPct[0];
  if (s >= 2) return FAN.dutyPct[3];
  return FAN.dutyPct[1] + (FAN.dutyPct[2] - FAN.dutyPct[1]) * medFrac();
}
static float speedRpm(int8_t s) {
  if (s <= 0) return FAN.rpmTarget[0];
  if (s >= 2) return FAN.rpmTarget[3];
  return FAN.rpmTarget[1] + (FAN.rpmTarget[2] - FAN.rpmTarget[1]) * medFrac();
}

// Steinhart-Hart coefficients from three calibration points.
// Done once at start-up in double precision (slow on the RP2040, but only once).
static ShCoef shFromPoints(const float p[3][2]) {
  double L1 = log((double)p[0][1]), L2 = log((double)p[1][1]), L3 = log((double)p[2][1]);
  double Y1 = 1.0 / (p[0][0] + 273.15), Y2 = 1.0 / (p[1][0] + 273.15), Y3 = 1.0 / (p[2][0] + 273.15);
  double g2 = (Y2 - Y1) / (L2 - L1);
  double g3 = (Y3 - Y1) / (L3 - L1);
  double c = ((g3 - g2) / (L3 - L2)) / (L1 + L2 + L3);
  double b = g2 - c * (L1 * L1 + L1 * L2 + L2 * L2);
  double a = Y1 - (b + L1 * L1 * c) * L1;
  ShCoef k;
  k.a = (float)a; k.b = (float)b; k.c = (float)c;
  return k;
}

static float adcAvg(uint8_t pin) {
  uint32_t sum = 0;
  for (uint8_t i = 0; i < 16; i++) sum += (uint32_t)analogRead(pin);
  return (float)sum / 16.0f;
}

// Reads an NTC divider (pull-up to 3V3, NTC to GND). Returns false for an open or
// shorted sensor. Ratiometric, so the 3V3 value does not matter here.
static bool readNtc(uint8_t pin, float rPull, const ShCoef& k, float& tOut) {
  float x = adcAvg(pin) / 4095.0f;
  if (x < 0.005f || x > 0.995f) return false;
  float r = rPull * x / (1.0f - x);
  float L = logf(r);
  float invT = k.a + k.b * L + k.c * L * L * L;
  if (invT <= 0.0f) return false;
  tOut = 1.0f / invT - 273.15f;
  return true;
}

static float readVolts(uint8_t pin, float div, float cal) {
  return adcAvg(pin) / 4095.0f * ADC_VREF * div * cal;
}

// =============================================================================
// 9. TACH
// =============================================================================
void tachIsr() {
  uint32_t t = micros();
  if ((uint32_t)(t - tachLastUs) >= FAN.tachMinUs) { tachCount++; tachLastUs = t; }
}

// Called every 250 ms: rpm from the pulses of the last 1 s (four slots).
static void tachSlot() {
  noInterrupts();
  uint32_t c = tachCount;
  interrupts();
  tachSlots[tachSlotIdx] = c - tachPrevCount;
  tachPrevCount = c;
  tachSlotIdx = (uint8_t)((tachSlotIdx + 1) & 3);
  uint32_t n = tachSlots[0] + tachSlots[1] + tachSlots[2] + tachSlots[3];
  rpm = (FAN.hasTach && FAN.tachPpr > 0) ? (float)n * 60.0f / (float)FAN.tachPpr : 0.0f;
}

// =============================================================================
// 10. FAN OUTPUT
// =============================================================================
static void pwmWrite(float duty);

static void pwmBegin() {
  if (!FAN.hasPwm) {                       // V1 2-wire fan: plain on/off on Q4
    pinMode(PIN_FAN_PWM, OUTPUT);
    digitalWrite(PIN_FAN_PWM, LOW);
    return;
  }
  gpio_set_function(PIN_FAN_PWM, GPIO_FUNC_PWM);
  uint slice = pwm_gpio_to_slice_num(PIN_FAN_PWM);
  uint32_t sys = clock_get_hz(clk_sys);    // 133 MHz by default on arduino-pico
  float div = 1.0f;
  uint32_t top = sys / FAN.pwmHz - 1;
  while (top > 65534UL) { div *= 2.0f; top = (uint32_t)((float)sys / div / (float)FAN.pwmHz) - 1; }
  pwm_set_clkdiv(slice, div);
  pwm_set_wrap(slice, (uint16_t)top);
  pwmTop = top;
  pwmWrite(0.0f);                          // command 0 % (ESC: no pulses) from the start
  pwm_set_enabled(slice, true);
}

// duty = what the FAN should see, 0-100 %. Q3 inverts for 4-wire fans.
// For an inverted (4-wire) fan, 0 % means Q3 fully on and the fan's PWM wire
// held low. fanStop() uses this, so that if the 12 V boost passes the cell
// voltage through while disabled (A9 stage 1), the fan is not also told to
// run at full speed by its own PWM pull-up.
// ESC (servo): no pulses at all while the rail is off (the ESC is unpowered);
// with the rail on, 0 % = 1000 us (stop, and the arming signal).
static void pwmWrite(float duty) {
  if (!FAN.hasPwm) { digitalWrite(PIN_FAN_PWM, duty > 0.0f ? HIGH : LOW); return; }
  if (FAN.servo) {
    uint32_t lv = 0;
    if (railOn) {
      float us = SERVO_MIN_US + (SERVO_MAX_US - SERVO_MIN_US) * clampf(duty, 0.0f, 100.0f) / 100.0f;
      lv = (uint32_t)(us * 1.0e-6f * (float)FAN.pwmHz * (float)(pwmTop + 1) + 0.5f);
      if (lv > pwmTop) lv = pwmTop;
    }
    pwm_set_gpio_level(PIN_FAN_PWM, (uint16_t)lv);
    return;
  }
  float d = clampf(duty, 0.0f, 100.0f) / 100.0f;
  if (FAN.pwmInverted) d = 1.0f - d;
  uint32_t level = (uint32_t)(d * (float)(pwmTop + 1) + 0.5f);
  if (level > pwmTop + 1) level = pwmTop + 1;
  pwm_set_gpio_level(PIN_FAN_PWM, (uint16_t)level);
}

static void railSet(bool on) {
  railOn = on;
  digitalWrite(PIN_FAN_EN, on ? HIGH : LOW);     // HIGH = boost EN high = fan rail on
}

static void fanStop() {
  railSet(false);
  dutyPct = 0.0f;
  pwmWrite(0.0f);          // 4-wire: Q3 on, PWM wire low (0 %). 2-wire: Q4 off. Nidec: line released
                           // (stop). ESC: no pulses.
  piInteg = 0.0f;
  rpmSet = 0.0f;
  fanOnSince = 0;
  stallSince = 0;
}

static bool enterFault(Fault f, uint32_t now);

static void fanUpdate(uint32_t now, float dt) {
  bool want = (runSpeed >= 0) || (state == ST_TEST && testDuty > 0.0f);
  if (usbPresent) want = false;                          // spec R17: no fan on USB
  if (stallWaitUntil != 0 && (int32_t)(now - stallWaitUntil) < 0) want = false;
  if (!want) { if (railOn || dutyPct > 0.0f) fanStop(); return; }
  stallWaitUntil = 0;

  if (!railOn) { railSet(true); fanOnSince = now; if (fanOnSince == 0) fanOnSince = 1; dutyPct = 0.0f; }

  float target;
  bool closed = false;
  if (state == ST_TEST) {
    target = testDuty;
  } else if (!FAN.hasPwm) {
    target = 100.0f;
  } else if (CLOSED_LOOP_RPM && FAN.hasTach) {
    closed = true;
    float sp = speedRpm(runSpeed);
    float step = RPM_SLEW_PER_S * dt;
    if (rpmSet < sp) rpmSet = (rpmSet + step > sp) ? sp : rpmSet + step;
    else if (rpmSet > sp) rpmSet = (rpmSet - step < sp) ? sp : rpmSet - step;
    float ff = speedDuty(runSpeed) * (rpmSet / sp);      // feed-forward from the open-loop table
    float err = rpmSet - rpm;
    if (now - fanOnSince > 2000UL) piInteg = clampf(piInteg + PI_KI * err * dt, -40.0f, 40.0f);
    target = clampf(ff + PI_KP * err + piInteg, 0.0f, 100.0f);
  } else {
    target = speedDuty(runSpeed);
  }

  bool kicking = (now - fanOnSince) < KICK_MS;
  if (kicking && target < FAN.kickPct) target = FAN.kickPct;
  bool arming = FAN.armMs > 0 && (now - fanOnSince) < FAN.armMs;
  if (arming) { target = 0.0f; piInteg = 0.0f; rpmSet = 0.0f; }   // ESC: stop signal until armed

  if (closed || !FAN.hasPwm || dutyPct <= 0.0f || kicking || arming) {
    dutyPct = target;
  } else {                                               // open loop: slew-limited changes
    float step = DUTY_SLEW_PCT_S * dt;
    if (target > dutyPct) dutyPct = (dutyPct + step > target) ? target : dutyPct + step;
    else dutyPct = (dutyPct - step < target) ? target : dutyPct - step;
  }
  pwmWrite(dutyPct);

  // Stall: no tach while driven. Rail off, retry, then latch (K08 5.8).
  if (FAN.hasTach && (now - fanOnSince) > STALL_MS && dutyPct >= FAN.stallMinDutyPct && rpm < FAN.stallRpm) {
    if (stallSince == 0) stallSince = now;
    else if (now - stallSince >= STALL_MS) {
      stallCount++;
      stallSince = 0;
      if (stallCount > STALL_RETRIES) { fanStop(); enterFault(F_STALL, now); return; }
      addEvent("STALL_RETRY");
      fanStop();
      stallWaitUntil = now + STALL_RETRY_MS;
      if (stallWaitUntil == 0) stallWaitUntil = 1;
    }
  } else {
    stallSince = 0;
    if (rpm >= FAN.stallRpm) stallCount = 0;
  }
}

// =============================================================================
// 11. FILTER COUNTER (flash-emulated EEPROM)
// =============================================================================
static uint32_t filterCheck(const FilterStore& s) {
  uint32_t bits;
  memcpy(&bits, &s.wh, sizeof(bits));
  return s.magic ^ bits ^ 0xA5A5A5A5UL;
}

static void filterLoad() {
  FilterStore s;
  EEPROM.get(EE_ADDR_FILTER, s);
  if (s.magic == FILTER_MAGIC && s.check == filterCheck(s) && s.wh >= 0.0f && s.wh < 1000.0f) filterWh = s.wh;
  else filterWh = 0.0f;
}

static void filterSave() {
  FilterStore s;
  s.magic = FILTER_MAGIC;
  s.wh = filterWh;
  s.check = filterCheck(s);
  EEPROM.put(EE_ADDR_FILTER, s);
  EEPROM.commit();               // about 50 ms of flash write; tach pulses are missed meanwhile
  filterDirty = false;
  filterRunMs = 0;
}

static bool filterDue() { return filterWh >= FILTER_DUE_WH; }

static uint32_t latchCheck(const LatchStore& s) { return s.magic ^ s.fire ^ 0x5A5A5A5AUL; }

static bool fireLatchLoad() {
  LatchStore s;
  EEPROM.get(EE_ADDR_LATCH, s);
  return s.magic == LATCH_MAGIC && s.check == latchCheck(s) && s.fire == 1UL;
}

static void fireLatchSave(bool on) {
  LatchStore s;
  s.magic = LATCH_MAGIC;
  s.fire = on ? 1UL : 0UL;
  s.check = latchCheck(s);
  EEPROM.put(EE_ADDR_LATCH, s);
  EEPROM.commit();               // the fan is already stopped when this runs
}

static bool lockoutLoad() {
  LatchStore s;
  EEPROM.get(EE_ADDR_LOCKOUT, s);
  return s.magic == LOCKOUT_MAGIC && s.check == latchCheck(s) && s.fire == 1UL;
}

static void lockoutSet(bool on) {
  if (lowBattLockout == on) return;
  lowBattLockout = on;
  LatchStore s;
  s.magic = LOCKOUT_MAGIC;
  s.fire = on ? 1UL : 0UL;
  s.check = latchCheck(s);
  EEPROM.put(EE_ADDR_LOCKOUT, s);
  EEPROM.commit();               // rare: once when the reserve is used up, once when re-armed
}

// New-cartridge reset window (spec 5.3.4, K14 section 5; pattern proposed):
// one white sweep, then one amber segment for 10 s. A 5 s hold that starts
// inside the window resets the counter; outside it a 5 s hold does nothing, so
// a lid resting on its cap cannot reset the counter.
static void openResetWindow(uint32_t now) {
  if (state != ST_OFF || usbPresent) return;
  resetSweepStart = now;
  resetWindowUntil = now + RESET_SWEEP_MS + RESET_WINDOW_MS;
  if (resetWindowUntil == 0) resetWindowUntil = 1;
  addEvent("RESET_WINDOW");
}

// =============================================================================
// 12. STATE CHANGES
// =============================================================================
static void enterOff(uint32_t now, const char* why) {
  setState(ST_OFF, now);
  fault = F_NONE;
  faultFanAllowed = false;
  stepUp = 0; stepUpHotSince = 0;
  sweepActive = false; testDuty = 0.0f;
  capSpeed = 2; capLowSince = capMedSince = 0;
  stallCount = 0; stallWaitUntil = 0;
  addEvent(why);
  if (filterDirty) filterSave();
}

static void enterRunOn(uint32_t now, const char* why) {
  setState(ST_RUN_ON, now);
  runOnStart = now;
  hotLidRateSince = 0;
  addEvent(why);
}

// Returns true if the state changed (a new or higher-priority fault).
static bool enterFault(Fault f, uint32_t now) {
  if (state == ST_FAULT && fault != F_NONE && f >= fault) return false;   // keep the higher-priority fault
  bool wasRunning = fanOnState();
  setState(ST_FAULT, now);
  fault = f;
  // Sensor faults keep a running fan running (lead 9.4: exhaust NTC -> HIGH,
  // computeRunSpeed); the user can still switch it off. Every other fault stops it.
  faultFanAllowed = (f == F_NTC_EXH || f == F_NTC_CELL) && wasRunning;
  sweepActive = false; testDuty = 0.0f;
  resetWindowUntil = 0;
  if (!faultFanAllowed) { fanStop(); runSpeed = -1; }   // stop now, before any flash write
  char e[24];
  strcpy(e, "FAULT_");
  strcat(e, FAULT_NAME[f]);
  addEvent(e);
  if (f == F_FIRE) {
    hotLidBlocked = true;                       // no self-restart after a fire until cool
    fireLatchSave(true);                        // and none after a reset either
  }
  if (filterDirty) filterSave();
  return true;
}

static bool canStart(uint32_t now, bool quiet) {
  const char* why = nullptr;
  if (usbPresent) why = "REFUSE_USB";
  else if (USE_HALL && !cartPresent) why = "REFUSE_NO_CART";
  else if (tCellValid && tCell >= T_CELL_STOP_C) why = "REFUSE_CELL_HOT";
  else if (!isnan(vBat) && vBat < V_CUT_USER + V_START_MARGIN) why = "REFUSE_LOW_BATT";
  if (why == nullptr) return true;
  if (!quiet) {
    addEvent(why);
    if (strcmp(why, "REFUSE_LOW_BATT") == 0) lowBattShowUntil = now + 3000UL;
    else if (strcmp(why, "REFUSE_NO_CART") == 0) noCartShowUntil = now + 2000UL;
    else if (strcmp(why, "REFUSE_USB") != 0) refuseUntil = now + 2000UL;
  }
  return false;
}

static void startUser(uint32_t now) {
  if (!canStart(now, false)) return;
  userSpeed = 1;                                   // first press = MEDIUM (lead s.3)
  setState(ST_MEDIUM, now);
  resetWindowUntil = 0;
  addEvent("ON_MEDIUM");
  if (filterDue()) amberUntil = now + 3000UL;      // 3 amber pulses = filter due
}

static bool lidNeedsRunOn() {
  if (tExhValid && tExh >= T_RUNON_ENTER_C) return true;
  if (CELL_TYPE == CELL_30Q && tCellValid && tCell >= T_CELL_HOLD_C) return true;
  return false;
}

static void userOff(uint32_t now, const char* why) {
  if (!usbPresent && lidNeedsRunOn() && !(USE_HALL && !cartPresent)) enterRunOn(now, why);
  else enterOff(now, why);
  if (filterDue()) amberUntil = now + 3000UL;
}

static void handleButton(uint32_t now) {
  bool s = evShort, l = evLong, r = evReset;
  bool inWindow = btnBeganInWindow;
  evShort = evLong = evReset = false;
  if (!(s || l || r)) return;
  if (s) addEvent("BTN_SHORT");
  if (l) addEvent("BTN_HOLD_1S");
  if (r) addEvent("BTN_HOLD_5S");

  switch (state) {
    case ST_OFF:
      if (r) {                                      // new cartridge: only inside the reset window
        if (!usbPresent && inWindow) {
          filterWh = 0.0f; filterSave(); confirmUntil = now + 3000UL; resetWindowUntil = 0;
          addEvent("FILTER_RESET");
        } else {
          addEvent("RESET_IGNORED");                // e.g. a lid resting on its cap
        }
      } else if (s) {
        startUser(now);
      }
      break;
    case ST_LOW: case ST_MEDIUM: case ST_HIGH:
      if (l) {
        userOff(now, "USER_OFF");
      } else if (s) {
        userSpeed = (userSpeed == 1) ? 2 : (userSpeed == 2 ? 0 : 1);   // M -> H -> L -> M
        setState(userSpeed == 0 ? ST_LOW : (userSpeed == 1 ? ST_MEDIUM : ST_HIGH), now);
      }
      break;
    case ST_RUN_ON:
      if (s) startUser(now);                        // a press restarts at MEDIUM
      break;                                        // a hold is ignored: run-on is protective
    case ST_FAULT:
      if (s) {
        if (usbPresent) { addEvent("REFUSE_USB"); break; }   // charging: a press does nothing
        bool ok = false;
        switch (fault) {
          case F_FIRE:     ok = tExhValid && tExh < T_FIRE_CLEAR_C; break;
          case F_CELL_HOT: ok = tCellValid && tCell < T_CELL_CLEAR_C; break;
          case F_STALL:    ok = true; break;
          case F_NTC_EXH:  ok = tExhValid; break;
          case F_NTC_CELL: ok = tCellValid; break;
          case F_NO_CART:  ok = cartPresent; break;
          default:         ok = true; break;
        }
        if (ok) {
          // The cause has cleared: the press clears the fault and, as from OFF,
          // starts the fan at MEDIUM (spec 5.3.4). If a start is not allowed
          // (no cartridge, cell hot, low battery) the unit stays OFF.
          if (fault == F_FIRE) fireLatchSave(false);
          stallCount = 0;
          enterOff(now, "FAULT_CLEARED");
          startUser(now);
        } else if (fault == F_NTC_EXH && !faultFanAllowed) {
          // Exhaust sensor still open or short, fan stopped: a press runs the
          // fan at HIGH with the red blink (spec 5.3.4; lead 9.4). Not without
          // a working cell sensor (the same rule as a cell-NTC fault).
          if (!tCellValid) { addEvent("REFUSE_NO_CELL_NTC"); refuseUntil = now + 2000UL; }
          else if (canStart(now, false)) { faultFanAllowed = true; addEvent("SENSOR_FAULT_RUN_HIGH"); }
        } else if (faultFanAllowed) {
          addEvent("SENSOR_FAULT_PRESS_IGNORED");   // the fan stays at its fault speed
        } else {
          addEvent("CLEAR_REFUSED");
          if (fault == F_NO_CART) noCartShowUntil = now + 2000UL;
        }
      } else if (l && faultFanAllowed) {
        faultFanAllowed = false;                    // sensor fault: the user can switch the fan off
        addEvent("FAULT_FAN_OFF");
      }
      break;
    case ST_TEST:
      enterOff(now, "TEST_END_BTN");
      break;
  }
}

// =============================================================================
// 13. SENSORS AND PROTECTION (10 Hz)
// =============================================================================
static void readSensors(uint32_t now) {
  float t;
  // exhaust
  if (readNtc(PIN_NTC_EXH, R_PULL_EXH, shExh, t)) {
    tExh = tExhValid ? (tExh + 0.5f * (t - tExh)) : t;
    tExhValid = true;
    tExhLastValid = tExh;
    exhBadTicks = 0;
    exhLostHotTicks = 0;
  } else {
    if (exhBadTicks < 255) exhBadTicks++;
    // A sensor lost while it read above the rate-trip arming level is treated
    // as fire (burnt or shorted leads).
    if (!isnan(tExhLastValid) && tExhLastValid >= T_FIRE_RATE_ARM_C && exhLostHotTicks < 255) exhLostHotTicks++;
    if (exhBadTicks >= 10) tExhValid = false;
  }
  // rate of rise over 2 s
  if (tExhValid) {
    exhHist[exhHistIdx] = tExh;
    exhHistIdx = (uint8_t)((exhHistIdx + 1) % 21);
    if (exhHistCount < 21) exhHistCount++;
    dTdt = (exhHistCount == 21) ? (tExh - exhHist[exhHistIdx]) / 2.0f : 0.0f;
  } else {
    exhHistCount = 0; dTdt = 0.0f;
  }
  // cell
  if (readNtc(PIN_NTC_CELL, R_PULL_CELL, shCell, t)) {
    tCell = tCellValid ? (tCell + 0.3f * (t - tCell)) : t;
    tCellValid = true;
    cellBadTicks = 0;
  } else {
    if (cellBadTicks < 255) cellBadTicks++;
    if (cellBadTicks >= 10) tCellValid = false;
  }
  // voltages
  float vb = readVolts(PIN_VBAT, VBAT_DIV, VBAT_CAL);
  vBat = isnan(vBat) ? vb : vBat + 0.2f * (vb - vBat);
  if (USE_VBUS_SENSE) {
    vBus = readVolts(PIN_VBUS, VBUS_DIV, VBUS_CAL);
    bool usb = vBus >= (usbPresent ? V_BUS_PRESENT - 0.3f : V_BUS_PRESENT);
    if (usb != usbPresent) {
      usbPresent = usb;
      addEvent(usb ? "USB_IN" : "USB_OUT");
      if (usb) resetWindowUntil = 0;                // no counter reset while charging
    }
  }
  // cartridge (Hall output LOW = magnet present), 0.5 s debounce
  bool c = USE_HALL ? (digitalRead(PIN_HALL) == LOW) : true;
  if (c != cartRaw) { cartRaw = c; cartChangeSince = now; }
  if (cartRaw != cartPresent && now - cartChangeSince >= 500UL) {
    cartPresent = cartRaw;
    addEvent(cartPresent ? "CART_IN" : "CART_OUT");
    if (cartPresent) openResetWindow(now);          // a cartridge was (re)fitted
    else resetWindowUntil = 0;
  }
}

static void protectionTick(uint32_t now) {
  // --- 1. Fire stop (level, or rate of rise while hot, or sensor lost while hot).
  //        Latches, also across a reset (fireLatchSave). The event names the cause.
  //        Log-only (gas test A3, serial "gasA3", until the next reset): the
  //        condition is logged once per episode and the ring blinks red; the fan
  //        is not stopped. The 170 C thermostat TH1 is the fire cut then.
  bool fireLevel = tExhValid && tExh >= T_FIRE_LEVEL_C;
  bool fireRate  = tExhValid && tExh >= T_FIRE_RATE_ARM_C && dTdt >= FIRE_RATE_KPS;
  bool fireLost  = exhLostHotTicks >= FIRE_CONFIRM_TICKS;
  bool fireNow   = fireLevel || fireRate || fireLost;
  fireTicks = fireNow ? (uint8_t)(fireTicks < 255 ? fireTicks + 1 : 255) : 0;
  if (!fireNow) fireLogged = false;
  if (fireTicks >= FIRE_CONFIRM_TICKS && !(state == ST_FAULT && fault == F_FIRE)) {
    const char* cause = fireLevel ? "FIRE_LEVEL" : (fireRate ? "FIRE_RATE" : "FIRE_SENSOR_LOST");
    if (fireLogOnly) {
      fireWarnUntil = now + 10000UL;
      if (!fireLogged) { addEvent(cause); addEvent("FIRE_NOT_STOPPED_LOG_ONLY"); fireLogged = true; }
    } else {
      addEvent(cause);
      if (enterFault(F_FIRE, now)) return;
    }
  }

  // --- 2. Cell too hot: stop discharging (lead 9.5 cell rules)
  if (tCellValid && tCell >= T_CELL_STOP_C && enterFault(F_CELL_HOT, now)) return;
  // 55 C: warning; a live-cell test is aborted here (lead 9.5). Logged once per warm-up.
  if (tCellValid && tCell >= T_CELL_WARN_C && !cellAbortLatched) { cellAbortLatched = true; addEvent("CELL_55_ABORT_TEST"); }
  if (tCellValid && tCell < T_CELL_WARN_C - 2.0f) cellAbortLatched = false;

  // --- 3. Sensor faults (open or shorted NTC for 1 s)
  if (!tExhValid && exhBadTicks >= 10 && enterFault(F_NTC_EXH, now)) return;
  if (!tCellValid && cellBadTicks >= 10 && enterFault(F_NTC_CELL, now)) return;

  // --- 4. Cartridge removed while running (the hardware gate has already cut the rail)
  if (USE_HALL && !cartPresent && (fanRunningState() || state == ST_TEST) && enterFault(F_NO_CART, now)) return;
  if (USE_HALL && !cartPresent && state == ST_FAULT && faultFanAllowed) {
    faultFanAllowed = false;                       // spec 5.3.4: fan off; no restart on refit
    addEvent("CART_OUT_FAN_OFF");
  }
  if (state == ST_FAULT && fault == F_NO_CART && cartPresent) { enterOff(now, "CART_BACK"); openResetWindow(now); return; }

  // --- 5. USB power present: the fan stops (hardware gate Q2 does the same)
  if (usbPresent && (fanRunningState() || state == ST_TEST)) { enterOff(now, "STOP_USB"); return; }
  if (usbPresent && state == ST_FAULT && faultFanAllowed) { faultFanAllowed = false; addEvent("STOP_USB"); }

  // --- 6. Low battery (loaded voltage, held for V_FILTER_MS)
  bool userRun = (state == ST_LOW || state == ST_MEDIUM || state == ST_HIGH || state == ST_TEST);
  if (userRun && vBat < V_CUT_USER) {
    if (lowUserSince == 0) lowUserSince = now;
    else if (now - lowUserSince >= V_FILTER_MS) {
      lowUserSince = 0;
      lowBattShowUntil = now + 10000UL;
      if (state != ST_TEST && lidNeedsRunOn() && vBat >= V_CUT_PROTECT) enterRunOn(now, "LOW_BATT_RUN_ON");
      else enterOff(now, "LOW_BATT_OFF");
      return;
    }
  } else lowUserSince = 0;
  if ((state == ST_RUN_ON || (state == ST_FAULT && faultFanAllowed)) && vBat < V_CUT_PROTECT) {
    if (lowProtSince == 0) lowProtSince = now;
    else if (now - lowProtSince >= V_FILTER_MS) {
      lowProtSince = 0;
      lowBattShowUntil = now + 10000UL;
      lockoutSet(true);                        // reserve used up: no automatic restarts (kept in flash)
      if (state == ST_FAULT) { faultFanAllowed = false; addEvent("LOW_BATT_FAULT_FAN_OFF"); }
      else enterOff(now, "LOW_BATT_PROTECT_OFF");
      return;
    }
  } else lowProtSince = 0;

  // --- 7. Battery derating caps (spec table, translated to speed caps). Only
  //        move down while the fan runs (sensor-fault running included); reset at OFF.
  if (fanOnState()) {
    if (vBat < V_CAP_LOW) { if (capLowSince == 0) capLowSince = now; else if (now - capLowSince >= V_FILTER_MS && capSpeed > 0) { capSpeed = 0; addEvent("DERATE_LOW"); } }
    else capLowSince = 0;
    if (vBat < V_CAP_MEDIUM) { if (capMedSince == 0) capMedSince = now; else if (now - capMedSince >= V_FILTER_MS && capSpeed > 1) { capSpeed = 1; addEvent("DERATE_MEDIUM"); } }
    else capMedSince = 0;
  }

  // --- 8. OFF-state wakes: warm 30Q cell (the fan is its cooling), then hot lid.
  //        Without the lockout, a cell that recovers a little at rest after the
  //        run-on reserve ran out would wake, sag, stop and wake again for ever.
  if (hotLidBlocked && tExhValid && tExh < T_RUNON_EXIT_C) hotLidBlocked = false;
  if (lowBattLockout && (usbPresent || (!isnan(vBat) && vBat >= V_WAKE_REARM))) {
    lockoutSet(false);
    addEvent("WAKE_REARMED");
  }
  if (state == ST_OFF && !usbPresent && !lowBattLockout && !(USE_HALL && !cartPresent) && !isnan(vBat) && vBat >= V_CUT_PROTECT + V_START_MARGIN) {
    if (CELL_TYPE == CELL_30Q && tCellValid && tCell >= T_CELL_HOLD_C) { resetWindowUntil = 0; enterRunOn(now, "WAKE_CELL_HOLD"); return; }
    if (hotLidWake && !hotLidBlocked && tExhValid) {
      bool rising = (tExh >= T_HOTLID_RATE_MIN_C && dTdt >= HOTLID_RATE_KPS);
      if (rising) { if (hotLidRateSince == 0) hotLidRateSince = now; } else hotLidRateSince = 0;
      if (tExh >= T_HOTLID_WAKE_C || (hotLidRateSince != 0 && now - hotLidRateSince >= HOTLID_RATE_MS)) {
        hotLidRateSince = 0;
        resetWindowUntil = 0;
        enterRunOn(now, "WAKE_HOT_LID");
        return;
      }
    }
  }
}

// Cell-temperature step-up (lead 12.1 item 5). The flag follows the cell
// temperature with hysteresis in every state, so a lid switched on with a cell
// that is still warm starts at the stepped-up speed straight away (the ring
// never shows MEDIUM and then jumps). It acts on the fan only through
// computeRunSpeed(). With the cell sensor invalid the rule does not act: the
// flag drops at once and the existing cell-sensor fault (fan at MEDIUM) takes
// over. A reset clears the flag; it is re-learnt from the cell within 10 s.
static void cellStepUpTick(uint32_t now) {
  uint32_t t = now ? now : 1;              // 0 means "timer not running"
  if (!tCellValid) {
    cellHotSince = cellCoolSince = 0;
    if (cellStepUp) { cellStepUp = 0; addEvent("CELL_STEPUP_OFF"); }
    return;
  }
  if (!cellStepUp) {
    cellCoolSince = 0;
    if (tCell > T_CELL_STEPUP_ON_C) {
      if (cellHotSince == 0) cellHotSince = t;
      else if (now - cellHotSince >= CELL_STEPUP_DELAY_MS) {
        cellStepUp = 1; cellStepUpSince = t; cellHotSince = 0; addEvent("CELL_STEPUP_ON");
      }
    } else cellHotSince = 0;
  } else {
    cellHotSince = 0;
    if (tCell < T_CELL_STEPUP_OFF_C) {
      if (cellCoolSince == 0) cellCoolSince = t;
      else if (now - cellCoolSince >= CELL_STEPUP_CLEAR_MS && now - cellStepUpSince >= CELL_STEPUP_DWELL_MS) {
        cellStepUp = 0; cellCoolSince = 0; addEvent("CELL_STEPUP_OFF");
      }
    } else cellCoolSince = 0;
  }
}

// Over-temperature step-ups and run-on timing.
static void autoTick(uint32_t now) {
  cellStepUpTick(now);

  // step-up: one speed above the user's choice while the exhaust stays hot
  if (fanRunningState() && tExhValid) {
    if (stepUp == 0) {
      if (tExh > T_STEPUP_ON_C) {
        if (stepUpHotSince == 0) stepUpHotSince = now;
        else if (now - stepUpHotSince >= STEPUP_DELAY_MS) { stepUp = STEPUP_STEPS; stepUpSince = now; addEvent("STEPUP_ON"); }
      } else stepUpHotSince = 0;
    } else if (tExh < T_STEPUP_OFF_C && now - stepUpSince >= STEPUP_DWELL_MS) {
      stepUp = 0; stepUpHotSince = 0; addEvent("STEPUP_OFF");
    }
  } else if (!fanRunningState()) {
    stepUp = 0; stepUpHotSince = 0;
  }

  // run-on exit rules
  if (state == ST_RUN_ON) {
    uint32_t ran = now - runOnStart;
    bool cellHold = (CELL_TYPE == CELL_30Q) && tCellValid && tCell >= T_CELL_HOLD_C - 2.0f;
    bool cool = tExhValid && tExh < T_RUNON_EXIT_C;
    uint32_t cap = (tExhValid && tExh >= T_RUNON_HOT_C) ? RUNON_MAX_HOT_MS : RUNON_MAX_MS;
    if (!cellHold && cool && ran >= RUNON_MIN_MS) {
      enterOff(now, "RUN_ON_DONE");
    } else if (!cellHold && ran >= cap) {
      if (hotLidWake && tExhValid && tExh >= T_HOTLID_WAKE_C) { runOnStart = now; addEvent("RUN_ON_EXTEND_HOT"); }
      else enterOff(now, "RUN_ON_TIMEOUT");
    }
  }

  // bench sweep: 20 % to 100 % in 10 % steps, 20 s each (serial command 's')
  if (state == ST_TEST && sweepActive) {
    uint32_t step = (now - sweepStart) / 20000UL;
    if (step > 8) enterOff(now, "SWEEP_DONE");
    else testDuty = 20.0f + 10.0f * (float)step;
  }
}

static int8_t computeRunSpeed() {
  int8_t s = -1;
  switch (state) {
    case ST_LOW:    s = 0; break;
    case ST_MEDIUM: s = 1; break;
    case ST_HIGH:   s = 2; break;
    case ST_RUN_ON: s = 0; break;
    // Sensor faults: exhaust NTC -> HIGH (lead 9.4); cell NTC -> MEDIUM.
    // Battery derating still applies (below).
    case ST_FAULT:  s = faultFanAllowed ? (fault == F_NTC_EXH ? 2 : 1) : -1; break;
    default:        s = -1; break;                 // OFF, TEST (fixed bench duty)
  }
  if (s < 0) return -1;
  // Step-ups, in the user speeds and in run-on; not on a sensor fault (HIGH or
  // MEDIUM is fixed there). Cell (52 C): one speed, but never above MEDIUM
  // (lead 12.6 item 5). Exhaust (85 C): one speed on top, may reach HIGH.
  if (state != ST_FAULT) {
    if (cellStepUp && s < CELL_STEPUP_MAX_SPEED) s = (int8_t)(s + 1);
    s = (int8_t)(s + stepUp);
  }
  if (s > 2) s = 2;                                // HIGH stays HIGH
  if (s > capSpeed) s = capSpeed;                  // the voltage caps outrank every step-up
  return s;
}

// Charging (lead 9.5, 12.1 item 6). Cell outside 5-43 C on USB:
//  - with CE wired: charging is held off ("waiting to charge", one white
//    segment breathing slowly) and starts by itself once the cell is inside
//    7-41 C (2 K hysteresis). No red.
//  - without CE: the charger cannot be stopped by the firmware; the ring
//    shows one red segment blinking ("unplug the charger"), as in 0.3.
// Events: CHG_TEMP_WAIT (enter), CHG_TEMP_OK (leave, charging may start),
// CHG_WAIT_USB_OUT (left by unplugging). With CE also: CHG_FOLD_ON / CHG_FOLD_OFF
// (current fold-back above 38 C, below 36 C) and CHG_TIMEOUT.
static void chargeTick(uint32_t now) {
  if (!usbPresent) {
    if (chgTempInhibit) addEvent("CHG_WAIT_USB_OUT");
    if (chgFold) addEvent("CHG_FOLD_OFF");
    chargedLatched = false; fullSince = 0; chgTempInhibit = false;
    chgFold = false; chgTimeout = false; chgOnMs = 0;
    if (ceInhibit) { ceInhibit = false; if (USE_CE_PIN) digitalWrite(PIN_CHG_CE, LOW); }
    return;
  }
  bool tempOk;
  if (!tCellValid) tempOk = false;
  else if (chgTempInhibit) tempOk = (tCell >= T_CHG_MIN_C + T_CHG_HYST_C) && (tCell <= T_CHG_MAX_C - T_CHG_HYST_C);
  else tempOk = (tCell >= T_CHG_MIN_C) && (tCell <= T_CHG_MAX_C);
  if (tempOk == chgTempInhibit) addEvent(tempOk ? "CHG_TEMP_OK" : "CHG_TEMP_WAIT");
  chgTempInhibit = !tempOk;                        // ring: white breathing (CE) or red blink (no CE)

  if (USE_CE_PIN) {
    // Fold-back state follows the cell with hysteresis (unchanged while the sensor is invalid:
    // charging is held off then anyway).
    bool foldWant = !tCellValid ? chgFold : (chgFold ? !(tCell < T_CHG_FOLD_OFF_C) : (tCell > T_CHG_FOLD_ON_C));
    if (foldWant != chgFold) {
      chgFold = foldWant; chgFoldSince = now;
      addEvent(foldWant ? "CHG_FOLD_ON" : "CHG_FOLD_OFF");
    }
    if (!chargedLatched && !chgTempInhibit && vBat >= V_CHG_FULL) { chargedLatched = true; chargedShowUntil = now + CHARGED_SHOW_MS; addEvent("CHG_FULL"); }
    if (chargedLatched && vBat < V_CHG_RESUME) { chargedLatched = false; addEvent("CHG_RESUME"); }
    if (!ceInhibit && !chgTimeout) {                // charging enabled during the last tick
      chgOnMs += 100UL;
      if (chgOnMs >= CHG_ON_LIMIT_MS) { chgTimeout = true; addEvent("CHG_TIMEOUT"); }
    }
    bool foldOffPhase = chgFold && ((now - chgFoldSince) % CHG_FOLD_PERIOD_MS) >= CHG_FOLD_ON_MS;
    bool inh = chgTempInhibit || chargedLatched || foldOffPhase || chgTimeout;
    if (inh != ceInhibit) { ceInhibit = inh; digitalWrite(PIN_CHG_CE, inh ? HIGH : LOW); }
  } else {
    if (vBat >= V_CHARGED_DETECT) {
      if (fullSince == 0) fullSince = now;
      else if (!chargedLatched && now - fullSince >= CHARGED_DETECT_MS) { chargedLatched = true; chargedShowUntil = now + CHARGED_SHOW_MS; addEvent("CHG_FULL"); }
    } else fullSince = 0;
  }
}

static void filterTick(float dt) {
  if (!railOn || runSpeed < 0) { if (!(railOn && state == ST_TEST)) return; }
  float w = (state == ST_TEST) ? 1.0f : FILTER_WEIGHT[runSpeed];
  filterWh += w * dt / 3600.0f;
  filterDirty = true;
  filterRunMs += (uint32_t)(dt * 1000.0f + 0.5f);
  if (filterRunMs >= FILTER_SAVE_MS) filterSave();
}

static void controlTick(uint32_t now) {
  const float dt = 0.1f;
  readSensors(now);
  handleButton(now);
  protectionTick(now);
  autoTick(now);
  runSpeed = computeRunSpeed();
  fanUpdate(now, dt);
  chargeTick(now);
  filterTick(dt);
  if (!fanRunningState() && state != ST_FAULT) capSpeed = 2;
}

// =============================================================================
// 14. BUTTON (polled every 5 ms)
// =============================================================================
static void pollButton(uint32_t now) {
  if (now - btnLastPoll < 5UL) return;
  btnLastPoll = now;
  bool raw = (digitalRead(PIN_BUTTON) == LOW);
  if (raw != btnRaw) { btnRaw = raw; btnRawSince = now; }
  if (raw != btnStable && now - btnRawSince >= BTN_DEBOUNCE_MS) {
    btnStable = raw;
    if (btnStable) {
      btnDownAt = now; btnLongSent = false; btnResetSent = false;
      btnBeganInOff = (state == ST_OFF);
      btnBeganInWindow = btnBeganInOff && timerActive(resetWindowUntil, now);
    } else {
      if (btnArmed && !btnLongSent) evShort = true;
      btnArmed = true;                     // a press held through power-up is ignored
    }
  }
  if (btnStable && btnArmed) {
    uint32_t held = now - btnDownAt;
    if (!btnLongSent && held >= BTN_LONG_MS) { btnLongSent = true; evLong = true; }
    if (!btnResetSent && held >= BTN_RESET_MS && btnBeganInOff) { btnResetSent = true; evReset = true; }
  }
}

// =============================================================================
// 15. RING (50 Hz)
// =============================================================================
static uint8_t segFirst(uint8_t k) { return (uint8_t)(((uint16_t)k * NUM_PIXELS) / 3 + RING_ROTATE) % NUM_PIXELS; }
static uint8_t segLen() { return (uint8_t)(NUM_PIXELS / 3 - 1); }   // one dark pixel under each divider

static void tgtSet(uint8_t i, float r, float g, float b, float w) {
  pixTgt[i][0] = r; pixTgt[i][1] = g; pixTgt[i][2] = b; pixTgt[i][3] = w;
}
static void tgtWhite(uint8_t i, float lvl) {
  if (RING_IS_RGBW) tgtSet(i, 0, 0, 0, lvl); else tgtSet(i, lvl, lvl * 0.85f, lvl * 0.6f, 0);   // warm-ish white
}
static void tgtAmber(uint8_t i, float lvl) { tgtSet(i, lvl, lvl * 0.45f, 0, 0); }
static void tgtRed(uint8_t i, float lvl)   { tgtSet(i, lvl, lvl * 0.12f, 0, 0); }    // red-orange (K14)

static void segFill(uint8_t k, PixelFn fn, float lvl) {
  for (uint8_t j = 0; j < segLen(); j++) fn((uint8_t)((segFirst(k) + j) % NUM_PIXELS), lvl);
}
static void segmentsFill(uint8_t n, PixelFn fn, float lvl) {
  for (uint8_t k = 0; k < n && k < 3; k++) segFill(k, fn, lvl);
}
static void allPixels(PixelFn fn, float lvl) {
  for (uint8_t i = 0; i < NUM_PIXELS; i++) fn(i, lvl);
}

static void renderRing(uint32_t now) {
  const float L = (float)RING_LEVEL;
  for (uint8_t i = 0; i < NUM_PIXELS; i++) tgtSet(i, 0, 0, 0, 0);
  bool blink2Hz = ((now / 250UL) & 1UL) == 0;
  bool blink1Hz = ((now / 500UL) & 1UL) == 0;
  bool fast = false;                                     // crisp edges for blinks
  uint8_t nSeg = (uint8_t)(runSpeed >= 0 ? runSpeed + 1 : 0);

  if (state == ST_FAULT) {
    fast = true;
    if (faultFanAllowed) {                               // sensor fault, fan running: the running
      segmentsFill(nSeg, blink1Hz ? tgtRed : tgtWhite, L);   // segments alternate red / white, 1 Hz
    } else if (fault == F_NTC_EXH) {
      // exhaust sensor fault with the fan switched off: dark, like OFF (spec 5.3.4);
      // a press starts the fan at HIGH with the red blink. A refused press shows why.
      if (timerActive(refuseUntil, now)) { if (blink2Hz) allPixels(tgtRed, L); }
      else if (timerActive(noCartShowUntil, now)) { if (blink1Hz) segFill(0, tgtAmber, L); }
      else if (timerActive(lowBattShowUntil, now)) { if (blink1Hz) segFill(0, tgtRed, L); }
    } else if (fault == F_NO_CART) {
      if (blink1Hz) segFill(0, tgtAmber, L);             // no cartridge: one amber segment blinks
    } else {
      if (blink2Hz) allPixels(tgtRed, L);                // fire or other fault: whole ring red, 2 Hz
    }
  } else if (timerActive(fireWarnUntil, now)) {
    if (blink2Hz) allPixels(tgtRed, L);                  // log-only fire detection (gas test A3)
    fast = true;
  } else if (timerActive(confirmUntil, now)) {
    if (blink1Hz) allPixels(tgtWhite, L);                // filter reset confirmed: 3 white pulses
    fast = true;
  } else if (state == ST_OFF && timerActive(resetWindowUntil, now)) {
    uint32_t t = now - resetSweepStart;
    if (t < RESET_SWEEP_MS) {                            // cartridge detected: one white sweep,
      tgtWhite((uint8_t)((t * NUM_PIXELS / RESET_SWEEP_MS + RING_ROTATE) % NUM_PIXELS), L);
    } else {
      segFill(0, tgtAmber, L);                           // then one amber segment: reset window
    }
    fast = true;
  } else if (timerActive(amberUntil, now)) {
    if (blink1Hz) allPixels(tgtAmber, L);                // filter due: 3 amber pulses
    fast = true;
  } else if (timerActive(refuseUntil, now)) {
    if (blink2Hz) allPixels(tgtRed, L);                  // start refused: cell hot
    fast = true;
  } else if (timerActive(noCartShowUntil, now)) {
    if (blink1Hz) segFill(0, tgtAmber, L);               // start refused: no cartridge
    fast = true;
  } else if (timerActive(lowBattShowUntil, now)) {
    if (blink1Hz) segFill(0, tgtRed, L);                 // low battery, fan stopped: one segment red, 1 Hz
    fast = true;
  } else if (state == ST_LOW || state == ST_MEDIUM || state == ST_HIGH) {
    bool warn = (vBat < V_LOW_WARN) || (tCellValid && tCell >= T_CELL_WARN_C);
    uint32_t ph = (now - warnCycleStart) % WARN_PERIOD_MS;
    if (warn && ph < 2000UL) {                           // reminder: the lit segments blink red twice
      segmentsFill(nSeg, blink1Hz ? tgtRed : tgtWhite, L);   // every 10 s; the count still shows the speed
      fast = true;
    } else {
      segmentsFill(nSeg, tgtWhite, L);                   // the speed actually running
    }
  } else if (state == ST_RUN_ON) {
    float ph = (float)(now % 4000UL) / 4000.0f;          // 4 s breathing, 30-100 %
    float b = 0.65f - 0.35f * cosf(ph * 6.2831853f);
    segmentsFill(nSeg > 0 ? nSeg : 1, tgtWhite, L * b);
  } else if (state == ST_TEST) {
    allPixels(tgtWhite, L * 0.3f);
  } else if (state == ST_OFF && usbPresent) {
    if (timerActive(chargedShowUntil, now)) {
      allPixels(tgtWhite, L);                            // charged: full ring for 10 s (K14)
    } else if (chgTimeout) {
      // Charge-time limit (CE build): charging held off until the cable is pulled.
      // One red segment blinks: unplug and check the cell (A8).
      if (blink1Hz) segFill(0, tgtRed, L);
      fast = true;
    } else if (chgTempInhibit && USE_CE_PIN) {
      // Waiting to charge (lead 12.1 item 6): charging held off by CE until the
      // cell is inside the window, then it starts by itself. One white segment
      // breathing slowly (8 s, 15-100 %; run-on breathes faster and never shows
      // on USB). No red. Dark if the cell was already charged.
      if (!chargedLatched) {
        float ph = (float)(now % CHG_WAIT_BREATH_MS) / (float)CHG_WAIT_BREATH_MS;
        segFill(0, tgtWhite, L * (0.575f - 0.425f * cosf(ph * 6.2831853f)));
      }
    } else if (chgTempInhibit) {
      // No CE wire: the firmware cannot stop the charger. One red segment
      // blinks: unplug the charger (prototype exception, lead 12.1 item 6).
      if (blink1Hz) segFill(0, tgtRed, L);
      fast = true;
    } else if (!chargedLatched) {
      uint8_t head = (uint8_t)((now / 150UL) % NUM_PIXELS);   // moving segment = charging
      for (uint8_t j = 0; j < segLen(); j++) tgtWhite((uint8_t)((head + j) % NUM_PIXELS), L * 0.6f);
      fast = true;
    }
  } else if (state == ST_OFF && USE_HALL && !cartPresent) {
    if (blink1Hz) segFill(0, tgtAmber, L);               // no cartridge: one amber segment blinks
    fast = true;
  }

  float a = fast ? 0.5f : RING_SMOOTH;
  for (uint8_t i = 0; i < NUM_PIXELS; i++) {
    for (uint8_t c = 0; c < 4; c++) pixCur[i][c] += (pixTgt[i][c] - pixCur[i][c]) * a;
    uint8_t r = (uint8_t)(pixCur[i][0] + 0.5f), g = (uint8_t)(pixCur[i][1] + 0.5f);
    uint8_t b = (uint8_t)(pixCur[i][2] + 0.5f), w = (uint8_t)(pixCur[i][3] + 0.5f);
    if (RING_IS_RGBW) ring.setPixelColor(i, r, g, b, w); else ring.setPixelColor(i, r, g, b);
  }
  ring.show();
}

// =============================================================================
// 16. SERIAL: CSV LOG AND BENCH COMMANDS
// =============================================================================
static void printHeader() {
  Serial.println("t_s,state,user_spd,run_spd,stepup,cell_stepup,cap,rail,duty_pct,rpm,rpm_set,T_exh_C,dTdt_Kps,"
                 "T_cell_C,V_bat,V_bus,usb,ce_inhibit,chg_fold,charged,cart,hotlid_wake,filter_wh,filter_due,fault,events");
}

static void printConfig() {
  Serial.print("# PanHalo proto firmware "); Serial.println(FW_VERSION);
  Serial.print("# fan="); Serial.print(FAN.name);
  Serial.print(" cell="); Serial.print(CELL_TYPE == CELL_30Q ? "30Q" : "35E");
  Serial.print(" closed_loop="); Serial.print(CLOSED_LOOP_RPM ? 1 : 0);
  Serial.print(" hall="); Serial.print(USE_HALL ? 1 : 0);
  Serial.print(" ce="); Serial.print(USE_CE_PIN ? 1 : 0);
  Serial.print(" ring_px="); Serial.print((int)NUM_PIXELS);
  Serial.print(" hotlid_wake="); Serial.println(hotLidWake ? 1 : 0);
  Serial.print("# duty% L/M3.6/M4.0/H="); for (uint8_t i = 0; i < 4; i++) { Serial.print(FAN.dutyPct[i], 0); Serial.print(i < 3 ? "/" : ""); }
  Serial.print(" rpm_tgt="); for (uint8_t i = 0; i < 4; i++) { Serial.print(FAN.rpmTarget[i], 0); Serial.print(i < 3 ? "/" : ""); }
  Serial.print(" pwm_hz="); Serial.print(FAN.pwmHz); Serial.print(" pwm_top="); Serial.println(pwmTop);
  Serial.print("# medium set-point "); Serial.print(medLps, 2); Serial.print(" L/s (allowed ");
  Serial.print(MEDIUM_LPS_MIN, 2); Serial.print("-"); Serial.print(MEDIUM_LPS_MAX, 2);
  Serial.print("): duty "); Serial.print(speedDuty(1), 1); Serial.print(" %, rpm "); Serial.println(speedRpm(1), 0);
  Serial.print("# stepup "); Serial.print(T_STEPUP_ON_C, 0); Serial.print("C/"); Serial.print(STEPUP_DELAY_MS / 1000UL);
  Serial.print("s  fire "); Serial.print(T_FIRE_LEVEL_C, 0); Serial.print("C or "); Serial.print(FIRE_RATE_KPS, 1);
  Serial.print("K/s above "); Serial.print(T_FIRE_RATE_ARM_C, 0); Serial.print("C  cell stop "); Serial.print(T_CELL_STOP_C, 0);
  Serial.print("C  cell step-up "); Serial.print(T_CELL_STEPUP_ON_C, 0); Serial.print("/"); Serial.print(T_CELL_STEPUP_OFF_C, 0);
  Serial.print("C to "); Serial.print(SPEED_CHAR[CELL_STEPUP_MAX_SPEED]); Serial.print(" max");
  Serial.print("C  charge "); Serial.print(T_CHG_MIN_C, 0); Serial.print("-"); Serial.print(T_CHG_MAX_C, 0);
  Serial.print("C fold "); Serial.print(T_CHG_FOLD_ON_C, 0); Serial.print("/"); Serial.print(T_CHG_FOLD_OFF_C, 0);
  Serial.print("C  V cut "); Serial.print(V_CUT_USER, 2); Serial.print("/"); Serial.print(V_CUT_PROTECT, 2);
  Serial.print("  filter due "); Serial.print(FILTER_DUE_WH, 1); Serial.print(" wh, now "); Serial.println(filterWh, 2);
  Serial.println("# fire-stop thresholds are provisional: no gas cooking with the fire stop enabled until test A3 has set them (lead 9.4)");
  if (fireLogOnly) Serial.println("# WARNING: FIRE STOP LOG-ONLY (gas test A3). Dummy cell, second person, fire kit. Reset to end.");
}

static void printHelp() {
  Serial.println("# commands: ? help | c config | h header | g toggle hot-lid wake |");
  Serial.println("#           t<duty> bench test at fixed duty, e.g. t55 (t0 ends) | s duty sweep | x stop test |");
  Serial.println("#           m<L/s> medium set-point until reset, e.g. m3.80 (3.60-4.00) |");
  Serial.println("#           gasA3 fire stop log-only until reset (needs ALLOW_GAS_SURVEY_MODE)");
}

static void logF(float v, uint8_t dec) { Serial.print(','); if (!isnan(v)) Serial.print(v, dec); }

static void logLine(uint32_t now) {
  if (fireLogOnly) addEvent("FIRE_LOG_ONLY");      // the mode's name is on every line while it is on
  Serial.print((now - bootMs) / 1000UL);
  Serial.print(','); Serial.print(STATE_NAME[state]);
  Serial.print(','); Serial.print(SPEED_CHAR[userSpeed]);
  Serial.print(','); if (runSpeed >= 0) Serial.print(SPEED_CHAR[runSpeed]); else Serial.print('-');
  Serial.print(','); Serial.print(stepUp);
  Serial.print(','); Serial.print(cellStepUp);
  Serial.print(','); Serial.print(SPEED_CHAR[capSpeed]);
  Serial.print(','); Serial.print(railOn ? 1 : 0);
  logF(dutyPct, 1);
  logF(rpm, 0);
  logF(rpmSet, 0);
  logF(tExhValid ? tExh : NAN, 1);
  logF(dTdt, 2);
  logF(tCellValid ? tCell : NAN, 1);
  logF(vBat, 3);
  logF(vBus, 2);
  Serial.print(','); Serial.print(usbPresent ? 1 : 0);
  Serial.print(','); Serial.print(ceInhibit ? 1 : 0);
  Serial.print(','); Serial.print(chgFold ? 1 : 0);
  Serial.print(','); Serial.print(chargedLatched ? 1 : 0);
  Serial.print(','); Serial.print(cartPresent ? 1 : 0);
  Serial.print(','); Serial.print(hotLidWake ? 1 : 0);
  logF(filterWh, 3);
  Serial.print(','); Serial.print(filterDue() ? 1 : 0);
  Serial.print(','); Serial.print(FAULT_NAME[fault]);
  Serial.print(','); Serial.println(evBuf);
  evBuf[0] = 0;
}

static void enterTest(uint32_t now, float duty, bool sweep) {
  if (state == ST_FAULT) { Serial.println("# test refused: clear the fault first"); return; }
  if (!canStart(now, true)) { Serial.println("# test refused: USB, no cartridge, cell hot or low battery"); return; }
  setState(ST_TEST, now);
  resetWindowUntil = 0;
  sweepActive = sweep;
  sweepStart = now;
  testDuty = sweep ? 20.0f : clampf(duty, 0.0f, 100.0f);
  addEvent(sweep ? "TEST_SWEEP" : "TEST_DUTY");
}

static void runCommand(const char* s, uint32_t now) {
  // Whole-word commands first.
  if (strcmp(s, "gasA3") == 0) {
    if (!ALLOW_GAS_SURVEY_MODE) { Serial.println("# refused: gas test A3 only; set ALLOW_GAS_SURVEY_MODE = true and upload"); return; }
    fireLogOnly = true;
    addEvent("FIRE_LOG_ONLY_ON");
    Serial.println("# WARNING: fire stop is LOG-ONLY until the next reset (gas test A3, lead 9.4).");
    Serial.println("#          Dummy cell, second person at the hob, fire kit. TH1 (170 C) is the only fire cut.");
    return;
  }
  char c = s[0];
  bool bare = (s[1] == 0);
  switch (c) {
    case '?': if (bare) printHelp(); else Serial.println("# unknown command; ? for help"); break;
    case 'c': if (bare) printConfig(); else Serial.println("# unknown command; ? for help"); break;
    case 'h': if (bare) printHeader(); else Serial.println("# unknown command; ? for help"); break;
    case 'g':
      if (!bare) { Serial.println("# unknown command; ? for help"); break; }
      hotLidWake = !hotLidWake; addEvent(hotLidWake ? "HOTLID_WAKE_ON" : "HOTLID_WAKE_OFF"); break;
    case 't': {
      float d = (float)atof(s + 1);
      if (d <= 0.0f) { if (state == ST_TEST) enterOff(now, "TEST_END"); }
      else if (state == ST_TEST && !sweepActive) { testDuty = clampf(d, 0.0f, 100.0f); addEvent("TEST_DUTY"); }
      else enterTest(now, d, false);
      break;
    }
    case 'm': {
      float q = (float)atof(s + 1);
      if (q < MEDIUM_LPS_MIN - 0.0005f || q > MEDIUM_LPS_MAX + 0.0005f) {
        Serial.println("# refused: medium set-point must be 3.60 to 4.00 L/s (lead 9.3)");
        break;
      }
      medLps = q;
      addEvent("MEDIUM_SETPOINT");
      Serial.print("# medium set-point "); Serial.print(medLps, 2); Serial.print(" L/s until reset: duty ");
      Serial.print(speedDuty(1), 1); Serial.print(" %, rpm "); Serial.println(speedRpm(1), 0);
      break;
    }
    case 's': if (bare) enterTest(now, 0.0f, true); else Serial.println("# unknown command; ? for help"); break;
    case 'x': if (bare && state == ST_TEST) enterOff(now, "TEST_END"); break;
    default: Serial.println("# unknown command; ? for help"); break;
  }
}

static void pollSerial(uint32_t now) {
  while (Serial.available() > 0) {
    int c = Serial.read();
    if (c < 0) break;
    if (c == '\n' || c == '\r') {
      if (cmdLen > 0) { cmdBuf[cmdLen] = 0; runCommand(cmdBuf, now); cmdLen = 0; }
    } else if (cmdLen < sizeof(cmdBuf) - 1) {
      cmdBuf[cmdLen++] = (char)c;
    }
  }
}

// =============================================================================
// 17. SETUP AND LOOP
// =============================================================================
void setup() {
  // Fan off first (R2, the 4.7 k pull-down on the boost EN, already holds it off).
  pinMode(PIN_FAN_EN, OUTPUT);
  digitalWrite(PIN_FAN_EN, LOW);
  railOn = false;
  if (USE_CE_PIN) {
    pinMode(PIN_CHG_CE, OUTPUT);
    digitalWrite(PIN_CHG_CE, LOW);              // LOW = charging allowed
  }
  pwmBegin();                                   // 0 % to the fan; no ESC pulses
  pinMode(PIN_BUTTON, INPUT_PULLUP);
  pinMode(PIN_HALL, INPUT);                     // external 10 k pull-up on the Hall node
  pinMode(PIN_TACH, INPUT);                     // external 10 k pull-up on the tach node
  analogReadResolution(12);

  evBuf[0] = 0;
  shExh  = shFromPoints(NTC_EXH_CAL);
  shCell = shFromPoints(NTC_CELL_CAL);
  for (uint8_t i = 0; i < NUM_PIXELS; i++) for (uint8_t c = 0; c < 4; c++) { pixCur[i][c] = 0; pixTgt[i][c] = 0; }

  ring.begin();
  ring.clear();
  ring.show();

  EEPROM.begin(256);
  filterLoad();
  lowBattLockout = lockoutLoad();               // a spent reserve stays spent across a reset

  if (FAN.hasTach) attachInterrupt(digitalPinToInterrupt(PIN_TACH), tachIsr, FALLING);

  Serial.begin(115200);                         // USB serial; the program does not wait for it

  // A button held during power-up is ignored until it is released.
  btnArmed = (digitalRead(PIN_BUTTON) != LOW);
  btnRaw = btnStable = !btnArmed;

  bootMs = millis();
  lastTick = lastFrame = lastLog = lastTachSlot = warnCycleStart = stateSince = bootMs;
  addEvent("BOOT");
  if (lowBattLockout) addEvent("WAKE_LOCKOUT_RESTORED");
  // Safe defaults (also after a watchdog reset or brown-out): OFF, fan off,
  // MEDIUM set-point and hot-lid wake at their compiled defaults, fire stop
  // enabled (never log-only), derating cap cleared.
  // A fire stop that was latched before a reset or power cycle is restored.
  // The fan stays off until the exhaust reads below T_FIRE_CLEAR_C and the
  // button is pressed (A12.2).
  if (fireLatchLoad()) {
    state = ST_FAULT; fault = F_FIRE; faultFanAllowed = false; hotLidBlocked = true;
    addEvent("FIRE_LATCH_RESTORED");
  } else {
    // Power-up counts as "a cartridge may have been changed": open the reset
    // window if the switch-on is not held (a held cap is ignored anyway).
    openResetWindow(bootMs);
  }
  printConfig();
  printHelp();
  printHeader();

  rp2040.wdt_begin(4000);                      // reset if the loop stalls for 4 s
}

void loop() {
  uint32_t now = millis();
  rp2040.wdt_reset();
  pollButton(now);
  pollSerial(now);
  if (now - lastTachSlot >= 250UL) { lastTachSlot += 250UL; tachSlot(); }
  if (now - lastTick >= 100UL) {
    lastTick += 100UL;
    if (now - lastTick > 1000UL) lastTick = now;   // catch up after a flash write
    controlTick(now);
  }
  if (now - lastFrame >= 20UL) { lastFrame = now; renderRing(now); }
  if (now - lastLog >= 1000UL) { lastLog += 1000UL; logLine(now); }
}

// =============================================================================
// REVISION NOTES
// -----------------------------------------------------------------------------
// 23 Nov 2026, version 0.2 (review): fire latch kept in flash across resets;
//   4-wire PWM held at 0 % while off; wake lockout after the run-on reserve;
//   fire stops logged with their cause; 35E stop 58 C.
// 23 Nov 2026, version 0.3 (spec D3; lead decisions 3, 9.3, 9.4, 9.5, 9.6, 9.7):
//   - Fire stop: level 150 C (was 140), rate trip 5 K/s armed only above 120 C
//     (was 100); a sensor lost while it last read above 120 C is still fire.
//     Provisional until the gas-stove test A3.
//   - Gas test A3: with ALLOW_GAS_SURVEY_MODE = true, the serial command
//     "gasA3" makes the fire stop log-only until the next reset (events
//     FIRE_* and FIRE_NOT_STOPPED_LOG_ONLY, red ring, FIRE_LOG_ONLY on every
//     log line). Every power-up starts with the fire stop on.
//   - Exhaust-sensor fault: the fan runs at HIGH (was MEDIUM), derated by the
//     battery like any speed; the running segments alternate red and white;
//     a short press does nothing; a 1 s hold switches the fan off; from off a
//     press runs it at HIGH again (refused without a working cell sensor);
//     sensor back plus a press clears it. USB or cartridge removal stops it
//     and it does not restart by itself.
//   - A press that clears any fault also starts the fan at MEDIUM (spec 5.3.4);
//     presses are ignored in a fault while USB power is present.
//   - Cell: 30Q discharge stop 65 C (was 70); CELL_55_ABORT_TEST event at
//     55 C (live-cell tests abort there); charge window 5-43 C now also shown
//     on the ring (one red segment) when CE is not wired.
//   - Medium set-point: MEDIUM_LPS_DEFAULT 3.65 L/s, allowed 3.60-4.00 L/s
//     (static check); fan profiles carry duty and rpm at LOW, MEDIUM 3.6,
//     MEDIUM 4.0 and HIGH, and MEDIUM interpolates; serial m<L/s> changes it
//     until reset. 7530 starting duties raised for the D3 stack (77 / 92 /
//     100 / 100 %); Nidec and new rpm targets from spec D3 5.1.
//   - New fan profile FAN_OUTRUNNER_ESC for the Rev B printed wheel: 50 Hz
//     servo pulses (1000-2000 us) on J9, no pulses while the rail is off,
//     1000 us for 3 s after the rail comes on so the ESC arms.
//   - Ring: 24 pixels by default, 7 lit + 1 dark (divider) per segment;
//     brightness cap about 10 % (RING_LEVEL 26); low-battery and warm-cell
//     reminders blink the lit segments red so the count stays; no cartridge
//     is one amber segment (was whole ring red); new-cartridge reset window
//     (white sweep, one amber segment for 10 s) after a cartridge is fitted
//     or at power-up: a 5 s hold resets the counter only if it starts inside
//     the window, so a lid resting on its cap cannot reset it.
//   - Desk-check fixes: derating applies to a sensor-fault fan; the
//     low-battery wake lockout is kept in flash; 'g' toggles only as a bare
//     command (so "gasA3" cannot toggle the hot-lid wake).
//   - Desktop harness (firmware/host_test/run.sh): 52 scenario runs, 261
//     checks, all passing, plus mutation checks (docs/electronics.md A12.6).
// 23 Nov 2026, version 0.4 (lead decisions 12.1 items 5 and 6; pins unchanged):
//   - Cell-temperature step-up (provisional): cell sensor above 52 C for 10 s
//     -> one speed up (LOW -> MEDIUM, MEDIUM -> HIGH, HIGH stays HIGH) [amended below: capped at MEDIUM]; back
//     when below 48 C for 10 s and at least 60 s after it began. Adds to the
//     exhaust step-up (each one step, capped at HIGH); the 3.50 / 3.30 V
//     derating caps still win. Acts in LOW / MEDIUM / HIGH and in run-on; not
//     in a fault state (sensor-fault speeds are fixed) or in TEST. Does not
//     act while the cell sensor is invalid (flag dropped; the NTC_CELL fault
//     behaviour stands). The flag follows the cell in every state, so a start
//     with a warm cell runs the stepped-up speed from the first second; it
//     never starts the fan by itself and does not extend run-on. Cleared by a
//     reset and re-learnt within 10 s. Events CELL_STEPUP_ON / CELL_STEPUP_OFF;
//     new CSV column cell_stepup after stepup. The 55 C event, the 58 / 65 C
//     stops, the 60 C 30Q hold and all fault paths are unchanged.
//   - Waiting to charge (USE_CE_PIN true): on USB with the cell outside 5-43 C
//     charging is held off and the ring shows one white segment breathing over
//     8 s; charging starts by itself inside 7-41 C. No red. Without CE the 0.3
//     red single segment ("unplug") stays for that build only. Events
//     CHG_TEMP_WAIT, CHG_TEMP_OK and the new CHG_WAIT_USB_OUT.
//   - Charge-current fold-back (lead 12.1 item 5 as revised the same day; CE
//     build only): above 38 C (back below 36 C) charging is enabled for 30 s
//     of every 60 s, halving the average current of the fixed-current
//     prototype charger. Events CHG_FOLD_ON / CHG_FOLD_OFF, CSV column
//     chg_fold after ce_inhibit. Because each CE toggle restarts the charger's
//     own safety timer, a firmware limit holds charging off after 8 h of
//     enabled charging on one cable (CHG_TIMEOUT, one red segment blinks
//     until unplugged). Without CE neither rule can act.
//   - Medium set-point default 4.00 L/s (lead 12.4; was 3.65 L/s). On the
//     7530 profile MEDIUM and HIGH then both run 100 % duty.
//   - T_CELL_WARN_C and T_CELL_STOP_C are constexpr so a static_assert keeps
//     48 < 52 < 55 < stop.
//   - Desktop harness: 76 scenario runs, 429 checks, all passing; 30 scripted
//     mutation checks of the new rules, all caught (run.sh).
// 23 Nov 2026, version 0.4 amended (lead 12.6 item 5; still not flashed or released):
//   - The cell step-up is capped at MEDIUM (CELL_STEPUP_MAX_SPEED = 1): above
//     52 C a fan that would run LOW (user LOW or run-on) runs MEDIUM; MEDIUM and
//     HIGH are unchanged. Release below 48 C, timing (10 s / 10 s / 60 s) and
//     events unchanged. The exhaust step-up (85 C) still adds one speed on top
//     and may reach HIGH (LOW with both = HIGH); the 3.50 / 3.30 V caps outrank
//     both; the 65 C stop is unchanged. Reason: with the heat from the drum top
//     included (electronics.md revision 4, B7) a MEDIUM-to-HIGH step does not
//     reliably cool the cell.
//   - Desktop harness re-run: 77 scenario runs, 441 checks, all passing; 31
//     scripted mutation checks, all caught (new: cap removed, cap constant 2;
//     the "step-up on a sensor-fault fan" mutant was dropped as equivalent).
// =============================================================================
