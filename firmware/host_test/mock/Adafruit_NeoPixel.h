#pragma once
#include <stdint.h>
#define NEO_GRB 0x52
#define NEO_GRBW 0xD2
#define NEO_KHZ800 0x0000
typedef uint16_t neoPixelType;
namespace sim { extern uint8_t px[64][4]; extern int shows; }
class Adafruit_NeoPixel {
 public:
  uint16_t n;
  Adafruit_NeoPixel(uint16_t n_, int16_t, neoPixelType) : n(n_) {}
  void begin() {}
  void clear() { for (int i = 0; i < n; i++) for (int c = 0; c < 4; c++) sim::px[i][c] = 0; }
  void show() { sim::shows++; }
  void setPixelColor(uint16_t i, uint8_t r, uint8_t g, uint8_t b) { sim::px[i][0]=r; sim::px[i][1]=g; sim::px[i][2]=b; sim::px[i][3]=0; }
  void setPixelColor(uint16_t i, uint8_t r, uint8_t g, uint8_t b, uint8_t w) { sim::px[i][0]=r; sim::px[i][1]=g; sim::px[i][2]=b; sim::px[i][3]=w; }
};
