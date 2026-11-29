// Desktop test harness for firmware/panhalo_proto/panhalo_proto.ino (version 0.4: spec D3 rulings,
// lead decisions 12.1 items 5 and 6 - cell-temperature step-up and "waiting to charge").
// Not part of the sketch. Run ./run.sh from any folder; it builds with g++ against the stand-in
// headers in mock/ and prints one line per scenario. See docs/electronics.md A12.6.
#include "Arduino.h"
#include "Adafruit_NeoPixel.h"
#include "EEPROM.h"
namespace sim {
  uint32_t now_ms = 1000; uint64_t now_us = 1000000ULL;
  int pinLevel[32]; int pinMode_[32]; int adc[32];
  void (*isr)() = nullptr;
  std::string out; std::deque<int> in; bool echo = false;
  uint8_t px[64][4]; int shows = 0;
  uint8_t eeprom[4096]; int commits = 0;
  uint32_t pwmWrap = 0, pwmLevel = 0; float pwmDiv = 1; bool pwmOn = false;
}
SerialMock Serial; Rp2040Mock rp2040; EEPROMClass EEPROM;
#include SKETCH

// ---------------- world model
static double Texh = 25, Tcell = 25, Vbat = 3.90, Vbus = 0.0;
static bool hall = true, btn = false, stalled = false;
static int exhMode = 0, cellMode = 0;   // 0 normal, 1 open, 2 short
static double tachAcc = 0;
static int fails = 0, checks = 0;
static std::string csvHeader;            // captured at boot (clearLog() empties sim::out)
static double Rntc(double t) { return 10000.0 * exp(3950.0 * (1.0 / (t + 273.15) - 1.0 / 298.15)); }
static int ntcAdc(double t, double rp, int mode) {
  if (mode == 1) return 4095;
  if (mode == 2) return 0;
  double r = Rntc(t); return (int)lround(r / (r + rp) * 4095.0);
}
static bool servoPulsing() { return FAN.servo && sim::pwmLevel > 0; }
static double servoUs() { return (double)sim::pwmLevel / (double)(sim::pwmWrap + 1) * 1.0e6 / (double)FAN.pwmHz; }
static double fanDutySeen() {               // what the fan sees
  if (!FAN.hasPwm) return sim::pinLevel[PIN_FAN_PWM] ? 100.0 : 0.0;
  if (FAN.servo) return servoPulsing() ? (servoUs() - 1000.0) / 10.0 : 0.0;
  double d = (double)sim::pwmLevel / (double)(sim::pwmWrap + 1);
  if (FAN.pwmInverted) d = 1.0 - d;
  return d * 100.0;
}
static bool railPhysical() { return sim::pinLevel[PIN_FAN_EN] == HIGH && hall && Vbus < 4.0; }
static double fanRpmModel() {
  if (!railPhysical() || stalled) return 0;
  double d = fanDutySeen();
  if (FAN_TYPE == FAN_NIDEC_24H) return d * 80.0;
  if (FAN_TYPE == FAN_OUTRUNNER_ESC) return d * 100.0;
  return d * 50.0;                           // 7530: 5000 rpm at 100 %
}
static void stepWorld() {
  sim::adc[PIN_NTC_EXH] = ntcAdc(Texh, 2200.0, exhMode);
  sim::adc[PIN_NTC_CELL] = ntcAdc(Tcell, 10000.0, cellMode);
  sim::adc[PIN_VBAT] = (int)lround(Vbat / 2.0 / 3.3 * 4095.0);
  double vb = Vbus * 33.0 / 133.0; if (vb > 3.3) vb = 3.3;
  sim::adc[PIN_VBUS] = (int)lround(vb / 3.3 * 4095.0);
  sim::pinLevel[PIN_HALL] = hall ? LOW : HIGH;
  sim::pinLevel[PIN_BUTTON] = btn ? LOW : HIGH;
}
static void run(uint32_t ms) {
  for (uint32_t i = 0; i < ms; i++) {
    stepWorld();
    if (FAN.hasTach && sim::isr) {
      tachAcc += fanRpmModel() / 60.0 * FAN.tachPpr / 1000.0;
      int n = (int)tachAcc; tachAcc -= n;
      for (int k = 0; k < n; k++) { sim::now_us = (uint64_t)sim::now_ms * 1000ULL + (uint64_t)(k * 1000 / n); sim::isr(); }
    }
    sim::now_ms++; sim::now_us = (uint64_t)sim::now_ms * 1000ULL;
    loop();
  }
}
static void press(uint32_t ms) { btn = true; run(ms); btn = false; run(300); }
static void send(const char* s) { while (*s) sim::in.push_back(*s++); sim::in.push_back('\n'); }
static void expect(bool c, const char* what) {
  checks++;
  if (!c) { fails++; printf("  FAIL: %s  [state=%s fault=%s run=%d duty=%.1f rail=%d Texh=%.1f fanAllowed=%d]\n", what,
                       STATE_NAME[state], FAULT_NAME[fault], runSpeed, dutyPct, railOn, tExh, faultFanAllowed); }
}
// ring classification (RING_LEVEL is about 26: thresholds at 5)
static bool pxWhite(int i) {
  if (RING_IS_RGBW) return sim::px[i][3] > 5;
  return sim::px[i][0] > 5 && sim::px[i][2] > 5;
}
static bool pxRed(int i)   { return sim::px[i][0] > 5 && sim::px[i][1] < sim::px[i][0] * 0.3 && sim::px[i][2] < 3 && sim::px[i][3] < 3; }
static bool pxAmber(int i) { return sim::px[i][0] > 5 && sim::px[i][1] >= sim::px[i][0] * 0.3 && sim::px[i][1] <= sim::px[i][0] * 0.6 && sim::px[i][2] < 3 && sim::px[i][3] < 3; }
static int countPx(bool (*f)(int)) { int n = 0; for (int i = 0; i < NUM_PIXELS; i++) if (f(i)) n++; return n; }
static int litWhite() { return countPx(pxWhite); }
static int litRed() { return countPx(pxRed); }
static int litAmber() { return countPx(pxAmber); }
static int litAny() { int n = 0; for (int i = 0; i < NUM_PIXELS; i++) if (sim::px[i][0] > 5 || sim::px[i][1] > 5 || sim::px[i][2] > 5 || sim::px[i][3] > 5) n++; return n; }
static int maxOver(uint32_t ms, int (*f)()) { int m = 0; for (uint32_t t = 0; t < ms; t += 10) { run(10); int v = f(); if (v > m) m = v; } return m; }
static bool hasEvent(const char* e) { return sim::out.find(e) != std::string::npos || strstr(evBuf, e) != nullptr; }
static void clearLog() { sim::out.clear(); evBuf[0] = 0; }
static void boot() {
  for (int i = 0; i < 32; i++) sim::pinLevel[i] = HIGH;
  stepWorld(); setup();
  size_t h = sim::out.rfind("t_s,state"); if (h != std::string::npos) csvHeader = sim::out.substr(h, sim::out.find('\n', h) - h);
  run(500);
}
// Temperature the firmware reads for a fixed test-plug resistor (10 k B3950), as in e1_rev3_calcs.py.
static double tPlug(double r) { return 1.0 / (1.0 / 298.15 + log(r / 10000.0) / 3950.0) - 273.15; }
// Value of a named CSV column in the last data line logged so far ("" if none).
static std::string csvLast(const char* col) {
  const std::string& o = sim::out;
  const std::string& hdr = csvHeader; if (hdr.empty()) return "";
  int idx = -1, k = 0; size_t a = 0;
  while (true) { size_t e = hdr.find(',', a); std::string f = hdr.substr(a, e == std::string::npos ? std::string::npos : e - a);
    if (f == col) { idx = k; break; } if (e == std::string::npos) break; a = e + 1; k++; }
  if (idx < 0) return "";
  size_t end = o.size(); if (end > 0 && o[end - 1] == '\n') end--;
  size_t st = o.rfind('\n', end - 1); st = (st == std::string::npos) ? 0 : st + 1;
  std::string ln = o.substr(st, end - st);
  if (ln.empty() || ln[0] == '#' || ln.compare(0, 3, "t_s") == 0) return "";
  a = 0; for (int i = 0; i < idx; i++) { a = ln.find(',', a); if (a == std::string::npos) return ""; a++; }
  size_t e = ln.find(',', a); return ln.substr(a, e == std::string::npos ? std::string::npos : e - a);
}
static int countEvent(const char* e) { int n = 0; size_t p = 0; std::string all = sim::out + evBuf;
  while ((p = all.find(e, p)) != std::string::npos) { n++; p += strlen(e); } return n; }
static bool whiteOnlyInSeg0() { for (int i = 0; i < NUM_PIXELS; i++) { bool in0 = false;
    for (int j = 0; j < segLen(); j++) if ((segFirst(0) + j) % NUM_PIXELS == i) in0 = true;
    if (!in0 && pxWhite(i)) return false; } return true; }
static void rampExh(double to, double kps) { double step = kps * 0.1; while ((step > 0 && Texh < to) || (step < 0 && Texh > to)) { Texh += step; run(100); if (state == ST_FAULT && fault == F_FIRE) break; } }

int main(int argc, char** argv) {
  int sc = argc > 1 ? atoi(argv[1]) : 0;
  if (sc == 16) btn = true;
  if (sc == 51) { FILE* f = fopen("eeprom.bin", "rb"); if (f) { size_t n = fread(sim::eeprom, 1, sizeof sim::eeprom, f); (void)n; fclose(f); } Texh = 110; }
  if (sc == 70) { FILE* f = fopen("eeprom_lock.bin", "rb"); if (f) { size_t n = fread(sim::eeprom, 1, sizeof sim::eeprom, f); (void)n; fclose(f); } Texh = 60; Vbat = 3.20; }
  if (sc == 80) Tcell = 50.0;    // reset with a cell inside the 48-52 C band
  const double T_UP = tPlug(3160), T_DOWN = tPlug(4120);   // 53.4 C and 46.4 C test plugs (A9 stage 8)
  boot();
  if (sc == 51) { run(3000); printf("  info: after reset at 110 C: state=%s fault=%s rail=%d\n", STATE_NAME[state], FAULT_NAME[fault], railOn); expect(state == ST_FAULT && fault == F_FIRE && !railOn, "fire latch survives a reset"); }
  const float dMed = speedDuty(1);
  switch (sc) {
  case 1: { // button cycle and ring
    expect(state == ST_OFF, "boots OFF");
    expect(!railOn, "rail off at boot");
    expect(sim::pinLevel[PIN_FAN_EN] == LOW, "EN pin low at boot (fan rail off)");
    press(200); expect(state == ST_MEDIUM && runSpeed == 1, "first press -> MEDIUM");
    run(8000); expect(fabs(dutyPct - dMed) < 0.6, "duty settles at the MEDIUM set-point duty");
    expect(fabs(fanDutySeen() - dMed) < 0.6, "PWM pin level matches (inverted through Q3)");
    expect(fabs(rpm - dMed * 50.0) < 300, "rpm measured from tach");
    run(1000); expect(litWhite() == 2 * segLen(), "ring: 2 segments at MEDIUM");
    press(200); expect(state == ST_HIGH, "press -> HIGH"); run(1500); expect(litWhite() == 3 * segLen(), "ring: 3 segments at HIGH");
    press(200); expect(state == ST_LOW, "press -> LOW"); run(1500); expect(litWhite() == segLen(), "ring: 1 segment at LOW");
    press(200); expect(state == ST_MEDIUM, "press -> MEDIUM");
    press(1200); expect(state == ST_OFF, "hold 1 s (cool lid) -> OFF"); run(200); expect(!railOn, "rail off after OFF");
    run(1500); expect(litAny() == 0, "ring dark when OFF");
    press(900); expect(state == ST_MEDIUM, "0.9 s press = short press");
    break; }
  case 2: { // step-up at 85 C (lead 9.4)
    press(200); run(3000);
    Texh = 90; run(55000); expect(stepUp == 0, "no step-up before 60 s");
    run(7000); expect(stepUp == 1 && runSpeed == 2, "step-up MEDIUM -> HIGH after 60 s above 85 C");
    run(1500); expect(litWhite() == 3 * segLen(), "ring shows the speed actually running");
    Texh = 83; run(40000); expect(stepUp == 1, "stays stepped up above 82 C");
    Texh = 80; run(3000); expect(stepUp == 0 && runSpeed == 1, "steps back below 82 C after dwell");
    press(200); press(200); expect(state == ST_LOW, "user at LOW");
    Texh = 90; run(62000); expect(runSpeed == 1, "LOW + step-up = MEDIUM (one step only)");
    break; }
  case 3: { // run-on
    press(200); run(2000); Texh = 60; run(3000);
    press(1200); expect(state == ST_RUN_ON && runSpeed == 0, "hold with hot lid -> RUN_ON at LOW");
    expect(railOn, "fan keeps running in RUN_ON");
    press(1500); expect(state == ST_RUN_ON, "hold ignored in RUN_ON");
    Texh = 40; run(20000); expect(state == ST_RUN_ON, "RUN_ON lasts at least 60 s");
    run(45000); expect(state == ST_OFF, "RUN_ON ends when exhaust < 45 C");
    press(200); Texh = 47; press(1200); expect(state == ST_RUN_ON, "run-on at 47 C");
    run(590000); expect(state == ST_RUN_ON, "still running at 9.8 min");
    run(15000); expect(state == ST_OFF && hasEvent("RUN_ON_TIMEOUT"), "10 min cap at 47 C");
    Texh = 55; run(2000); expect(state == ST_RUN_ON && hasEvent("WAKE_HOT_LID"), "hot-lid wake from OFF at 55 C");
    run(25 * 60000); expect(state == ST_RUN_ON && hasEvent("RUN_ON_EXTEND_HOT"), "guardian keeps running while >= 50 C");
    press(200); expect(state == ST_MEDIUM, "press in RUN_ON -> MEDIUM");
    break; }
  case 4: { // fire by rate (armed above 120 C), latch, USB press, clear -> MEDIUM
    press(200); run(3000); Texh = 90; run(3000); clearLog();
    rampExh(200, 8.0);
    expect(state == ST_FAULT && fault == F_FIRE && hasEvent("FIRE_RATE"), "rate trip (8 K/s) -> FAULT FIRE, cause FIRE_RATE");
    printf("  info: rate trip with Texh(true) %.1f, measured %.1f\n", Texh, tExh);
    expect(tExh >= 120.0 && tExh < 140.0, "rate trip only above the 120 C arming point");
    run(300); expect(!railOn, "fan stopped on fire");
    expect(maxOver(1000, litRed) == NUM_PIXELS, "ring: whole ring red (blink)");
    Texh = 100; run(5000); press(200); expect(state == ST_FAULT && hasEvent("CLEAR_REFUSED"), "press refused while exhaust >= 60 C");
    Texh = 55; run(5000); Vbus = 5.0; run(500); clearLog(); press(200);
    expect(state == ST_FAULT && hasEvent("REFUSE_USB"), "press while charging does nothing (spec 5.3.4)");
    Vbus = 0; run(1000); press(200);
    expect(state == ST_MEDIUM && hasEvent("FAULT_CLEARED") && hasEvent("ON_MEDIUM") && !fireLatchLoad(), "press below 60 C clears the latch and starts MEDIUM");
    Vbus = 5.0; run(1000); expect(state == ST_OFF, "USB -> OFF"); Vbus = 0; run(3000);
    expect(state == ST_OFF, "no hot-lid self-restart after a fire until the exhaust is below 45 C");
    Texh = 40; run(3000); Texh = 55; run(3000); expect(state == ST_RUN_ON, "hot-lid wake re-armed after cooling below 45 C");
    break; }
  case 5: { // fire by level, slow ramp
    press(200); run(3000);
    rampExh(170, 1.0);
    expect(state == ST_FAULT && fault == F_FIRE && hasEvent("FIRE_LEVEL"), "level trip");
    printf("  info: level trip at Texh(true) %.1f, measured %.1f\n", Texh, tExh);
    expect(Texh >= 149.5 && Texh <= 151.5, "level trip near 150 C");
    break; }
  case 6: { // NTC lost while above 120 C -> fire; below 120 C -> sensor fault at HIGH
    press(200); run(3000); rampExh(125, 1.0); run(1000);
    expect(state != ST_FAULT, "125 C reached slowly: no trip");
    exhMode = 2; run(1000); expect(state == ST_FAULT && fault == F_FIRE && hasEvent("FIRE_SENSOR_LOST"), "exhaust NTC shorted while > 120 C -> FIRE_SENSOR_LOST");
    break; }
  case 61: { // NTC lost at 110 C (below the arm) -> sensor fault, HIGH
    press(200); run(3000); rampExh(110, 1.0); run(1000);
    exhMode = 2; run(1500);
    expect(state == ST_FAULT && fault == F_NTC_EXH && runSpeed == 2 && railOn, "shorted at 110 C: sensor fault, fan at HIGH (lead 9.4)");
    break; }
  case 7: { // exhaust NTC open: HIGH + red blink; hold = off; press from off = HIGH; clears when back
    press(200); run(3000); exhMode = 1; run(1500);
    expect(state == ST_FAULT && fault == F_NTC_EXH, "open exhaust NTC -> FAULT NTC_EXH");
    expect(runSpeed == 2 && railOn, "fan goes to HIGH on an exhaust-sensor fault (lead 9.4)");
    expect(maxOver(1200, litRed) == 3 * segLen() && maxOver(1200, litWhite) == 3 * segLen(), "ring: three segments alternate red / white");
    clearLog(); press(200); expect(state == ST_FAULT && runSpeed == 2 && hasEvent("SENSOR_FAULT_PRESS_IGNORED"), "short press: nothing, the fan stays at HIGH");
    press(1200); expect(!faultFanAllowed, "hold 1 s switches the fan off"); run(300); expect(!railOn, "rail off");
    expect(maxOver(1200, litAny) == 0, "ring dark with the fan switched off (like OFF)");
    press(200); expect(state == ST_FAULT && faultFanAllowed && runSpeed == 2, "press with the sensor still open: fan at HIGH again");
    press(1200); run(300); expect(!railOn, "off again");
    exhMode = 0; run(1000); clearLog(); press(200);
    expect(state == ST_MEDIUM && hasEvent("FAULT_CLEARED"), "sensor back + press: cleared, fan at MEDIUM");
    press(1200); expect(state == ST_OFF, "off");
    exhMode = 1; run(1500); expect(state == ST_FAULT && !faultFanAllowed && !railOn, "sensor open while OFF -> fault, fan stays off");
    press(200); expect(faultFanAllowed && runSpeed == 2 && railOn, "press from OFF with the sensor open: fan at HIGH with the red blink");
    break; }
  case 62: { // sensor-fault fan + USB / cartridge removal: stops, no self-restart
    press(200); run(3000); exhMode = 1; run(1500); expect(runSpeed == 2 && railOn, "sensor fault at HIGH");
    Vbus = 5.0; run(1000); expect(!faultFanAllowed && !railOn, "USB in: fan stops");
    Vbus = 0; run(3000); expect(!faultFanAllowed && !railOn, "USB out: the fan does not restart by itself");
    press(200); expect(faultFanAllowed && runSpeed == 2, "press: HIGH again");
    hall = false; run(1500); expect(!faultFanAllowed && !railPhysical() && hasEvent("CART_OUT_FAN_OFF"), "cartridge out: fan off");
    hall = true; run(3000); expect(!faultFanAllowed && !railOn, "cartridge back: no restart by itself");
    break; }
  case 63: { // sensor fault at HIGH is still derated by the battery
    press(200); run(3000); exhMode = 1; run(1500); expect(runSpeed == 2, "HIGH");
    Vbat = 3.45; run(6000); expect(runSpeed == 1 && hasEvent("DERATE_MEDIUM"), "below 3.5 V the sensor-fault HIGH is capped to MEDIUM");
    run(1500); expect(maxOver(1200, litRed) == 2 * segLen(), "ring shows the speed actually running (2 segments, red blink)");
    break; }
  case 64: { // both NTCs broken: no start at HIGH without a cell sensor
    exhMode = 1; cellMode = 1; run(2000);
    expect(state == ST_FAULT && fault == F_NTC_EXH, "both open: exhaust fault shown");
    press(200); expect(!faultFanAllowed && !railOn && hasEvent("REFUSE_NO_CELL_NTC"), "press refused without a cell sensor");
    break; }
  case 8: { // low battery
    press(200); run(3000); Vbat = 3.05; run(4000); expect(state == ST_MEDIUM, "low batt needs 5 s");
    run(3000); expect(state == ST_OFF && hasEvent("LOW_BATT_OFF"), "low battery stops user speeds");
    expect(maxOver(1200, litRed) == segLen(), "one segment blinks red after the cut");
    press(200); expect(state == ST_OFF && hasEvent("REFUSE_LOW_BATT"), "start refused on low battery");
    Vbat = 3.6; run(3000); press(200); expect(state == ST_MEDIUM, "starts again with a charged cell");
    Texh = 60; run(1000); Vbat = 3.05; run(7000); expect(state == ST_RUN_ON && hasEvent("LOW_BATT_RUN_ON"), "hot lid: low battery -> RUN_ON (reserve)");
    Vbat = 2.95; run(7000); expect(state == ST_OFF && hasEvent("LOW_BATT_PROTECT_OFF"), "below 3.0 V even run-on stops");
    break; }
  case 65: { // low-battery reminder: the lit segments blink red, the count is kept
    press(200); run(3000); Vbat = 3.40; run(1000);
    int r = maxOver(10000, litRed);
    expect(r == 2 * segLen(), "reminder: the two MEDIUM segments blink red (not one segment)");
    run(2500); { int w = maxOver(3000, litWhite); expect(w == 2 * segLen(), "between reminders: 2 white segments"); }
    break; }
  case 9: { // derating
    press(200); press(200); expect(state == ST_HIGH, "HIGH"); run(3000);
    Vbat = 3.45; run(6000); expect(runSpeed == 1 && hasEvent("DERATE_MEDIUM"), "below 3.5 V HIGH is capped to MEDIUM");
    Vbat = 3.47; run(1500); expect(maxOver(3000, litWhite) == 2 * segLen(), "ring shows the capped speed");
    Vbat = 3.25; run(6000); expect(runSpeed == 0, "below 3.3 V LOW only");
    Vbat = 3.8; run(6000); expect(runSpeed == 0, "cap does not bounce back while running");
    press(1200); expect(state == ST_OFF, "off"); press(200); press(200); expect(state == ST_HIGH && runSpeed == 2, "cap reset after OFF");
    break; }
  case 10: { // USB
    press(200); run(3000); Vbus = 5.0; run(500);
    expect(state == ST_OFF && hasEvent("STOP_USB"), "USB plugged -> fan stops"); expect(!railOn, "rail off on USB");
    press(200); expect(state == ST_OFF && hasEvent("REFUSE_USB"), "press ignored on USB");
    { int lit = maxOver(1000, litWhite); expect(lit > 0 && lit <= segLen() + 1, "moving segment while charging"); }
    Texh = 60; run(3000); expect(state == ST_OFF, "no hot-lid wake while USB present");
    Vbus = 0; Texh = 25; run(1000); press(200); expect(state == ST_MEDIUM, "starts after USB removed");
    break; }
  case 67: { // charge window 5-43 C (lead 9.5): ring red while outside, without CE too
    Vbus = 5.0; run(1500); expect(maxOver(1000, litWhite) > 0, "charging: moving segment");
    Tcell = 44; run(3000); expect(chgTempInhibit && hasEvent("CHG_TEMP_WAIT"), "cell 44 C: outside the window");
    expect(maxOver(1200, litRed) == segLen() && litWhite() == 0, "ring: one segment blinks red instead of the moving segment");
    Tcell = 40; run(3000); expect(!chgTempInhibit && maxOver(1000, litWhite) > 0, "back inside: moving segment");
    Tcell = 4; run(3000); expect(chgTempInhibit, "cell 4 C: outside the window");
    break; }
  case 11: { // cell hot (35E: 58 C) and the 55 C abort event
    press(200); run(3000); clearLog(); Tcell = 56; run(3000);
    expect(state == ST_MEDIUM && hasEvent("CELL_55_ABORT_TEST"), "55 C = warning + abort-test event only");
    size_t first = sim::out.find("CELL_55_ABORT_TEST"); run(5000);
    expect(sim::out.find("CELL_55_ABORT_TEST", first + 1) == std::string::npos, "abort event logged once");
    Tcell = 61; run(3000); expect(state == ST_FAULT && fault == F_CELL_HOT, "35E: stop at 58 C");
    run(300); expect(!railOn, "fan off");
    Tcell = 52; run(3000); press(200); expect(state == ST_FAULT, "not cleared above 50 C");
    Tcell = 45; run(5000); press(200); expect(state == ST_MEDIUM && hasEvent("FAULT_CLEARED"), "cleared below 50 C; the press starts MEDIUM");
    break; }
  case 12: { // Hall
    run(12000);                                       // let the power-up reset window close
    hall = false; run(1000); expect(maxOver(1200, litAmber) == segLen(), "no cartridge: one amber segment blinks");
    clearLog(); press(200); expect(state == ST_OFF && hasEvent("REFUSE_NO_CART"), "no cartridge -> start refused");
    hall = true; run(1000); expect(hasEvent("RESET_WINDOW"), "cartridge refitted: reset window opens");
    press(200); expect(state == ST_MEDIUM, "cartridge in -> start");
    run(2000); hall = false; run(1000); expect(state == ST_FAULT && fault == F_NO_CART, "cartridge removed while running -> fault");
    expect(!railPhysical(), "hardware gate has the rail off");
    expect(maxOver(1200, litAmber) == segLen() && litRed() == 0, "ring: one amber segment (not red)");
    hall = true; run(1000); expect(state == ST_OFF, "fault clears when the cartridge is back");
    break; }
  case 13: { // hot-lid wake toggle
    send("g"); run(100); expect(!hotLidWake, "'g' disables hot-lid wake");
    Texh = 55; run(5000); expect(state == ST_OFF, "no wake when disabled (test S2 mode)");
    send("g"); run(3000); expect(state == ST_RUN_ON, "wake when re-enabled");
    send("gx"); run(200); expect(hotLidWake, "'gx' is not 'g': no toggle");
    break; }
  case 14: { // filter counter, reset window, held cap
    run(12000);                                       // power-up window closes
    filterWh = 7.99f; press(200); run(60000); expect(filterDue(), "filter due after crossing 8 wh");
    press(1200); expect(state == ST_OFF, "off"); expect(sim::commits > 0, "counter saved to flash on OFF");
    expect(maxOver(1000, litAmber) == NUM_PIXELS, "amber pulses when filter due");
    run(4000); clearLog();
    press(5200); expect(filterWh > 7.9f && hasEvent("RESET_IGNORED"), "hold 5 s outside the window: no reset");
    hall = false; run(1500); hall = true; run(700);
    expect(hasEvent("RESET_WINDOW"), "refitted cartridge opens the window");
    run(1200); expect(litAmber() == segLen(), "window: one amber segment glows");
    press(5200); expect(filterWh == 0.0f && hasEvent("FILTER_RESET"), "hold 5 s inside the window resets the counter");
    filterWh = 3.0f; press(200); expect(state == ST_MEDIUM, "running");
    press(5500); expect(filterWh > 2.9f && state != ST_MEDIUM, "hold from running: off, no reset");
    run(3000); filterSave(); filterWh = 0; filterLoad(); expect(fabs(filterWh - 3.0f) < 0.01f, "counter reloads from flash");
    // a cap held down for 60 s (lid resting on its head) never starts the fan or resets the counter
    run(15000); clearLog(); press(60000);
    expect(state == ST_OFF && !railOn && fabs(filterWh - 3.0f) < 0.01f && !hasEvent("ON_MEDIUM"), "cap held 60 s: nothing happens");
    break; }
  case 15: { // stall
    press(200); run(5000); stalled = true; run(60000);
    expect(state == ST_FAULT && fault == F_STALL, "stall -> retries -> FAULT STALL");
    expect(hasEvent("STALL_RETRY"), "retries logged");
    stalled = false; press(200); expect(state == ST_MEDIUM && hasEvent("FAULT_CLEARED"), "press clears the stall fault and restarts MEDIUM");
    break; }
  case 16: { // button held at boot is ignored
    run(2000); expect(state == ST_OFF, "held at boot: nothing happens");
    btn = false; run(500); expect(state == ST_OFF, "release after boot does not start the fan");
    press(200); expect(state == ST_MEDIUM, "next press works");
    break; }
  case 17: { // serial bench test and sweep
    send("t55"); run(3000); expect(state == ST_TEST && fabs(fanDutySeen() - 55) < 0.6, "t55 -> TEST at 55 %");
    send("x"); run(200); expect(state == ST_OFF, "x ends test");
    send("s"); run(1000); expect(state == ST_TEST && fabs(testDuty - 20) < 0.1, "sweep starts at 20 %");
    run(41000); expect(fabs(testDuty - 40) < 0.1, "sweep at 40 % after 40 s");
    run(140000); expect(state == ST_OFF && hasEvent("SWEEP_DONE"), "sweep ends after 180 s");
    send("t70"); run(1000); rampExh(160, 1.0); expect(state == ST_FAULT && fault == F_FIRE, "fire stop also works in TEST");
    break; }
  case 18: { // NTC accuracy
    double pts[] = {0, 25, 60, 85, 100, 120, 150, 170};
    for (double t : pts) { Texh = t; Tcell = t < 100 ? t : 25; exhMode = 1; run(1200); exhMode = 0; run(3000);
      if (state == ST_FAULT) { /* jump trips are fine here */ }
      printf("  info: exhaust true %.0f measured %.2f | cell true %.0f measured %.2f\n", t, tExh, Tcell, tCell);
      expect(fabs(tExh - t) < 0.6, "exhaust within 0.6 K (ADC quantisation only)"); }
    break; }
  case 19: { // CSV format
    run(3000);
    size_t h = sim::out.find("t_s,state"); expect(h != std::string::npos, "header printed");
    std::string hdr = sim::out.substr(h, sim::out.find('\n', h) - h);
    int nh = 1; for (char c : hdr) if (c == ',') nh++;
    press(200); run(2000); send("m3.80"); run(1500); press(1200); run(1500);
    size_t p = sim::out.find('\n', h) + 1; int bad = 0, lines = 0;
    while (p < sim::out.size()) { size_t e = sim::out.find('\n', p); if (e == std::string::npos) break;
      std::string l = sim::out.substr(p, e - p); p = e + 1; if (l.empty() || l[0] == '#') continue;
      int n = 1; for (char c : l) if (c == ',') n++; lines++; if (n != nh) { bad++; printf("  bad line (%d fields): %s\n", n, l.c_str()); } }
    printf("  info: %d fields, %d data lines\n", nh, lines);
    expect(bad == 0 && lines >= 6, "every CSV line has the header's field count");
    break; }
  case 20: { // fire while OFF (wake disabled) and during RUN_ON
    send("g"); run(200);
    Texh = 60; run(3000); expect(state == ST_OFF, "OFF, wake disabled");
    rampExh(220, 5.0);
    expect(state == ST_FAULT && fault == F_FIRE, "fire latches even when OFF (blocks restart)");
    Texh = 50; run(3000); press(200); expect(state == ST_MEDIUM, "cleared; the press starts MEDIUM");
    Texh = 40; run(3000); press(1200); expect(state == ST_OFF, "off on a cool lid");
    send("g"); run(200); Texh = 55; run(3000); expect(state == ST_RUN_ON, "run-on (hot-lid wake)");
    rampExh(220, 8.0);
    expect(state == ST_FAULT && fault == F_FIRE && !railPhysical(), "fire during run-on stops the fan");
    break; }
  case 30: { // closed loop (variant build)
    press(200); run(30000);
    printf("  info: closed loop rpm %.0f target %.0f duty %.1f\n", rpm, speedRpm(1), dutyPct);
    expect(fabs(rpm - speedRpm(1)) < 150, "closed loop holds the MEDIUM set-point rpm");
    press(200); run(20000); printf("  info: HIGH rpm %.0f duty %.1f\n", rpm, dutyPct);
    expect(rpm > 4800, "closed loop HIGH");
    break; }
  case 31: { // V1 2-wire (variant build)
    press(200); run(2000); expect(sim::pinLevel[PIN_FAN_PWM] == HIGH && railOn, "2-wire: MOSFET on, rail on");
    press(1200); run(300); expect(sim::pinLevel[PIN_FAN_PWM] == LOW && !railOn, "2-wire: off");
    break; }
  case 32: { // 30Q cell hold and the 65 C stop (variant build)
    Tcell = 61; run(3000); expect(state == ST_RUN_ON && hasEvent("WAKE_CELL_HOLD"), "30Q: cell > 60 C in OFF -> fan runs (cooling)");
    press(200); press(1200); expect(state == ST_RUN_ON, "30Q: user off -> RUN_ON while cell hot");
    Tcell = 64; run(3000); expect(state == ST_RUN_ON, "30Q: 64 C is below the 65 C cut-off");
    Tcell = 66; run(3000); expect(state == ST_FAULT && fault == F_CELL_HOT, "30Q: stop at 65 C (lead 9.5)");
    break; }
  case 33: { // CE charging control (variant build)
    Vbus = 5.0; Vbat = 3.9; run(2000); expect(!ceInhibit, "charging allowed at 25 C, 3.9 V");
    Vbat = 4.11; run(3000); expect(ceInhibit && chargedLatched, "CE inhibit at 4.10 V (firmware termination)");
    Vbat = 4.0; run(3000); expect(ceInhibit, "stays off above 3.95 V");
    Vbat = 3.9; run(3000); expect(!ceInhibit, "resumes below 3.95 V");
    Tcell = 44; run(4000); expect(ceInhibit && chgTempInhibit, "no charging above 43 C");
    Tcell = 42; run(4000); expect(ceInhibit, "hysteresis: needs <= 41 C");
    Tcell = 40; run(4000); expect(!ceInhibit, "resumes at 40 C");
    Tcell = 4; run(4000); expect(ceInhibit, "no charging below 5 C");
    break; }
  case 34: { // Nidec (variant build)
    press(200); run(5000); printf("  info: nidec duty %.1f rpm %.0f top %u\n", fanDutySeen(), rpm, sim::pwmWrap);
    expect(fabs(fanDutySeen() - dMed) < 0.6, "Nidec: active-low PWM through Q3, no inversion");
    expect(rpm > 3000, "encoder counted at 100 ppr");
    break; }
  case 35: { // outrunner + RC ESC (variant build)
    printf("  info: ESC wrap %u div %.0f\n", sim::pwmWrap, sim::pwmDiv);
    expect(!servoPulsing(), "boot: no pulses to the (unpowered) ESC");
    expect(fabs(1.0e6 / FAN.pwmHz - 20000.0) < 1 && sim::pwmWrap > 30000, "50 Hz servo frame");
    press(200); run(1000);
    expect(railOn && servoPulsing() && fabs(servoUs() - 1000.0) < 3, "rail on: 1000 us (stop) while the ESC arms");
    run(2500);
    printf("  info: pulse %.1f us, throttle %.1f %% (set-point %.1f)\n", servoUs(), fanDutySeen(), dMed);
    expect(fabs(fanDutySeen() - dMed) < 0.6, "after arming: MEDIUM throttle");
    press(200); run(15000); expect(fabs(fanDutySeen() - speedDuty(2)) < 0.6, "HIGH throttle");
    press(1200); run(300); expect(!railOn && !servoPulsing(), "off: rail off and no pulses");
    break; }
  case 36: { // ring with 16 RGB pixels (variant build)
    press(200); run(2000); expect(litWhite() == 2 * segLen() && segLen() == 4, "16 RGB: 2 segments of 4 at MEDIUM");
    press(200); run(1500); expect(litWhite() == 12, "16 RGB: 12 lit at HIGH");
    break; }
  case 37: { // gas-test log-only mode (variant build with ALLOW_GAS_SURVEY_MODE = true)
    send("gasA3"); run(200); expect(fireLogOnly && hasEvent("FIRE_LOG_ONLY_ON"), "gasA3: log-only until reset");
    press(200); run(3000); clearLog();
    rampExh(160, 1.0); run(2000);
    expect(state != ST_FAULT && railOn && hasEvent("FIRE_LEVEL") && hasEvent("FIRE_NOT_STOPPED_LOG_ONLY"), "fire condition logged, fan not stopped");
    expect(maxOver(1000, litRed) == NUM_PIXELS, "ring blinks red (warning)");
    { size_t a = 0; int n = 0, l = 0; std::string &o = sim::out;
      while ((a = o.find('\n', a)) != std::string::npos) { a++; size_t e = o.find('\n', a); if (e == std::string::npos) break;
        std::string ln = o.substr(a, e - a); if (ln.empty() || ln[0] == '#') continue; l++; if (ln.find("FIRE_LOG_ONLY") != std::string::npos) n++; }
      expect(l > 3 && n == l, "every log line names the mode"); }
    break; }
  // ---------------- reviewer scenarios (stage 8 plug checks with the D3 values)
  case 50: { // fire latch, then save EEPROM image (a reset follows in scenario 51)
    press(200); run(3000); rampExh(170, 1.0);
    expect(state == ST_FAULT && fault == F_FIRE, "level trip");
    FILE* f = fopen("eeprom.bin", "wb"); fwrite(sim::eeprom, 1, sizeof sim::eeprom, f); fclose(f);
    break; }
  case 51: break;   // checked above, after boot with the saved image
  case 52: { // low battery protect-off, then the resting voltage recovers: does the hot-lid wake cycle?
    Texh = 60; run(3000); expect(state == ST_RUN_ON, "hot-lid wake");
    Vbat = 2.95; run(7000); expect(state == ST_OFF && hasEvent("LOW_BATT_PROTECT_OFF"), "protect-off at 3.0 V");
    clearLog();
    int wakes = 0;
    for (int cyc = 0; cyc < 20; cyc++) { Vbat = 3.20; run(5000); if (state == ST_RUN_ON) wakes++; Vbat = 2.95; run(7000); }
    printf("  info: automatic restarts after protect-off in 20 cycles: %d\n", wakes);
    expect(wakes == 0, "no automatic wake after the run-on reserve is used up");
    Vbus = 5.0; run(2000); Vbus = 0; Vbat = 3.9; run(3000);
    expect(state == ST_RUN_ON, "wake re-armed after a charge");
    break; }
  case 53: { // 4-wire PWM line while the rail is off
    expect(fanDutySeen() < 1.0, "OFF at boot: fan PWM commands 0 % (matters if the boost leaks VIN)");
    press(200); run(3000); press(1200); run(500);
    expect(state == ST_OFF && fanDutySeen() < 1.0, "OFF after running: fan PWM commands 0 %");
    break; }
  case 54: { // stage 8 (1): level path. Unplug >= 3 s, then 180 ohm (154.8 C)
    press(200); run(3000); clearLog();
    exhMode = 1; run(3000); expect(state == ST_FAULT && fault == F_NTC_EXH && railOn && runSpeed == 2, "unplugged: NTC_EXH, fan at HIGH");
    Texh = 154.8; exhMode = 0; run(1000);
    expect(state == ST_FAULT && fault == F_FIRE && hasEvent("FIRE_LEVEL") && !railOn, "180 ohm after a gap: FIRE_LEVEL, fan off");
    Texh = 25; run(3000); press(200); expect(state == ST_MEDIUM && !fireLatchLoad(), "10 k back, press: latch cleared, MEDIUM");
    break; }
  case 55: { // stage 8 (3): sensor lost while hot, 330 ohm (128.4 C)
    press(200); run(3000);
    exhMode = 1; run(3000); expect(fault == F_NTC_EXH, "gap gives NTC_EXH fault");
    Texh = 128.4; exhMode = 0; run(1500); expect(fault == F_NTC_EXH, "330 ohm after a gap: no rate trip");
    press(200); run(2000); expect(state == ST_MEDIUM, "press clears; fan at MEDIUM reading 128 C");
    clearLog(); exhMode = 1; run(1500);
    expect(state == ST_FAULT && fault == F_FIRE && hasEvent("FIRE_SENSOR_LOST"), "unplug while above 120 C: FIRE_SENSOR_LOST");
    break; }
  case 56: { // stage 8 (2): rate path, quick swap 1.0 k -> 330 ohm
    press(200); Texh = 87.7; run(5000); clearLog();
    exhMode = 1; run(300); Texh = 128.4; exhMode = 0; run(1000);
    expect(state == ST_FAULT && fault == F_FIRE && hasEvent("FIRE_RATE") && !hasEvent("FIRE_LEVEL"), "quick swap 1.0 k -> 330: FIRE_RATE");
    break; }
  case 57: { // a fast jump to 107.9 C (560 ohm) stays below the 120 C arm
    press(200); run(3000); exhMode = 1; run(400); Texh = 107.9; exhMode = 0; run(3000);
    expect(state == ST_MEDIUM, "fast jump to 107.9 C: no fire trip (below the arm)");
    break; }
  case 58: { // fire stop takes the rail off at once, and the PWM line goes to 0 %
    press(200); run(3000); rampExh(170, 1.0); run(200);
    expect(state == ST_FAULT && fault == F_FIRE && !railOn && sim::pinLevel[PIN_FAN_EN] == LOW && fanDutySeen() < 1.0, "fire: EN low and PWM 0 %");
    break; }
  case 59: { // gasA3 refused in the normal build
    send("gasA3"); run(200); expect(!fireLogOnly, "gasA3 refused unless ALLOW_GAS_SURVEY_MODE");
    press(200); run(3000); rampExh(170, 1.0); expect(state == ST_FAULT && fault == F_FIRE, "fire stop active");
    break; }
  case 60: { // MEDIUM set-point (lead 9.3; default 4.0 L/s since lead 12.4, was 3.65 L/s in 0.3)
    expect(fabs(medLps - 4.00f) < 1e-4 && fabs(dMed - FAN.dutyPct[2]) < 1e-3, "default 4.00 L/s (lead 12.4): the 4.0 L/s duty point");
    press(200); run(8000); expect(fabs(dutyPct - dMed) < 0.6, "MEDIUM runs the set-point duty");
    send("m3.80"); run(4000); expect(fabs(medLps - 3.80f) < 1e-4 && fabs(dutyPct - speedDuty(1)) < 0.6 && hasEvent("MEDIUM_SETPOINT"), "m3.80 changes MEDIUM");
    send("m4.50"); run(200); expect(fabs(medLps - 3.80f) < 1e-4, "m4.50 refused (above 4.00)");
    send("m3.50"); run(200); expect(fabs(medLps - 3.80f) < 1e-4, "m3.50 refused (below 3.60)");
    send("m4.00"); run(200); expect(fabs(speedDuty(1) - FAN.dutyPct[2]) < 1e-3, "m4.00 = the 4.0 L/s point");
    send("m3.60"); run(200); expect(fabs(speedDuty(1) - FAN.dutyPct[1]) < 1e-3, "m3.60 = the 3.6 L/s point");
    send("m3.65"); run(200); expect(fabs(speedDuty(1) - (FAN.dutyPct[1] + (FAN.dutyPct[2] - FAN.dutyPct[1]) * 0.125f)) < 1e-3, "m3.65 interpolates 3.60-4.00 (1/8 of the way)");
    break; }
  case 66: { // 24-pixel segment map (lead 9.6)
    press(200); press(200); run(2000); expect(state == ST_HIGH, "HIGH");
    bool ok = true; for (int k = 0; k < 3; k++) { for (int j = 0; j < 7; j++) ok = ok && pxWhite(k * 8 + j); ok = ok && !pxWhite(k * 8 + 7); }
    expect(NUM_PIXELS == 24 && segLen() == 7 && ok, "segments on pixels 0-6, 8-14, 16-22; 7, 15, 23 dark under the dividers");
    press(200); run(2000); { bool lo = true; for (int i = 0; i < 24; i++) lo = lo && (pxWhite(i) == (i < 7)); expect(lo, "LOW: pixels 0-6 only"); }
    break; }
  case 68: { // safe defaults on reset (desk-check aid)
    expect(state == ST_OFF && fault == F_NONE && runSpeed == -1 && !railOn && sim::pinLevel[PIN_FAN_EN] == LOW, "boot: OFF, fan off, EN low");
    expect(fanDutySeen() < 1.0 && userSpeed == 1 && capSpeed == 2 && stepUp == 0 && cellStepUp == 0 && !faultFanAllowed && !chgTempInhibit, "boot: 0 %, next start MEDIUM, no cap, no step-ups, not waiting to charge");
    expect(fabs(medLps - MEDIUM_LPS_DEFAULT) < 1e-6 && hotLidWake == HOT_LID_WAKE_DEFAULT && !fireLogOnly && !lowBattLockout, "boot: compiled defaults, fire stop enabled");
    expect(rp2040.wdtBegun == 1, "watchdog started");
    break; }
  case 69: { // the run-on reserve is spent; save the flash image (a reset follows in 70)
    Texh = 60; run(3000); expect(state == ST_RUN_ON, "hot-lid wake");
    Vbat = 2.95; run(7000); expect(state == ST_OFF && lowBattLockout && lockoutLoad(), "protect-off: lockout set and saved in flash");
    FILE* f = fopen("eeprom_lock.bin", "wb"); fwrite(sim::eeprom, 1, sizeof sim::eeprom, f); fclose(f);
    break; }
  case 70: { // brown-out reset with a resting 3.20 V cell on a 60 C lid: no wake
    run(5000);
    expect(state == ST_OFF && !railOn && hasEvent("WAKE_LOCKOUT_RESTORED"), "after a reset the spent reserve stays locked out");
    Vbat = 3.70; run(3000);
    expect(hasEvent("WAKE_REARMED") && !lockoutLoad() && state == ST_RUN_ON, "charged cell: lockout cleared in flash, hot-lid wake works again");
    break; }
  // ---------------- version 0.4: cell-temperature step-up (lead 12.1 item 5)
  case 71: { // enter and release with hysteresis; LOW -> MEDIUM; capped at MEDIUM (lead 12.6 item 5); CSV, ring
    press(200); press(200); press(200); expect(state == ST_LOW && runSpeed == 0 && cellStepUp == 0, "LOW, no cell step-up at 25 C");
    clearLog(); Tcell = T_UP; run(9000);
    expect(cellStepUp == 0 && runSpeed == 0, "53.4 C (3.16 k plug): no step-up before 10 s");
    run(3000); expect(cellStepUp == 1 && runSpeed == 1 && hasEvent("CELL_STEPUP_ON"), "53.4 C for 10 s: LOW -> MEDIUM, CELL_STEPUP_ON");
    expect(state == ST_LOW && userSpeed == 0, "the user's choice is unchanged (state LOW)");
    run(1500); expect(litWhite() == 2 * segLen(), "ring shows the speed actually running (2 segments)");
    run(1000); expect(csvLast("cell_stepup") == "1" && csvLast("stepup") == "0" && csvLast("run_spd") == "M", "CSV: cell_stepup 1, stepup 0, run_spd M");
    run(2000); expect(fabs(dutyPct - speedDuty(1)) < 0.6, "duty is the MEDIUM set-point duty");
    Tcell = 50; run(60000); expect(cellStepUp == 1 && runSpeed == 1, "50 C (inside 48-52): stays stepped up");
    clearLog(); Tcell = T_DOWN; run(9000); expect(cellStepUp == 1, "46.4 C (4.12 k plug): not released before 10 s");
    run(3000); expect(cellStepUp == 0 && runSpeed == 0 && hasEvent("CELL_STEPUP_OFF"), "below 48 C for 10 s: back to LOW, CELL_STEPUP_OFF");
    run(1500); expect(litWhite() == segLen(), "ring back to 1 segment");
    run(1000); expect(csvLast("cell_stepup") == "0", "CSV: cell_stepup 0");
    press(200); expect(state == ST_MEDIUM && runSpeed == 1, "user at MEDIUM");
    Tcell = T_UP; run(12000); expect(cellStepUp == 1 && runSpeed == 1, "MEDIUM + cell step-up = MEDIUM (capped at MEDIUM, lead 12.6)");
    run(1500); expect(litWhite() == 2 * segLen(), "ring: 2 segments");
    break; }
  case 72: { // noise rejection, dwell, no event chatter
    press(200); run(3000); clearLog();
    for (int i = 0; i < 20; i++) { Tcell = (i & 1) ? 53.0 : 51.0; run(3000); }
    expect(cellStepUp == 0 && !hasEvent("CELL_STEPUP_ON"), "51/53 C alternating every 3 s for 60 s: no step-up (needs 10 s above 52 C)");
    Tcell = T_UP; run(12000); expect(cellStepUp == 1, "steady 53.4 C: step-up");
    Tcell = T_DOWN; run(30000); expect(cellStepUp == 1, "cooled at once: held for the 60 s dwell");
    for (int i = 0; i < 6; i++) { Tcell = (i & 1) ? 47.0 : 49.0; run(3000); }
    expect(cellStepUp == 1, "47/49 C alternating every 3 s: no release (needs 10 s below 48 C)");
    Tcell = T_DOWN; run(12000); expect(cellStepUp == 0, "steady 46.4 C after the dwell: released");
    expect(countEvent("CELL_STEPUP_ON") == 1 && countEvent("CELL_STEPUP_OFF") == 1, "exactly one ON and one OFF event");
    break; }
  case 73: { // both step-ups together, each one step, capped at HIGH
    press(200); press(200); press(200); expect(state == ST_LOW, "user at LOW"); run(2000);
    Texh = 90; run(62000); expect(stepUp == 1 && cellStepUp == 0 && runSpeed == 1, "exhaust step-up: LOW -> MEDIUM");
    Tcell = T_UP; run(12000); expect(stepUp == 1 && cellStepUp == 1 && runSpeed == 2, "both step-ups: LOW -> HIGH");
    run(1500); expect(litWhite() == 3 * segLen(), "ring: 3 segments");
    run(1000); expect(csvLast("stepup") == "1" && csvLast("cell_stepup") == "1", "CSV shows both");
    Texh = 80; run(20000); expect(stepUp == 0 && cellStepUp == 1 && runSpeed == 1, "exhaust cools: cell step-up alone, MEDIUM");
    Tcell = T_DOWN; run(62000); expect(stepUp == 0 && cellStepUp == 0 && runSpeed == 0, "cell cools: back to the user's LOW");
    break; }
  case 74: { // the voltage caps outrank the step-ups (3.50 V and 3.30 V)
    press(200); press(200); press(200); expect(state == ST_LOW, "user LOW"); run(2000);
    Tcell = T_UP; run(12000); expect(runSpeed == 1, "LOW + cell = MEDIUM");
    Texh = 90; run(62000); expect(runSpeed == 2 && stepUp == 1 && cellStepUp == 1, "LOW + both step-ups = HIGH");
    Vbat = 3.45; run(7000); expect(runSpeed == 1 && hasEvent("DERATE_MEDIUM"), "below 3.50 V: capped at MEDIUM although stepped up twice");
    run(1500); expect(maxOver(3000, litWhite) == 2 * segLen(), "ring shows the capped speed");
    Vbat = 3.25; run(7000); expect(runSpeed == 0 && hasEvent("DERATE_LOW"), "below 3.30 V: LOW only");
    press(1200); Vbat = 3.9; Tcell = 25; Texh = 25; run(75000); expect(state == ST_OFF && cellStepUp == 0, "off, cooled");
    press(200); press(200); press(200); expect(state == ST_LOW, "user LOW");
    Tcell = T_UP; run(12000); expect(runSpeed == 1, "LOW + cell = MEDIUM");
    Vbat = 3.25; run(7000); expect(runSpeed == 0 && capSpeed == 0, "below 3.30 V: LOW although the cell step-up is active");
    break; }
  case 75: { // HIGH stays HIGH
    press(200); press(200); expect(state == ST_HIGH, "user HIGH"); run(2000);
    Tcell = T_UP; run(12000); expect(cellStepUp == 1 && runSpeed == 2, "HIGH + cell step-up = HIGH");
    Texh = 90; run(62000); expect(stepUp == 1 && runSpeed == 2, "HIGH + both = HIGH");
    run(3000); expect(fabs(dutyPct - speedDuty(2)) < 0.6 && litWhite() == 3 * segLen(), "HIGH duty, 3 segments");
    break; }
  case 76: { // cell sensor faulty: the rule does not act; the cell-sensor fault behaviour stands
    press(200); press(200); press(200); expect(state == ST_LOW, "user LOW"); run(2000);
    Tcell = T_UP; run(12000); expect(runSpeed == 1 && cellStepUp == 1, "LOW + cell = MEDIUM");
    clearLog(); cellMode = 1; run(1500);
    expect(state == ST_FAULT && fault == F_NTC_CELL && faultFanAllowed, "cell NTC open: NTC_CELL fault, fan keeps running");
    expect(cellStepUp == 0 && hasEvent("CELL_STEPUP_OFF") && runSpeed == 1, "step-up dropped; fault speed MEDIUM (no step on top)");
    cellMode = 0; run(15000); expect(state == ST_FAULT && runSpeed == 1 && cellStepUp == 1, "sensor back at 53.4 C: still the fault speed until a press");
    press(200); expect(state == ST_MEDIUM && runSpeed == 1, "press clears; MEDIUM (the cell step-up adds nothing at MEDIUM)");
    press(200); press(200); expect(state == ST_LOW && runSpeed == 1, "LOW with the sensor back at 53.4 C: MEDIUM");
    press(1200); run(500); cellMode = 2; run(1500);
    expect(state == ST_FAULT && fault == F_NTC_CELL && !railOn && cellStepUp == 0, "short while OFF: fault, fan off, no step-up");
    break; }
  case 77: { // the cell stop (65 C 30Q / 58 C 35E) still wins; 55 C event unchanged
    press(200); press(200); press(200); run(2000); Tcell = T_UP; run(12000); expect(state == ST_LOW && runSpeed == 1, "LOW stepped up to MEDIUM");
    clearLog(); Tcell = 56.0; run(3000); expect(state == ST_LOW && runSpeed == 1 && hasEvent("CELL_55_ABORT_TEST"), "55 C: abort event, fan keeps running");
    Tcell = T_CELL_STOP_C + 1.0; run(3000); expect(state == ST_FAULT && fault == F_CELL_HOT, "cell stop wins over the step-up");
    run(300); expect(!railOn && runSpeed == -1, "fan off");
    Tcell = 49; run(3000); press(200); expect(state == ST_MEDIUM && runSpeed == 1, "cleared below 50 C: MEDIUM");
    press(200); press(200); expect(state == ST_LOW && runSpeed == 1, "still above 48 C: LOW runs stepped up (MEDIUM)");
    break; }
  case 78: { // run-on: the step-up applies; run-on is not extended by it
    press(200); run(2000); Texh = 60; run(3000); press(1200);
    expect(state == ST_RUN_ON && runSpeed == 0, "hot lid: RUN_ON at LOW");
    clearLog(); Tcell = T_UP; run(12000); expect(state == ST_RUN_ON && runSpeed == 1 && hasEvent("CELL_STEPUP_ON"), "run-on + cell step-up = MEDIUM");
    expect(maxOver(4500, litWhite) == 2 * segLen() && litRed() == 0, "ring: 2 segments breathing");
    Texh = 40; run(60000); expect(state == ST_OFF && hasEvent("RUN_ON_DONE") && cellStepUp == 1, "run-on still ends on the exhaust rule (not extended by the cell step-up)");
    run(300); expect(!railOn, "fan off: the step-up never starts the fan");
    break; }
  case 79: { // switch-on with a warm cell; release while OFF
    run(12000); clearLog(); Tcell = T_UP; run(12000);
    expect(state == ST_OFF && cellStepUp == 1 && hasEvent("CELL_STEPUP_ON") && !railOn, "OFF: the flag follows the cell, fan stays off");
    press(200); expect(state == ST_MEDIUM && runSpeed == 1 && railOn, "first press with a warm cell: MEDIUM (the cap leaves MEDIUM alone)");
    press(200); press(200); expect(state == ST_LOW && runSpeed == 1, "choosing LOW with a warm cell runs MEDIUM at once");
    run(1500); expect(litWhite() == 2 * segLen(), "ring: 2 segments from the start");
    press(1200); expect(state == ST_OFF, "off (cool lid)");
    Tcell = T_DOWN; run(72000); expect(cellStepUp == 0 && hasEvent("CELL_STEPUP_OFF"), "released while OFF once cool");
    press(200); press(200); press(200); expect(state == ST_LOW && runSpeed == 0, "next start, then LOW: runs LOW");
    break; }
  case 80: { // after a reset with the cell at 50 C (inside the band) the flag starts clear
    run(12000); expect(cellStepUp == 0, "reset at 50 C: no step-up (re-learnt from the cell)");
    press(200); press(200); press(200); expect(state == ST_LOW && runSpeed == 0, "LOW runs LOW");
    Tcell = T_UP; run(12000); expect(runSpeed == 1, "53.4 C: steps up to MEDIUM");
    break; }
  case 81: { // the Medium set-point command and the step-up
    send("m3.80"); run(200); press(200); press(200); press(200); expect(state == ST_LOW, "user LOW, Medium set to 3.80 L/s");
    Tcell = T_UP; run(20000); expect(runSpeed == 1 && fabs(dutyPct - speedDuty(1)) < 0.6 && fabs(medLps - 3.80f) < 1e-4, "LOW + step-up runs the 3.80 L/s Medium duty");
    send("m4.00"); run(10000); expect(fabs(dutyPct - FAN.dutyPct[2]) < 0.6, "m4.00 while stepped up: the new Medium applies");
    break; }
  case 82: { // presses during a step-up: the ring always shows the running speed
    press(200); run(2000); Tcell = T_UP; run(12000); expect(cellStepUp == 1 && runSpeed == 1, "MEDIUM stays MEDIUM");
    press(200); expect(userSpeed == 2 && runSpeed == 2, "press: user HIGH, runs HIGH"); run(1500); expect(litWhite() == 3 * segLen(), "ring: 3");
    press(200); expect(userSpeed == 0 && runSpeed == 1, "press: user LOW, runs MEDIUM"); run(1500); expect(litWhite() == 2 * segLen(), "ring: 2");
    press(200); expect(userSpeed == 1 && runSpeed == 1, "press: user MEDIUM, runs MEDIUM"); run(1500); expect(litWhite() == 2 * segLen(), "ring: 2");
    break; }
  case 90: { // the cap at MEDIUM against the exhaust step-up (lead 12.6 item 5)
    press(200); run(2000); Tcell = T_UP; run(12000); expect(cellStepUp == 1 && runSpeed == 1, "MEDIUM + cell = MEDIUM");
    Texh = 90; run(62000); expect(stepUp == 1 && runSpeed == 2, "the exhaust step-up still reaches HIGH");
    run(1500); expect(litWhite() == 3 * segLen(), "ring: 3 segments");
    Texh = 80; run(35000); expect(stepUp == 0 && cellStepUp == 1 && runSpeed == 1, "exhaust cools: back to MEDIUM (the cell step-up adds nothing at MEDIUM)");
    press(1200); run(1000); expect(state == ST_RUN_ON && stepUp == 0 && runSpeed == 1, "hold on a hot lid: run-on (LOW) + cell = MEDIUM, not HIGH");
    break; }
  case 86: { // 30Q: the cell-hold run-on (60 C) with the step-up (variant build)
    Tcell = 61; run(14000); expect(state == ST_RUN_ON && hasEvent("WAKE_CELL_HOLD") && runSpeed == 1, "30Q: cell-hold run-on at LOW + step-up = MEDIUM");
    Tcell = 66; run(3000); expect(state == ST_FAULT && fault == F_CELL_HOT && !railPhysical(), "30Q: 65 C stop still wins");
    break; }
  // ---------------- version 0.4: waiting to charge (lead 12.1 item 6)
  case 83: { // with the CE wire (variant build): hold off, white breathing, start by itself
    expect(USE_CE_PIN && sim::pinMode_[PIN_CHG_CE] == OUTPUT, "CE build: CE pin driven");
    Vbus = 5.0; run(1500); expect(!ceInhibit && sim::pinLevel[PIN_CHG_CE] == LOW && maxOver(1000, litWhite) > 0, "25 C: charging, moving segment");
    clearLog(); Tcell = tPlug(3900); run(3000);
    expect(chgTempInhibit && ceInhibit && sim::pinLevel[PIN_CHG_CE] == HIGH && hasEvent("CHG_TEMP_WAIT"), "47.8 C (3.9 k): charging held off, CHG_TEMP_WAIT");
    { int maxW = 0, minW = 99, red = 0; bool seg0 = true; int pmax = 0, pmin = 255;
      for (int t = 0; t < 9000; t += 50) { run(50); int w = litWhite(); if (w > maxW) maxW = w; if (w < minW) minW = w; red += litRed();
        seg0 = seg0 && whiteOnlyInSeg0(); int p = sim::px[segFirst(0)][3]; if (p > pmax) pmax = p; if (p < pmin) pmin = p; }
      expect(red == 0 && litAmber() == 0, "waiting to charge: no red");
      expect(maxW == segLen() && seg0, "one white segment");
      expect(pmax >= 20 && pmin <= 6, "it breathes (bright and dim within one 8 s period)"); }
    Tcell = 42; run(4000); expect(chgTempInhibit && ceInhibit, "42 C: still waiting (2 K hysteresis)");
    clearLog(); Tcell = 40; run(3000);
    expect(!chgTempInhibit && !ceInhibit && sim::pinLevel[PIN_CHG_CE] == LOW && hasEvent("CHG_TEMP_OK"), "40 C: charging starts by itself, CHG_TEMP_OK");
    { int w = maxOver(1500, litWhite); expect(w > 0 && w <= segLen() + 1 && litRed() == 0, "moving segment again"); }
    clearLog(); Tcell = tPlug(33000); run(3000); expect(ceInhibit && hasEvent("CHG_TEMP_WAIT"), "0.4 C (33 k): cold side, waiting");
    expect(maxOver(9000, litRed) == 0 && maxOver(9000, litWhite) == segLen(), "cold side: white breathing, no red");
    Tcell = 6; run(4000); expect(ceInhibit, "6 C: still waiting (needs 7 C)");
    Tcell = 8; run(3000); expect(!ceInhibit, "8 C: charging starts");
    Tcell = tPlug(3900); run(3000); clearLog(); Vbus = 0; run(1000);
    expect(!chgTempInhibit && !ceInhibit && hasEvent("CHG_WAIT_USB_OUT"), "unplugged while waiting: CHG_WAIT_USB_OUT, CE released");
    Vbus = 5.0; Tcell = T_UP; run(15000); expect(!railOn && state == ST_OFF && cellStepUp == 1 && ceInhibit, "on USB: cell step-up flag set but no fan; charging held");
    break; }
  case 85: { // with CE (variant build): already charged, then warm -> dark; cell sensor fault on USB -> held off, red fault
    Vbus = 5.0; Vbat = 4.12; run(3000); expect(chargedLatched && ceInhibit, "charged (4.10 V, CE)");
    run(11000); Tcell = tPlug(3900); run(3000); expect(chgTempInhibit && chargedLatched, "charged cell warms above 43 C");
    expect(maxOver(9000, litAny) == 0, "already charged: ring stays dark (no breathing)");
    Tcell = 25; Vbat = 3.9; run(3000); expect(!ceInhibit, "charging again at 3.9 V, 25 C");
    cellMode = 1; run(1500);
    expect(state == ST_FAULT && fault == F_NTC_CELL && ceInhibit && chgTempInhibit, "cell sensor open on USB: NTC_CELL fault, charging held off");
    expect(maxOver(1000, litRed) == NUM_PIXELS, "ring: whole ring red (fault), not waiting");
    break; }
  case 87: { // charge-current fold-back with CE (variant build): 50 % CE duty above 38 C, release below 36 C
    const double T_FOLD = tPlug(5230), T_BAND = tPlug(5900);   // 40.3 C and 37.4 C test plugs
    auto ceDuty = [](uint32_t ms) { int on = 0, n = 0; for (uint32_t t = 0; t < ms; t += 100) { run(100); n++; if (sim::pinLevel[PIN_CHG_CE] == LOW) on++; } return (double)on / n; };
    Vbus = 5.0; run(1500); expect(!chgFold && !ceInhibit, "25 C: full current, no fold-back");
    clearLog(); Tcell = T_FOLD; run(3000);
    expect(chgFold && !chgTempInhibit && hasEvent("CHG_FOLD_ON"), "40.3 C (5.23 k): fold-back on, still charging (inside the window)");
    { double d = ceDuty(120000); printf("  info: CE enabled share in fold-back %.3f\n", d); expect(d > 0.45 && d < 0.55, "charging enabled about 50 % of the time (0.5 A average)"); }
    { int red = 0, wmin = 99, wmax = 0; for (int t = 0; t < 60000; t += 100) { run(100); red += litRed(); int w = litWhite(); if (w < wmin) wmin = w; if (w > wmax) wmax = w; }
      expect(red == 0 && wmax > 0 && wmin > 0, "ring: the moving segment continues through the off half (no red, never dark)"); }
    run(1000); expect(csvLast("chg_fold") == "1", "CSV: chg_fold 1");
    { uint32_t a = chgOnMs; run(120000); double share = (double)(chgOnMs - a) / 120000.0; expect(share > 0.45 && share < 0.55, "charge-time counter runs only while charging is enabled"); }
    Tcell = T_BAND; run(70000); expect(chgFold, "37.4 C (5.9 k): still folded back (hysteresis to 36 C)");
    clearLog(); Tcell = 30; run(3000); expect(!chgFold && hasEvent("CHG_FOLD_OFF"), "30 C: fold-back off");
    { double d = ceDuty(70000); expect(d > 0.99, "full current: CE enabled all the time"); }
    clearLog(); Tcell = tPlug(3900); run(3000); { double d = ceDuty(70000); expect(chgTempInhibit && d < 0.01, "47.8 C: waiting overrides, CE held off all the time"); }
    expect(chgFold, "fold-back flag set (above 38 C) while waiting");
    Tcell = 40; run(3000); expect(!chgTempInhibit && chgFold, "cooled to 40 C: charging resumes in fold-back");
    { double d = ceDuty(120000); expect(d > 0.45 && d < 0.55, "resumed at half current"); }
    clearLog(); Vbus = 0; run(1000); expect(!chgFold && !ceInhibit && hasEvent("CHG_FOLD_OFF"), "unplugged: fold-back cleared, CE released");
    break; }
  case 88: { // charge-time limit with CE (variant build): 8 h of enabled charging
    Vbus = 5.0; run(1500); chgOnMs = CHG_ON_LIMIT_MS - 5000; clearLog(); run(6000);
    expect(chgTimeout && ceInhibit && sim::pinLevel[PIN_CHG_CE] == HIGH && hasEvent("CHG_TIMEOUT"), "8 h enabled: charging held off, CHG_TIMEOUT");
    expect(maxOver(1200, litRed) == segLen() && maxOver(1200, litWhite) == 0, "ring: one red segment blinks (unplug and check)");
    Tcell = 40; run(60000); expect(ceInhibit && chgTimeout, "stays off (not cleared by temperature)");
    Vbus = 0; run(1000); Vbus = 5.0; Tcell = 25; run(1500); expect(!chgTimeout && !ceInhibit && chgOnMs < 5000, "re-plug: new cable, counter reset");
    Tcell = tPlug(3900); run(3000); chgOnMs = CHG_ON_LIMIT_MS - 5000; run(20000); expect(!chgTimeout, "waiting time is not counted");
    break; }
  case 89: { // without CE (default build): no fold-back, no charge-time limit
    Vbus = 5.0; run(1500); Tcell = tPlug(5230); run(3000);
    expect(!chgFold && !chgTempInhibit && sim::pinMode_[PIN_CHG_CE] != OUTPUT, "no CE: fold-back cannot act, CE pin never driven");
    run(1000); expect(csvLast("chg_fold") == "0", "CSV: chg_fold 0");
    chgOnMs = CHG_ON_LIMIT_MS + 1000; run(2000); expect(!chgTimeout, "no CE: no charge-time limit (the charger's own timer is not disturbed)");
    break; }
  case 84: { // without the CE wire (default build): the 0.3 red warning stays
    expect(!USE_CE_PIN && sim::pinMode_[PIN_CHG_CE] != OUTPUT, "no-CE build: CE pin never driven");
    Vbus = 5.0; run(1500); clearLog(); Tcell = tPlug(3900); run(3000);
    expect(chgTempInhibit && hasEvent("CHG_TEMP_WAIT"), "47.8 C: outside the window");
    expect(maxOver(1200, litRed) == segLen() && maxOver(1200, litWhite) == 0, "one red segment blinks (unplug), no white");
    Tcell = tPlug(33000); run(3000); expect(chgTempInhibit && maxOver(1200, litRed) == segLen(), "cold side: red too");
    clearLog(); Vbus = 0; run(1000); expect(hasEvent("CHG_WAIT_USB_OUT"), "unplug logged");
    Tcell = 25; run(3000); Vbus = 5.0; run(1500); clearLog(); Tcell = tPlug(2200); run(3000);
    expect(CELL_TYPE == CELL_35E ? (state == ST_FAULT && fault == F_CELL_HOT && maxOver(1000, litRed) == NUM_PIXELS) : true,
           "2.2 k (63.5 C) on USB with the 35E profile: CELL_HOT, whole ring red (not a charge-window check)");
    break; }
  case 40: { // sample log for the document
    sim::echo = true; press(200); press(200); press(200); run(4000); Tcell = T_UP; run(12000); Texh = 70; run(3000); press(1200); run(3000);
    break; }
  }
  printf("scenario %d: %d checks, %d failed\n", sc, checks, fails);
  return fails ? 1 : 0;
}
