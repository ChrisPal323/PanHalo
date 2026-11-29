// Minimal host stand-in for the arduino-pico API used by panhalo_proto.ino
#pragma once
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <string>
#include <deque>
typedef unsigned int uint;
#define HIGH 1
#define LOW 0
#define INPUT 0
#define OUTPUT 1
#define INPUT_PULLUP 2
#define FALLING 2
namespace sim {
  extern uint32_t now_ms; extern uint64_t now_us;
  extern int pinLevel[32]; extern int pinMode_[32]; extern int adc[32];
  extern void (*isr)();
  extern std::string out; extern std::deque<int> in;
  extern bool echo;
}
inline uint32_t millis() { return sim::now_ms; }
inline uint32_t micros() { return (uint32_t)sim::now_us; }
inline void pinMode(uint8_t p, int m) { sim::pinMode_[p] = m; }
inline void digitalWrite(uint8_t p, int v) { sim::pinLevel[p] = v; }
inline int digitalRead(uint8_t p) { return sim::pinLevel[p]; }
inline int analogRead(uint8_t p) { return sim::adc[p]; }
inline void analogReadResolution(int) {}
inline int digitalPinToInterrupt(int p) { return p; }
inline void attachInterrupt(int, void (*f)(), int) { sim::isr = f; }
inline void noInterrupts() {}
inline void interrupts() {}
struct SerialMock {
  void begin(unsigned long) {}
  int available() { return (int)sim::in.size(); }
  int read() { if (sim::in.empty()) return -1; int c = sim::in.front(); sim::in.pop_front(); return c; }
  void w(const std::string& s) { sim::out += s; if (sim::echo) fputs(s.c_str(), stdout); }
  void print(const char* s) { w(s); }
  void print(char c) { w(std::string(1, c)); }
  void print(int v) { w(std::to_string(v)); }
  void print(unsigned int v) { w(std::to_string(v)); }
  void print(long v) { w(std::to_string(v)); }
  void print(unsigned long v) { w(std::to_string(v)); }
  void print(unsigned char v) { w(std::to_string((unsigned)v)); }
  void print(double v, int d = 2) { char b[64]; snprintf(b, sizeof b, "%.*f", d, v); w(b); }
  void println(const char* s) { print(s); w("\n"); }
  void println(double v, int d = 2) { print(v, d); w("\n"); }
  void println(int v) { print(v); w("\n"); }
  void println(unsigned long v) { print(v); w("\n"); }
  void println(unsigned int v) { print(v); w("\n"); }
  void println() { w("\n"); }
};
extern SerialMock Serial;
struct Rp2040Mock { int wdtBegun = 0; void wdt_begin(uint32_t) { wdtBegun = 1; } void wdt_reset() {} };
extern Rp2040Mock rp2040;
