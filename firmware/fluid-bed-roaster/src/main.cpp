// Fluid-bed coffee roaster controller. See src/content/docs/docs/coffee-roasting/fluid-bed-roaster.md.
//
// Every CONTROL_MS: read the inlet (ET) and bean (BT) thermocouples, run the safety checks and the
// IDLE -> PREHEAT -> ROAST -> COOL state machine (FAULT latches from anywhere), run the PID, and
// set the heater and blower. A 100 µs timer ISR burst-fires the heater SSR and phase-fires the
// blower SSR off the zero-cross input. Artisan talks the TC4 serial protocol on UART2; the USB
// port is a debug console.
//
// The hardware chain (E-stop, Inkbird limit, bimetal, thermal fuse, chamber switch, airflow
// switch, then K2 and the contactor K1) cuts the heater with no help from this code. The
// firmware only ever adds restrictions on top of it.

#include <Arduino.h>
#include <SPI.h>
#include <Preferences.h>
#include <Adafruit_MAX31856.h>
#include <esp_task_wdt.h>
#include <soc/gpio_struct.h>
#include <stdarg.h>
#include "config.h"

static_assert(FAN_MIN > 0 && FAN_MIN < FAN_MAX && FAN_MAX <= 100, "fan limits");
static_assert(FAN_COOL >= FAN_MIN && FAN_COOL <= FAN_MAX, "FAN_COOL must sit inside FAN_MIN..FAN_MAX");
static_assert(FAN_MIN_FOR_HEAT < FAN_FULL_HEAT && FAN_FULL_HEAT <= FAN_MAX, "full heat must be reachable under FAN_MAX");
static_assert(FIRE_MIN_US < FIRE_MAX_US && FIRE_MAX_US + ZC_OFFSET_US < HALF_CYCLE_US - 600, "firing must end before the next zero");

enum State : uint8_t { ST_IDLE, ST_PREHEAT, ST_ROAST, ST_COOL, ST_FAULT };
const char* const STATE_NAME[] = {"IDLE", "PREHEAT", "ROAST", "COOL", "FAULT"};
State state = ST_IDLE;
uint32_t stateSince = 0;

enum : uint16_t { F_TC_INLET = 1, F_TC_BT = 2, F_TC_EXH = 4, F_INLET_OVER = 8, F_BT_OVER = 16, F_EXH_OVER = 32,
                  F_PERMIT = 64, F_K1_NOPULL = 128, F_K1_STUCK = 256, F_SSR_SHORT = 512, F_NO_RISE = 1024, F_RESET = 2048 };
const char* const FAULT_NAME[] = {"TC_INLET", "TC_BT", "TC_EXH", "INLET_OVER", "BT_OVER", "EXH_OVER",
                                  "PERMIT", "K1_NOPULL", "K1_STUCK", "SSR_SHORT", "NO_RISE", "RESET"};
uint16_t faults = 0;

float heatCmd = 0;    // manual heater % (OT1 / "heat n"), used while the firmware PID is off
float heatOut = 0;    // what the ISR fires now, after heatLimit()
float heatCap = 0;
int fanCmd = 0;       // commanded blower %: 0, or FAN_MIN..FAN_MAX
float fanActual = 0;  // after forcing and the soft-start ramp; this is what is fired
float inletC = NAN, btC = NAN, exhC = NAN, ambC = NAN;  // NAN = no trustworthy reading
bool permit = false, k1On = false, k2Wanted = false, pulseLevel = false;
bool logOn = false, artisanLink = false, hotSeen = false;
uint32_t lastArtisanMs = 0, lastHotMs = 0, kMismatchSince = 0, zeroSince = 0, highSince = 0, lastWarnMs = 0;
float inletMinSinceZero = NAN, inletAtHighStart = NAN;

struct Pid {
  bool on = false;
  float kp = PID_KP, ki = PID_KI, kd = PID_KD;
  uint32_t ctMs = PID_CT_MS;
  int chan = PID_CHAN_DEFAULT;  // TC4 logical channel, mapped through CHAN
  float svC = 0;
  float lo = 0, hi = 100;       // PID;LIMIT
  float integ = 0, lastPv = NAN, out = 0;
  uint32_t lastMs = 0;
} pid;

// TC4 session settings survive a soft reset (RTC memory is not cleared), so a watchdog reset
// mid-roast doesn't flip Artisan's units or channel map. Checked with a magic word + checksum.
struct Session { uint32_t magic; uint8_t chan[4]; uint8_t filt[4]; uint8_t unitsF; uint32_t check; };
RTC_NOINIT_ATTR Session sess;
constexpr uint32_t SESSION_MAGIC = 0x52535431;
uint32_t sessSum() {
  uint32_t s = SESSION_MAGIC + sess.unitsF;
  for (int i = 0; i < 4; i++) s = s * 31 + sess.chan[i] * 7 + sess.filt[i];
  return s;
}
void sessSave() { sess.magic = SESSION_MAGIC; sess.check = sessSum(); }

#if ARTISAN_ON_UART2
HardwareSerial& artisanSerial = Serial2;
Print* dbgOut = &Serial;
#else
HardwareSerial& artisanSerial = Serial;
Print* dbgOut = nullptr;  // single-port mode: nothing but TC4 replies may go out
#endif

void dbg(const char* fmt, ...) {
  if (!dbgOut) return;
  char b[200];
  va_list ap;
  va_start(ap, fmt);
  vsnprintf(b, sizeof b, fmt, ap);
  va_end(ap);
  dbgOut->print(b);
}

Preferences prefs;

// ---------------------------------------------------------------- outputs + ISRs

hw_timer_t* tick = nullptr;
portMUX_TYPE isrMux = portMUX_INITIALIZER_UNLOCKED;
constexpr uint32_t HEAT_WINDOW_TICKS = HEAT_WINDOW_MS * 1000 / TICK_US;
constexpr int32_t LEASE_TICKS = HEAT_LEASE_MS * 1000 / TICK_US;
// Shared with the ISRs; every access outside them is inside portENTER_CRITICAL(&isrMux).
volatile uint32_t heatOnTicks = 0;           // per window
volatile int32_t heatLease = 0;              // ticks the ISR may keep firing; renewed every loop pass
volatile uint32_t fanDelayUs = HALF_CYCLE_US;  // firing delay after the zero; >= HALF_CYCLE_US = off
volatile int64_t zcRiseUs = 0, zcUs = 0, fireAtUs = 0;
volatile uint32_t zcPulseUs = 0, zcPeriodUs = 0, zcCount = 0;
volatile bool firePending = false;

static inline void IRAM_ATTR pinHigh(int p) { GPIO.out_w1ts = 1UL << p; }
static inline void IRAM_ATTR pinLow(int p) { GPIO.out_w1tc = 1UL << p; }

void IRAM_ATTR onZc() {  // CHANGE on the H11AA1 output
  int64_t now = esp_timer_get_time();
  bool high = (GPIO.in1.data >> (PIN_ZC - 32)) & 1;
  portENTER_CRITICAL_ISR(&isrMux);
  if (high) {  // ~0.2 ms before the zero: release the SSR input (the SCR stays on to the current zero)
    if (now - zcRiseUs > 4000) {  // a second rising edge inside half a cycle is noise
      zcPeriodUs = (uint32_t)min<int64_t>(now - zcRiseUs, 1000000);
      zcRiseUs = now;
      firePending = false;  // never carry a firing across a zero: it would hold the SCR on for the next half-cycle
      pinLow(PIN_FAN_SSR);
    }
  } else {     // ~0.2 ms after: the zero crossing is the pulse centre
    int64_t w = now - zcRiseUs;
    if (w > 50 && w < 2000) {  // ignore a falling edge with no plausible rising edge before it
      zcPulseUs = (uint32_t)w;
      zcUs = zcRiseUs + w / 2 + ZC_OFFSET_US;
      zcCount++;
      uint32_t d = fanDelayUs;
      if (d < HALF_CYCLE_US) { fireAtUs = zcUs + d; firePending = true; }
    }
  }
  portEXIT_CRITICAL_ISR(&isrMux);
}

void IRAM_ATTR onTick() {  // every TICK_US
  static uint32_t phase = 0;
  int64_t now = esp_timer_get_time();
  portENTER_CRITICAL_ISR(&isrMux);
  if (++phase >= HEAT_WINDOW_TICKS) phase = 0;
  bool heat = heatLease > 0 && phase < heatOnTicks;  // a hung loop stops renewing the lease -> off in 0.5 s
  if (heatLease > 0) heatLease--;
  if (heat) pinHigh(PIN_HEAT_SSR); else pinLow(PIN_HEAT_SSR);
  if (now - zcUs > (int64_t)ZC_TIMEOUT_US) { pinHigh(PIN_FAN_SSR); firePending = false; }  // no ZC: blower full (not capped)
  else if (firePending && now >= fireAtUs) { pinHigh(PIN_FAN_SSR); firePending = false; }
  portEXIT_CRITICAL_ISR(&isrMux);
}

void setHeatNow(float pct) {  // also used by trip(): takes effect this instant, not next window
  if (!(pct > 0)) pct = 0;      // NAN -> 0, never "full"
  if (pct > 100) pct = 100;
  portENTER_CRITICAL(&isrMux);
  heatOnTicks = (uint32_t)(pct * HEAT_WINDOW_TICKS / 100.0f);
  if (heatOnTicks == 0) { heatLease = 0; pinLow(PIN_HEAT_SSR); }
  portEXIT_CRITICAL(&isrMux);
}

void setFanNow(float pct) {  // pct is 0 or FAN_MIN..FAN_MAX; the delay map is linear (est.)
  uint32_t d = HALF_CYCLE_US;
  if (pct > 0) {
    pct = constrain(pct, (float)FAN_MIN, (float)FAN_MAX);
    d = FIRE_MAX_US - (uint32_t)((pct - FAN_MIN) * (FIRE_MAX_US - FIRE_MIN_US) / (100 - FAN_MIN));
  }
  portENTER_CRITICAL(&isrMux);
  fanDelayUs = d;
  portEXIT_CRITICAL(&isrMux);
}

bool zcOk() {
  portENTER_CRITICAL(&isrMux);
  int64_t last = zcUs;
  portEXIT_CRITICAL(&isrMux);
  return esp_timer_get_time() - last < (int64_t)ZC_TIMEOUT_US;
}

// ---------------------------------------------------------------- sensors

struct Tc {
  Adafruit_MAX31856 dev;
  int cs;
  bool fitted;
  float ring[3] = {NAN, NAN, NAN};
  bool primed = false;
  float value = NAN;    // median of the last 3 accepted readings: safety, PID, cool-down
  float shown = NAN;    // value after Artisan's FILT average: READ only
  float pending = NAN;  // a jump held back until the next reading confirms it
  int bad = 0;          // bad readings in a row
  float raw = NAN;
  uint8_t fault = 0;
  Tc(int csPin, bool isFitted) : dev(csPin), cs(csPin), fitted(isFitted) {}
  bool valid() const { return fitted && primed && bad < TC_BAD_LIMIT; }
};
Tc tcs[3] = {{PIN_CS_INLET, true}, {PIN_CS_BT, true}, {PIN_CS_EXHAUST, HAVE_EXHAUST}};  // physical channels 1, 2, 3

void setupTc(Tc& t) {  // the 50/60 Hz filter may only change while not converting, so it goes before CONTINUOUS
  t.dev.begin();
  t.dev.setThermocoupleType(MAX31856_TCTYPE_K);
  t.dev.setNoiseFilter(MAX31856_NOISE_FILTER_60HZ);
  t.dev.setConversionMode(MAX31856_CONTINUOUS);
}

// The library caches the conversion mode, so it can't see a board that browned out and came back
// idle (reading a steady, plausible 0 °C with no fault). Read CR0 back ourselves.
uint8_t readCr0(int cs) {
  SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE1));
  digitalWrite(cs, LOW);
  SPI.transfer(0x00);
  uint8_t v = SPI.transfer(0xFF);
  digitalWrite(cs, HIGH);
  SPI.endTransaction();
  return v;
}

float median3(float a, float b, float c) { return max(min(a, b), min(max(a, b), c)); }

void readTc(Tc& t, int filt) {
  if (!t.fitted) return;
  if (!(readCr0(t.cs) & 0x80)) { setupTc(t); t.bad++; t.fault = 0; return; }  // not auto-converting: set up again
  t.fault = t.dev.readFault();
  t.raw = t.dev.readThermocoupleTemperature();
  bool ok = t.fault == 0 && t.raw >= TC_MIN_C && t.raw <= TC_MAX_C;  // NAN fails the range test
  if (!ok) { t.bad++; t.pending = NAN; return; }
  if (!t.primed) {
    t.ring[0] = t.ring[1] = t.ring[2] = t.raw;
    t.primed = true;
  } else if (fabsf(t.raw - t.value) > TC_MAX_STEP_C) {
    // A single jump is held back. If the next reading agrees with it, the step is real (charging
    // beans drops BT fast): take it at once. A sensor that jumps around keeps counting as bad.
    if (isnan(t.pending) || fabsf(t.raw - t.pending) > TC_MAX_STEP_C) { t.pending = t.raw; t.bad++; return; }
    t.ring[0] = t.pending;
    t.ring[1] = t.ring[2] = t.raw;
  } else {
    t.ring[0] = t.ring[1];
    t.ring[1] = t.ring[2];
    t.ring[2] = t.raw;
  }
  t.pending = NAN;
  t.bad = 0;
  t.value = median3(t.ring[0], t.ring[1], t.ring[2]);
  t.shown = isnan(t.shown) ? t.value : t.shown + (100 - filt) / 100.0f * (t.value - t.shown);
}

float tcTemp(int phys) { return (phys >= 1 && phys <= 3 && tcs[phys - 1].valid()) ? tcs[phys - 1].value : NAN; }
float tcShown(int phys) { return (phys >= 1 && phys <= 3 && tcs[phys - 1].valid()) ? tcs[phys - 1].shown : NAN; }

void readSensors(uint32_t now) {
  for (int i = 0; i < 3; i++) readTc(tcs[i], sess.filt[i]);
  inletC = tcTemp(1);
  btC = tcTemp(2);
  exhC = tcTemp(3);
  uint8_t f = tcs[0].fault;  // ambient = inlet board's cold junction, i.e. the enclosure air
  ambC = (f == 0xFF || (f & MAX31856_FAULT_CJRANGE) || !tcs[0].primed) ? NAN : tcs[0].dev.readCJTemperature();
  if (ambC > ENCLOSURE_WARN_C && now - lastWarnMs > 60000) { lastWarnMs = now; dbg("WARNING: enclosure %.1f C\n", ambC); }
}

// Inputs from the H11AA1 optos have RC filters; a new level must also hold INPUT_DEBOUNCE_MS.
struct Debounced { int pin; bool level; bool cand; uint32_t since; };
Debounced inPermit = {PIN_PERMIT, false, false, 0}, inK1 = {PIN_K1_SENSE, false, false, 0};
bool readActiveLow(Debounced& d, uint32_t now) {
  bool raw = digitalRead(d.pin) == LOW;
  if (raw != d.cand) { d.cand = raw; d.since = now; }
  else if (raw != d.level && now - d.since >= INPUT_DEBOUNCE_MS) d.level = raw;
  return d.level;
}

// ---------------------------------------------------------------- safety + state

bool isHeating() { return state == ST_PREHEAT || state == ST_ROAST; }
bool tempsCool() { return inletC < COOL_DONE_INLET_C && btC < COOL_DONE_BT_C; }  // NAN -> not cool
bool runOnNeeded(uint32_t now) { return !tempsCool() || (hotSeen && now - lastHotMs < COOL_MIN_MS); }

void enter(State s) {
  if (s == state) return;
  dbg("state %s -> %s\n", STATE_NAME[state], STATE_NAME[s]);
  if (isHeating() && !(s == ST_PREHEAT || s == ST_ROAST)) {  // leaving heat: off this instant, next ARM starts at 0
    heatCmd = 0;
    heatOut = 0;
    setHeatNow(0);
  }
  if (state == ST_COOL && s == ST_IDLE) fanCmd = 0;                         // cool-down over: blower off
  state = s;
  stateSince = millis();
  k2Wanted = isHeating();
  if (!k2Wanted) { pulseLevel = false; digitalWrite(PIN_HEAT_PULSE, LOW); }  // no edges: the 74HC123 drops K2
}

void trip(uint16_t f, const char* why) {  // latch: heat off now, stop K2's pulses (contactor drops ~0.5 s)
  if (!(faults & f)) dbg("FAULT: %s\n", why);
  faults |= f;
  heatCmd = 0;
  heatOut = 0;
  setHeatNow(0);
  enter(ST_FAULT);
  digitalWrite(PIN_FAULT_LED, HIGH);
}

// The single place that decides how much heat is allowed. Anything unsafe returns 0.
float heatLimit() {
  if (!isHeating() || faults || !permit || !k1On || !zcOk() || isnan(inletC)) return 0;
  if (fanActual <= FAN_MIN_FOR_HEAT) return 0;
  float lim = 100.0f * (fanActual - FAN_MIN_FOR_HEAT) / (FAN_FULL_HEAT - FAN_MIN_FOR_HEAT);
  if (inletC > INLET_SOFT_C) lim = min(lim, 100.0f * (INLET_TRIP_C - inletC) / (INLET_TRIP_C - INLET_SOFT_C));
  return constrain(lim, 0.0f, 100.0f);
}

void checkSafety(uint32_t now) {
  if (tcs[0].bad >= TC_BAD_LIMIT) trip(F_TC_INLET, "inlet thermocouple");
  if (tcs[1].bad >= TC_BAD_LIMIT) trip(F_TC_BT, "BT thermocouple");
  if (HAVE_EXHAUST && tcs[2].bad >= TC_BAD_LIMIT) trip(F_TC_EXH, "exhaust thermocouple");
  if (inletC >= INLET_TRIP_C) trip(F_INLET_OVER, "inlet over-temperature");
  if (btC >= BT_TRIP_C) trip(F_BT_OVER, "BT over-temperature");
  if (HAVE_EXHAUST && exhC >= EXHAUST_TRIP_C) trip(F_EXH_OVER, "exhaust over-temperature (chaff fire?)");
  if (isHeating() && !permit)
    trip(F_PERMIT, "PERMIT opened while heating (E-stop, Inkbird, bimetal, thermal fuse, chamber switch or airflow switch)");

  // K2 wanted and K1 coil seen must agree. PERMIT open drops K1 by design, so that isn't a mismatch.
  bool mismatch = k1On ? !k2Wanted : (k2Wanted && permit);
  if (!mismatch) kMismatchSince = now;
  else if (now - kMismatchSince > K_SETTLE_MS)
    trip(k1On ? F_K1_STUCK : F_K1_NOPULL, k1On ? "contactor energized but not commanded (K2 welded?)" : "contactor did not pull in");

  // SSR shorted: contactor in, heater at 0 for SSR_SHORT_WINDOW_MS, inlet still climbing.
  if (heatOut > 0 || !k1On || isnan(inletC)) { zeroSince = now; inletMinSinceZero = inletC; }
  else {
    inletMinSinceZero = fminf(inletMinSinceZero, inletC);  // fminf: a NAN start can't stick
    if (now - zeroSince > SSR_SHORT_WINDOW_MS && inletC > inletMinSinceZero + SSR_SHORT_RISE_C)
      trip(F_SSR_SHORT, "inlet rising with the heater at 0 (SSR shorted?)");
  }
  // No rise: heater >= 50 % for a minute and the inlet hasn't warmed (probe out? element open?).
  if (heatOut < 50 || isnan(inletC)) { highSince = now; inletAtHighStart = inletC; }
  else if (isnan(inletAtHighStart)) inletAtHighStart = inletC;
  else if (now - highSince > NO_RISE_WINDOW_MS && inletC < NO_RISE_BELOW_C && inletC - inletAtHighStart < NO_RISE_MIN_C)
    trip(F_NO_RISE, "no temperature rise (probe out? element open?)");
}

void clearFaults(Print* out) {  // RESET: re-evaluate; only faults whose cause is gone clear
  if (!faults) { if (out) out->println("no faults"); return; }
  uint16_t was = faults;
  faults = 0;
  checkSafety(millis());  // re-trips anything still true (state is still FAULT, so nothing heats)
  if (out) out->printf("cleared 0x%04x, still latched 0x%04x\n", was & ~faults, faults);
  if (!faults) {
    digitalWrite(PIN_FAULT_LED, LOW);
    enter(runOnNeeded(millis()) ? ST_COOL : ST_IDLE);
  }
}

const char* arm(bool fromArtisan) {  // ARM: IDLE or COOL -> PREHEAT. Returns why not, or nullptr
  if (isHeating()) return nullptr;
  if (faults) return "fault latched (RESET first)";
  if (!permit) return "PERMIT open (E-stop, Inkbird, bimetal, thermal fuse, chamber switch or airflow switch)";
  if (!zcOk()) return "no zero-cross (24 VAC off?)";
  if (isnan(inletC) || isnan(btC)) return "thermocouples not ready";
  enter(ST_PREHEAT);
  artisanLink = fromArtisan;
  lastArtisanMs = millis();
  kMismatchSince = millis();
  return nullptr;
}

void updateState(uint32_t now) {
  if (isHeating() || k1On) { hotSeen = true; lastHotMs = now; }
  uint32_t inState = now - stateSince;
  if (state == ST_IDLE && runOnNeeded(now)) enter(ST_COOL);
  else if (state == ST_PREHEAT && inState > PREHEAT_MAX_MS) { dbg("preheat time limit\n"); enter(ST_COOL); }
  else if (state == ST_ROAST && inState > ROAST_MAX_MS) { dbg("roast time limit\n"); enter(ST_COOL); }
  else if (state == ST_COOL && !runOnNeeded(now) && inState >= COOL_MIN_MS) enter(ST_IDLE);
  if (isHeating() && artisanLink && now - lastArtisanMs > COMMS_TIMEOUT_MS) { dbg("Artisan silent: COOL\n"); enter(ST_COOL); }
}

// ---------------------------------------------------------------- PID

// Physical channel (1 inlet, 2 BT, 3 exhaust) behind TC4 logical channel n, via CHAN.
int physical(int n) { return (n >= 1 && n <= 4 && sess.chan[n - 1]) ? sess.chan[n - 1] : n; }

void pidStart() {  // bumpless: integral = current output
  pid.on = true;
  pid.integ = heatOut;
  pid.out = heatOut;
  pid.lastPv = tcTemp(physical(pid.chan));
  pid.lastMs = millis();
}

void runPid(uint32_t now, float cap) {
  float pv = tcTemp(physical(pid.chan));
  float dt = (now - pid.lastMs) / 1000.0f;
  pid.lastMs = now;
  float hi = min(pid.hi, cap), lo = min(pid.lo, hi);  // the live cap always wins over PID;LIMIT
  if (isnan(pv) || dt <= 0) { pid.out = lo; pid.integ = lo; pid.lastPv = pv; return; }  // a bad probe trips anyway
  float s = sess.unitsF ? 1.8f : 1.0f;  // Artisan's gains are per degree of its display unit
  float e = (pid.svC - pv) * s;
  float d = isnan(pid.lastPv) ? 0 : -pid.kd * (pv - pid.lastPv) * s / dt;  // on the measurement: no kick on SV steps
  pid.lastPv = pv;
  float p = pid.kp * e;
  float trial = p + pid.integ + d;
  if (!((trial >= hi && e > 0) || (trial <= lo && e < 0))) pid.integ += pid.ki * e * dt;  // frozen while pinned
  pid.integ = constrain(pid.integ, lo, hi);
  pid.out = constrain(p + pid.integ + d, lo, hi);
  if (!isfinite(pid.out)) pid.out = pid.integ = 0;
}

// ---------------------------------------------------------------- control pass

void controlPass(uint32_t now) {
  readSensors(now);
  checkSafety(now);
  updateState(now);

  int target = fanCmd;  // blower: commanded, floored while heating, forced up while cooling, capped
  if (isHeating()) target = max(target, FAN_MIN);
  if (state == ST_COOL || (state == ST_FAULT && runOnNeeded(now))) target = max(target, FAN_COOL);
  target = min(target, FAN_MAX);
  if (target > fanActual) {  // soft-start from FAN_MIN, then FAN_RAMP_PCT_S; drops are immediate
    fanActual = max(fanActual, (float)FAN_MIN);
    fanActual = min((float)target, fanActual + FAN_RAMP_PCT_S * CONTROL_MS / 1000.0f);
  } else {
    fanActual = target;
  }
  setFanNow(fanActual);

  heatCap = heatLimit();
  if (pid.on && now - pid.lastMs >= pid.ctMs) runPid(now, heatCap);
  float want = pid.on ? pid.out : heatCmd;
  heatOut = isfinite(want) ? constrain(min(want, heatCap), 0.0f, 100.0f) : 0;
  setHeatNow(heatOut);
  digitalWrite(PIN_FAULT_LED, faults ? HIGH : LOW);

  static uint32_t lastLogMs = 0;
  if (logOn && now - lastLogMs >= 1000) {
    lastLogMs = now;
    dbg("%lu,%s,%.1f,%.1f,%.1f,%.1f,%.0f,%.0f,%.0f,%.1f,%d,0x%04x\n", (unsigned long)now, STATE_NAME[state], inletC, btC,
        exhC, ambC, heatOut, heatCap, fanActual, pid.svC, pid.on, faults);
  }
}

// ---------------------------------------------------------------- TC4 protocol + debug commands

struct Port { Stream* s; bool artisan; char buf[64]; uint8_t len; bool overflow; };
#if ARTISAN_ON_UART2
Port ports[] = {{&Serial2, true, {0}, 0, false}, {&Serial, false, {0}, 0, false}};
#else
Port ports[] = {{&Serial, true, {0}, 0, false}};
#endif

float toUnits(float c) { return sess.unitsF ? c * 1.8f + 32 : c; }
float fromUnits(float v) { return sess.unitsF ? (v - 32) / 1.8f : v; }
void appendTemp(char* b, size_t n, float c) {  // -1 is Artisan's "no reading"
  size_t l = strlen(b);
  if (isnan(c)) snprintf(b + l, n - l, ",-1"); else snprintf(b + l, n - l, ",%.1f", toUnits(c));
}

// READ -> "ambient,<one value per active CHAN slot>,heater%,fan%,SV". Artisan parses by position
// and strips the last two characters, so the line must end in CRLF (println).
void replyRead(Print& out) {
  char b[96] = "";
  appendTemp(b, sizeof b, ambC);
  for (int i = 0; i < 4; i++) if (sess.chan[i]) appendTemp(b, sizeof b, tcShown(sess.chan[i]));
  size_t l = strlen(b);
  snprintf(b + l, sizeof b - l, ",%d,%d,%.1f", (int)lroundf(heatOut), (int)lroundf(fanActual), toUnits(pid.svC));
  out.println(b + 1);  // skip the leading comma
}

bool parseInt(const char* s, long lo, long hi, long& v) {  // digits only: no signs, decimals or spaces
  if (!s || !*s || strlen(s) > 6) return false;
  for (const char* p = s; *p; p++) if (!isdigit((unsigned char)*p)) return false;
  long x = atol(s);
  if (x < lo || x > hi) return false;
  v = x;
  return true;
}
bool parseFloat(const char* s, float lo, float hi, float& v) {
  if (!s || !*s) return false;
  char* e;
  float x = strtof(s, &e);
  if (*e || !isfinite(x) || x < lo || x > hi) return false;
  v = x;
  return true;
}

int clampFan(long v) { return v == 0 ? 0 : constrain((int)v, FAN_MIN, FAN_MAX); }

void printStatus(Print& o) {
  o.printf("state %s for %lu s | faults 0x%04x", STATE_NAME[state], (unsigned long)((millis() - stateSince) / 1000), faults);
  for (int i = 0; i < 12; i++) if (faults & (1 << i)) o.printf(" %s", FAULT_NAME[i]);
  o.printf("\ninlet %.1f C  BT %.1f C  exhaust %.1f C%s  enclosure %.1f C\n", inletC, btC, exhC, HAVE_EXHAUST ? "" : " (not fitted)", ambC);
  o.printf("heat %.0f %% (cap %.0f %%, manual %.0f %%) | PID %s: SV %.1f C on ch %d (phys %d), kp %.3g ki %.3g kd %.3g, CT %lu ms, limit %.0f-%.0f\n",
           heatOut, heatCap, heatCmd, pid.on ? "on" : "off", pid.svC, pid.chan, physical(pid.chan), pid.kp, pid.ki, pid.kd,
           (unsigned long)pid.ctMs, pid.lo, pid.hi);
  o.printf("fan %.0f %% (cmd %d %%, min %d, max %d, cool %d)\n", fanActual, fanCmd, FAN_MIN, FAN_MAX, FAN_COOL);
  o.printf("PERMIT %s | K1 %s | K2 %s | zero-cross %s\n", permit ? "closed" : "OPEN", k1On ? "on" : "off",
           k2Wanted ? "wanted" : "off", zcOk() ? "ok" : "MISSING");
  o.printf("Artisan: CHAN %u%u%u%u, units %c, FILT %u,%u,%u,%u, heard %lu ms ago, %s\n", sess.chan[0], sess.chan[1],
           sess.chan[2], sess.chan[3], sess.unitsF ? 'F' : 'C', sess.filt[0], sess.filt[1], sess.filt[2], sess.filt[3],
           (unsigned long)(millis() - lastArtisanMs), artisanLink ? "link watched" : "link not watched");
}

void saveGains() {
  prefs.begin("roaster", false);
  prefs.putFloat("kp", pid.kp);
  prefs.putFloat("ki", pid.ki);
  prefs.putFloat("kd", pid.kd);
  prefs.putUInt("ct", pid.ctMs);
  prefs.putInt("chan", pid.chan);
  prefs.end();
}

void loadGains() {
  prefs.begin("roaster", true);
  float kp = prefs.getFloat("kp", PID_KP), ki = prefs.getFloat("ki", PID_KI), kd = prefs.getFloat("kd", PID_KD);
  uint32_t ct = prefs.getUInt("ct", PID_CT_MS);
  int ch = prefs.getInt("chan", PID_CHAN_DEFAULT);
  prefs.end();
  if (isfinite(kp) && isfinite(ki) && isfinite(kd) && kp >= 0 && ki >= 0 && kd >= 0) { pid.kp = kp; pid.ki = ki; pid.kd = kd; }
  if (ct >= 250 && ct <= 10000) pid.ctMs = ct;
  if (ch >= 1 && ch <= 4) pid.chan = ch;
}

// "PID;..." from Artisan (or "pid on" etc. on the console). Silent on the Artisan port.
void handlePid(Print* ack, char** t, int n) {
  float a, b, c;
  long x, y;
  const char* sub = n > 1 ? t[1] : "";
  if (!strcmp(sub, "ON")) { if (!pid.on) pidStart(); }
  else if (!strcmp(sub, "OFF")) { pid.on = false; heatCmd = 0; }  // as TC4: OFF also zeroes OT1
  else if (!strcmp(sub, "SV") && n > 2 && parseFloat(t[2], -100, 1000, a)) pid.svC = constrain(fromUnits(a), 0.0f, INLET_SOFT_C);
  else if (!strcmp(sub, "T") && n > 4 && parseFloat(t[2], 0, 1000, a) && parseFloat(t[3], 0, 1000, b) && parseFloat(t[4], 0, 1000, c)) {
    pid.kp = a; pid.ki = b; pid.kd = c;
  }
  else if (!strcmp(sub, "CT") && n > 2 && parseInt(t[2], 250, 10000, x)) pid.ctMs = x;
  else if (!strcmp(sub, "CHAN") && n > 2 && parseInt(t[2], 1, 4, x)) pid.chan = x;
  else if (!strcmp(sub, "LIMIT") && n > 3 && parseInt(t[2], 0, 100, x) && parseInt(t[3], 0, 100, y) && x <= y) { pid.lo = x; pid.hi = y; }
  else { if (ack) ack->println("? PID ON|OFF|SV x|T kp ki kd|CT ms|CHAN n|LIMIT lo hi"); return; }
  if (ack) ack->println("ok");
}

void handleLine(Port& p, char* line) {
  uint32_t now = millis();
  Print& o = *p.s;
  Print* ack = p.artisan ? nullptr : p.s;  // Artisan reads no reply to these: anything sent would be read as data later
  if (p.artisan) { lastArtisanMs = now; if (isHeating()) artisanLink = true; }
  for (char* c = line; *c; c++) *c = toupper((unsigned char)*c);
  char* t[8];
  int n = 0;
  for (char* s = strtok(line, ",; =\t"); s && n < 8; s = strtok(nullptr, ",; =\t")) t[n++] = s;
  if (!n) return;
  const char* k = t[0];
  long v;
  float f;

  // TC4 commands Artisan sends. Only READ, CHAN, UNITS, FILT (and STATUS) answer on the Artisan port.
  if (!strcmp(k, "READ")) replyRead(o);
  else if (!strcmp(k, "CHAN") && n > 1) {
    bool ok = strlen(t[1]) == 4;
    for (int i = 0; ok && i < 4; i++) ok = t[1][i] >= '0' && t[1][i] <= '4';
    if (ok) { for (int i = 0; i < 4; i++) sess.chan[i] = t[1][i] - '0'; sessSave(); }
    o.printf("# Active channels set to %u%u%u%u\r\n", sess.chan[0], sess.chan[1], sess.chan[2], sess.chan[3]);
  } else if (!strcmp(k, "UNITS") && n > 1) {
    if (!strcmp(t[1], "F") || !strcmp(t[1], "C")) { sess.unitsF = t[1][0] == 'F'; sessSave(); }
    o.printf("# Changed units to %c\r\n", sess.unitsF ? 'F' : 'C');
  } else if (!strcmp(k, "FILT")) {
    long x[4];
    bool ok = n >= 5;
    for (int i = 0; ok && i < 4; i++) ok = parseInt(t[i + 1], 0, 100, x[i]);
    if (ok) { for (int i = 0; i < 4; i++) sess.filt[i] = x[i]; sessSave(); }
    o.printf("# Filters set to %u,%u,%u,%u\r\n", sess.filt[0], sess.filt[1], sess.filt[2], sess.filt[3]);
  } else if (!strcmp(k, "OT1") && n > 1 && parseInt(t[1], 0, 100, v)) {
    if (!pid.on) heatCmd = v;  // ignored while the firmware PID drives the heater
    if (ack) ack->println(pid.on ? "ignored: PID on" : "ok");
  } else if ((!strcmp(k, "OT2") || !strcmp(k, "IO3") || !strcmp(k, "DCFAN")) && n > 1 && parseInt(t[1], 0, 100, v)) {
    fanCmd = clampFan(v);
    if (ack) ack->printf("fan %d %%\n", fanCmd);
  } else if (!strcmp(k, "PID") && !(n > 1 && parseFloat(t[1], 0, 1000, f) && !p.artisan)) handlePid(ack, t, n);

  // Extensions (Artisan buttons): silent on the Artisan port too.
  else if (!strcmp(k, "ARM")) { const char* why = arm(p.artisan); if (ack) ack->println(why ? why : "ok"); }
  else if (!strcmp(k, "CHARGE")) {
    if (state == ST_PREHEAT) enter(ST_ROAST);
    if (ack) ack->println(state == ST_ROAST ? "ok" : "refused: ARM first");
  } else if (!strcmp(k, "COOL")) { if (state != ST_FAULT) enter(ST_COOL); if (ack) ack->println("ok"); }
  else if (!strcmp(k, "IDLE")) {  // heat off; IDLE once cool-down is done
    if (isHeating()) enter(ST_COOL);
    else if (state == ST_COOL && !runOnNeeded(now) && now - stateSince >= COOL_MIN_MS) enter(ST_IDLE);
    if (ack) ack->println(state == ST_IDLE ? "ok" : state == ST_FAULT ? "refused: FAULT (RESET)" : "cooling first");
  } else if (!strcmp(k, "RESET")) clearFaults(ack);
  else if (!strcmp(k, "STATUS") && p.artisan) {
    o.printf("# %s faults=0x%04x permit=%d k1=%d zc=%d heat=%.0f cap=%.0f fan=%.0f\r\n", STATE_NAME[state], faults, permit,
             k1On, zcOk(), heatOut, heatCap, fanActual);
  } else if (p.artisan) {
    // unknown on the Artisan port: ignore silently
  }

  // Debug console only.
  else if (!strcmp(k, "STATUS")) printStatus(o);
  else if (!strcmp(k, "RAW")) {
    for (int i = 0; i < 3; i++)
      if (tcs[i].fitted) o.printf("TC%d raw %.2f C fault 0x%02x bad %d median %.2f\n", i + 1, tcs[i].raw, tcs[i].fault, tcs[i].bad, tcs[i].value);
    o.printf("CJ %.2f C | PERMIT pin %d, K1 pin %d, ZC pin %d (LOW = closed/on)\n", ambC, digitalRead(PIN_PERMIT),
             digitalRead(PIN_K1_SENSE), digitalRead(PIN_ZC));
  } else if (!strcmp(k, "ZC")) {
    portENTER_CRITICAL(&isrMux);
    uint32_t per = zcPeriodUs, w = zcPulseUs, cnt = zcCount;
    int64_t last = zcUs;
    portEXIT_CRITICAL(&isrMux);
    o.printf("period %lu us, pulse %lu us, %lu pulses, last %lld us ago, %s\n", (unsigned long)per, (unsigned long)w,
             (unsigned long)cnt, (long long)(esp_timer_get_time() - last), zcOk() ? "ok" : "MISSING");
  } else if (!strcmp(k, "HEAT") && n > 1 && parseInt(t[1], 0, 100, v)) {
    pid.on = false;
    heatCmd = v;
    o.printf("manual heat %ld %% (PID off; applies only in PREHEAT/ROAST, under the cap)\n", v);
  } else if (!strcmp(k, "FAN") && n > 1 && parseInt(t[1], 0, 100, v)) {
    fanCmd = clampFan(v);
    o.printf("fan %d %%\n", fanCmd);
  } else if (!strcmp(k, "PID") && n > 3) {
    float a, b, c;
    if (parseFloat(t[1], 0, 1000, a) && parseFloat(t[2], 0, 1000, b) && parseFloat(t[3], 0, 1000, c)) {
      pid.kp = a; pid.ki = b; pid.kd = c;
      o.println("ok (type save to keep)");
    } else o.println("usage: pid kp ki kd");
  } else if (!strcmp(k, "SV") && n > 1 && parseFloat(t[1], 0, INLET_SOFT_C, f)) {
    pid.svC = f;
    o.printf("SV %.1f C\n", f);
  } else if (!strcmp(k, "LOG") && n > 1 && (!strcmp(t[1], "ON") || !strcmp(t[1], "OFF"))) {
    logOn = !strcmp(t[1], "ON");
    if (logOn) o.println("ms,state,inlet_c,bt_c,exh_c,amb_c,heat_pct,cap_pct,fan_pct,sv_c,pid,faults");
  } else if (!strcmp(k, "SAVE")) {
    if (state != ST_IDLE || heatOut > 0) { o.println("refused: save only in IDLE (flash writes pause the ISRs)"); return; }
    saveGains();
    o.println("saved kp/ki/kd, CT and PID channel");
  } else if (!strcmp(k, "WDTEST")) {
    bool armedTest = state == ST_PREHEAT && !pid.on && heatCmd == 0;  // proves K2 drops, with no heat asked for
    if (!tempsCool() || !(state == ST_IDLE || armedTest)) { o.println("refused: only cold, in IDLE or in PREHEAT with heat 0 and PID off"); return; }
    o.println("hanging the loop: K2 should drop in ~0.5 s, reset in ~3 s, then FAULT RESET");
    Serial.flush();
    for (;;) {}
  } else {
    o.println("TC4: READ | CHAN ijkl | UNITS C|F | FILT a,b,c,d | OT1 n | OT2/IO3/DCFAN n | PID ON|OFF|SV x|T p i d|CT ms|CHAN n|LIMIT lo hi");
    o.println("roaster: ARM | CHARGE | COOL | IDLE | RESET | STATUS");
    o.println("console: help | status | raw | zc | heat n | fan n | pid kp ki kd | sv C | log on|off | save | wdtest");
  }
}

void pollPorts() {
  for (Port& p : ports) {
    while (p.s->available()) {
      char c = p.s->read();
      if (c == '\n') {
        if (!p.overflow && p.len) { p.buf[p.len] = 0; handleLine(p, p.buf); }
        p.len = 0;
        p.overflow = false;
      } else if (c != '\r') {
        if (p.len < sizeof p.buf - 1) p.buf[p.len++] = c; else p.overflow = true;  // over-long line: dropped whole
      }
    }
  }
}

// ---------------------------------------------------------------- main

void setup() {  // outputs first: heat off, blower full, before anything slow
  digitalWrite(PIN_HEAT_SSR, LOW);   pinMode(PIN_HEAT_SSR, OUTPUT);
  digitalWrite(PIN_HEAT_PULSE, LOW); pinMode(PIN_HEAT_PULSE, OUTPUT);
  digitalWrite(PIN_FAN_SSR, HIGH);   pinMode(PIN_FAN_SSR, OUTPUT);
  digitalWrite(PIN_FAULT_LED, LOW);  pinMode(PIN_FAULT_LED, OUTPUT);
  pinMode(PIN_ZC, INPUT);
  pinMode(PIN_PERMIT, INPUT);
  pinMode(PIN_K1_SENSE, INPUT);
  esp_task_wdt_init(WDT_TIMEOUT_S, true);
  esp_task_wdt_add(NULL);

  Serial.setTxBufferSize(1024);  // so "status" never stalls the loop long enough to drop K2
  Serial.begin(BAUD);
#if ARTISAN_ON_UART2
  Serial2.begin(BAUD, SERIAL_8N1, PIN_UART2_RX, PIN_UART2_TX);
#endif
  esp_reset_reason_t rr = esp_reset_reason();
  bool sessOk = rr != ESP_RST_POWERON && sess.magic == SESSION_MAGIC && sess.check == sessSum() && sess.unitsF <= 1;
  for (int i = 0; sessOk && i < 4; i++) sessOk = sess.chan[i] <= 4 && sess.filt[i] <= 100;
  if (!sessOk) {
    const uint8_t chan[4] = {1, 2, 0, 0};
    for (int i = 0; i < 4; i++) { sess.chan[i] = chan[i]; sess.filt[i] = 10; }
    sess.unitsF = 0;
    sessSave();
  }
  loadGains();

  SPI.begin(PIN_SCK, PIN_MISO, PIN_MOSI);
  for (Tc& t : tcs) if (t.fitted) setupTc(t);
  delay(250);  // first continuous conversion (~100 ms with the 60 Hz filter)
  esp_task_wdt_reset();
  uint32_t now = millis();
  readSensors(now);
  permit = inPermit.level = inPermit.cand = digitalRead(PIN_PERMIT) == LOW;
  k1On = inK1.level = inK1.cand = digitalRead(PIN_K1_SENSE) == LOW;
  kMismatchSince = zeroSince = highSince = stateSince = now;

  bool crashed = rr == ESP_RST_PANIC || rr == ESP_RST_INT_WDT || rr == ESP_RST_TASK_WDT || rr == ESP_RST_WDT || rr == ESP_RST_BROWNOUT;
  if (crashed) {  // could have been mid-roast: latch, and give the element its run-on
    hotSeen = true;
    lastHotMs = now;
    trip(F_RESET, "reset by watchdog, panic or brownout");
  } else if (runOnNeeded(now)) {
    enter(ST_COOL);
  }
  attachInterrupt(PIN_ZC, onZc, CHANGE);
  tick = timerBegin(0, 80, true);  // 80 MHz / 80 = 1 µs
  timerAttachInterrupt(tick, &onTick, false);  // level: 2.0.14 has no edge timer interrupts
  timerAlarmWrite(tick, TICK_US, true);
  timerAlarmEnable(tick);
  dbg("fluid-bed roaster: reset reason %d, state %s. Type 'help'.\n", (int)rr, STATE_NAME[state]);
}

void loop() {
  esp_task_wdt_reset();
  uint32_t now = millis();
  permit = readActiveLow(inPermit, now);
  k1On = readActiveLow(inK1, now);
  pollPorts();
  static uint32_t lastControlMs = 0, lastPulseMs = 0;
  now = millis();
  if (now - lastControlMs >= CONTROL_MS) { lastControlMs = now; controlPass(now); }
  portENTER_CRITICAL(&isrMux);
  heatLease = heatOut > 0 ? LEASE_TICKS : 0;
  portEXIT_CRITICAL(&isrMux);
  if (k2Wanted && now - lastPulseMs >= PULSE_MS) {  // software-toggled: a hung loop stops the edges and K2 drops
    lastPulseMs = now;
    pulseLevel = !pulseLevel;
    digitalWrite(PIN_HEAT_PULSE, pulseLevel);
  }
}
