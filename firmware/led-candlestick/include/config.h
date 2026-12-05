#pragma once
// Everything you might change per build. Pins are ESP32 GPIO numbers, not FireBeetle silkscreen
// labels; check DFRobot's FireBeetle 2 ESP32-E pinout for which header pad each one is.

#define PIN_LED    25   // through R2 (1 k) to the base of Q1; Q1 switches the filament's cathode to GND
#define PIN_TOUCH  13   // touch channel T4, wired to the brass collar

// Brightness steps, as PWM duty in percent. A tap walks through them and then switches off.
static const uint8_t LEVELS[] = {30, 50, 100};

// A touch is a reading below baseline * TOUCH_RATIO. The baseline is taken at power-on (hands off
// the collar while you plug the battery in) and tracked slowly after that. Lower = less sensitive.
#define TOUCH_RATIO      0.70f
#define TOUCH_SAMPLES    3      // consecutive readings that must agree
#define POLL_MS          15
#define HOLD_MS          1500   // holding this long toggles candle flicker
#define AUTO_OFF_MIN     480    // switch off after 8 h; 0 = never

#define PWM_HZ    5000
#define PWM_BITS  12

// Battery: the FireBeetle 2 ESP32-E reads half the battery voltage through two 1 MOhm resistors.
// Most sources put it on GPIO34 (A2); confirm on your board, or set to -1 to disable.
#define PIN_BATTERY_ADC  34
#define BATTERY_DIVIDER  2.0f
#define BATTERY_EMPTY_MV 3300   // below this: two blinks, then off
