#pragma once
#include <string.h>
#include <stdint.h>
namespace sim { extern uint8_t eeprom[4096]; extern int commits; }
struct EEPROMClass {
  void begin(size_t) {}
  template <typename T> T& get(int a, T& t) { memcpy(&t, sim::eeprom + a, sizeof(T)); return t; }
  template <typename T> const T& put(int a, const T& t) { memcpy(sim::eeprom + a, &t, sizeof(T)); return t; }
  bool commit() { sim::commits++; return true; }
};
extern EEPROMClass EEPROM;
