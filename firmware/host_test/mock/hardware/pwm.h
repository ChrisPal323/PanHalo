#pragma once
#include <stdint.h>
namespace sim { extern uint32_t pwmWrap, pwmLevel; extern float pwmDiv; extern bool pwmOn; }
inline unsigned pwm_gpio_to_slice_num(unsigned g) { return (g >> 1) & 7; }
inline void pwm_set_clkdiv(unsigned, float d) { sim::pwmDiv = d; }
inline void pwm_set_wrap(unsigned, uint16_t w) { sim::pwmWrap = w; }
inline void pwm_set_gpio_level(unsigned, uint16_t l) { sim::pwmLevel = l; }
inline void pwm_set_enabled(unsigned, bool e) { sim::pwmOn = e; }
