#pragma once
// Pins, limits and tuning for the fluid-bed roaster. Change here, not in main.cpp.
// Temperatures are °C internally; Artisan may ask for °F (UNITS;F) and main.cpp converts.
// Every threshold and gain below is a starting estimate, to be confirmed on the bench.

// Artisan link. 1: TC4 protocol on UART2 through an FTDI Friend (TX, RX and GND only), and the
// DevKit USB stays the debug console. 0: TC4 on the DevKit USB and no debug console (the DevKit
// may reset when Artisan opens the port).
#define ARTISAN_ON_UART2 1
constexpr int PIN_UART2_RX = 16, PIN_UART2_TX = 17;
constexpr uint32_t BAUD = 115200;

// MAX31856 boards on one SPI bus. 10 k pull-ups on every CS and on MISO, so a missing board
// reads as a fault instead of a plausible 0 °C.
constexpr int PIN_SCK = 18, PIN_MISO = 19, PIN_MOSI = 23;
constexpr int PIN_CS_INLET = 4;      // TC1 = ET: hot air under the bed (safety + control)
constexpr int PIN_CS_BT = 5;         // TC2 = BT (strapping pin; its CS pull-up holds the boot level)
constexpr bool HAVE_EXHAUST = false; // true once the third board is fitted (adds the chaff-fire trip)
constexpr int PIN_CS_EXHAUST = 15;   // TC3, optional (strapping pin; same)

// Outputs. The heater pin has a pull-down and the blower pin a pull-UP, so a resetting, flashing
// or crashed ESP32 means heat off and blower full on.
constexpr int PIN_HEAT_SSR = 25;     // Q1 -> SSR1 (zero-cross, 50 A): two elements in parallel, 3.96-4.71 kW, 16.5-19.6 A at 240 V
constexpr int PIN_HEAT_PULSE = 26;   // toggled in software; the 74HC123 holds K2 (heater enable) only while it moves
constexpr int PIN_FAN_SSR = 27;      // Q2 -> SSR2 (random turn-on, 25 A), phase-fired
constexpr int PIN_FAULT_LED = 32;    // on while any fault is latched
// Inputs. 34 and 35 are input-only with no internal pull-ups (external 10 k to 3V3).
constexpr int PIN_K1_SENSE = 33;     // LOW = contactor coil energized
constexpr int PIN_ZC = 34;           // H11AA1 on 24 VAC: HIGH pulse around each zero crossing
constexpr int PIN_PERMIT = 35;       // LOW = E-stop, Inkbird limit, bimetal, thermal fuse, chamber switch and airflow switch all closed

constexpr uint32_t TICK_US = 100;            // timer ISR: heater window + blower firing resolution
constexpr uint32_t HEAT_WINDOW_MS = 1000;    // burst-fire window (60 cycles); try 2000 if lights flicker
constexpr uint32_t HEAT_LEASE_MS = 500;      // ISR stops firing the heater if the loop doesn't renew within this
constexpr uint32_t CONTROL_MS = 250;         // sensor read + safety + state + outputs
constexpr uint32_t PULSE_MS = 25;            // K2 pulse half-period (74HC123 times out ~450 ms)
constexpr uint32_t K_SETTLE_MS = 1500;       // K2 wanted vs K1 seen must agree within this
constexpr uint32_t INPUT_DEBOUNCE_MS = 50;   // PERMIT / K1 sense must hold a new level this long
constexpr uint32_t COMMS_TIMEOUT_MS = 10000; // Artisan silent this long while heating -> COOL
constexpr uint32_t WDT_TIMEOUT_S = 3;
constexpr uint32_t HALF_CYCLE_US = 8333;     // 60 Hz
constexpr uint32_t ZC_TIMEOUT_US = 50000;    // no zero-cross this long: blower forced full, heat locked

// Blower: Ametek Lamb 116336-01, 120 V universal motor, oversized for this bed.
constexpr int FAN_MIN = 30;                  // % (est.; measure where the motor runs steadily). Floor while heating
constexpr int FAN_MAX = 75;                  // % cap on every command. Not applied to the hardware fail-safe
                                             // (blower full on when the ESP32 resets or zero-cross is lost)
constexpr int FAN_COOL = 60;                 // % forced in COOL and in FAULT while hot (<= FAN_MAX)
constexpr float FAN_RAMP_PCT_S = 25;         // soft-start: rises at most this fast; drops at once
constexpr uint32_t FIRE_MIN_US = 700, FIRE_MAX_US = 7000;  // firing delay at 100 % / at FAN_MIN
constexpr int32_t ZC_OFFSET_US = 0;          // transformer phase shift; calibrate with a scope

// Heater cap from the fan: 0 % heat at or below FAN_MIN_FOR_HEAT, rising linearly to 100 % at
// FAN_FULL_HEAT. Re-set these from the commissioning airflow sweep.
constexpr int FAN_MIN_FOR_HEAT = 40, FAN_FULL_HEAT = 70;
constexpr float INLET_SOFT_C = 300, INLET_TRIP_C = 330, BT_TRIP_C = 250, EXHAUST_TRIP_C = 260;
constexpr float ENCLOSURE_WARN_C = 60;       // inlet board's cold junction = enclosure air
// Cool-down ends only when inlet < 60 °C, BT < 50 °C and at least 2 min have passed. The printed
// ASA orifice spool sits upstream of the heater and relies on this run-on to stay cool.
constexpr float COOL_DONE_INLET_C = 60, COOL_DONE_BT_C = 50;
constexpr uint32_t COOL_MIN_MS = 120000, PREHEAT_MAX_MS = 20UL * 60000, ROAST_MAX_MS = 30UL * 60000;
constexpr uint32_t SSR_SHORT_WINDOW_MS = 30000; constexpr float SSR_SHORT_RISE_C = 20;
// No rise: heater >= 50 % for NO_RISE_WINDOW_MS, yet inlet is still under NO_RISE_BELOW_C AND has
// climbed less than NO_RISE_MIN_C (probe out of the airstream, or an element open). The second test
// keeps lots of air at half heat (which can stay under 100 °C on this blower, est.) from tripping it.
constexpr uint32_t NO_RISE_WINDOW_MS = 60000;   constexpr float NO_RISE_BELOW_C = 100, NO_RISE_MIN_C = 30;
constexpr float TC_MIN_C = -20, TC_MAX_C = 600, TC_MAX_STEP_C = 30;
constexpr int TC_BAD_LIMIT = 3;              // bad readings in a row (0.75 s) latch a sensor fault

// PID defaults; Artisan's PID;T/CT/CHAN override them, and "save" stores them. Units % per °C,
// % per °C·s, %·s per °C. Guesses.
constexpr float PID_KP = 4.0f, PID_KI = 0.05f, PID_KD = 10.0f;
constexpr uint32_t PID_CT_MS = 1000;
constexpr int PID_CHAN_DEFAULT = 2;  // 1 inlet, 2 BT, 3 exhaust
