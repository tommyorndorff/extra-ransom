// LED candlestick. Tap the collar: off -> 30% -> 50% -> 100% -> off. Hold it to toggle flicker.
// Off means deep sleep with the touch pad as the wake source, so there is no power switch.
#include <Arduino.h>
#include <esp_sleep.h>
#include "config.h"

RTC_DATA_ATTR static uint16_t baseline = 0;   // untouched reading; survives deep sleep
RTC_DATA_ATTR static bool flicker = false;

static const int N_LEVELS = sizeof(LEVELS) / sizeof(LEVELS[0]);
static const uint32_t PWM_MAX = (1u << PWM_BITS) - 1;
static int level = -1;                        // index into LEVELS, -1 = off
static uint32_t onSince = 0;

static void pwmBegin() {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcAttach(PIN_LED, PWM_HZ, PWM_BITS);
#else
  ledcSetup(0, PWM_HZ, PWM_BITS);
  ledcAttachPin(PIN_LED, 0);
#endif
}

static void pwmWrite(uint32_t duty) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcWrite(PIN_LED, duty);
#else
  ledcWrite(0, duty);
#endif
}

static uint16_t threshold() { return (uint16_t)(baseline * TOUCH_RATIO); }

static uint16_t readTouch() {
  uint32_t sum = 0;
  for (int i = 0; i < 4; i++) sum += touchRead(PIN_TOUCH);
  return sum / 4;
}

// Debounced: the state only flips after TOUCH_SAMPLES readings in a row agree.
static bool touched() {
  static bool state = false;
  static uint8_t run = 0;
  uint16_t v = readTouch();
  bool now = v < threshold();
  if (now != state) {
    if (++run >= TOUCH_SAMPLES) { state = now; run = 0; }
  } else {
    run = 0;
    if (!state) baseline = (baseline * 63u + v) / 64u;   // follow slow drift while untouched
  }
  return state;
}

static void waitRelease() {
  uint32_t t0 = millis();
  while (touched() && millis() - t0 < 10000) delay(POLL_MS);
}

static void touchWake() {}

static void sleepNow() {
  pwmWrite(0);
  waitRelease();
  delay(200);
  touchAttachInterrupt(PIN_TOUCH, touchWake, threshold());
  esp_sleep_enable_touchpad_wakeup();
  Serial.flush();
  esp_deep_sleep_start();
}

static int batteryMv() {
#if PIN_BATTERY_ADC >= 0
  uint32_t mv = 0;
  for (int i = 0; i < 8; i++) mv += analogReadMilliVolts(PIN_BATTERY_ADC);
  return (int)(mv / 8 * BATTERY_DIVIDER);
#else
  return 0;
#endif
}

static void blink(int n) {
  for (int i = 0; i < n; i++) {
    pwmWrite(0); delay(120);
    pwmWrite(PWM_MAX * LEVELS[0] / 100); delay(120);
  }
}

static void show() {
  static float f = 1.0f;
  static uint32_t next = 0;
  uint32_t duty = PWM_MAX * LEVELS[level] / 100;
  if (flicker) {
    if (millis() >= next) {                    // new target every 40-140 ms, eased toward
      f = 0.6f * f + 0.4f * (0.55f + random(0, 46) / 100.0f);
      next = millis() + random(40, 140);
    }
    duty = (uint32_t)(duty * f);
  }
  pwmWrite(duty);
}

void setup() {
  Serial.begin(115200);
  setCpuFrequencyMhz(80);
  pwmBegin();
  pwmWrite(0);

  bool woke = esp_sleep_get_wakeup_cause() == ESP_SLEEP_WAKEUP_TOUCHPAD;
  if (!woke || baseline == 0) {                // power-on or reset: learn the untouched reading
    delay(300);
    uint32_t sum = 0;
    for (int i = 0; i < 32; i++) { sum += touchRead(PIN_TOUCH); delay(10); }
    baseline = sum / 32;
    Serial.printf("touch baseline %u, threshold %u\n", baseline, threshold());
    blink(1);                                  // one blink = alive
    sleepNow();
  }

  int mv = batteryMv();
  if (mv > 1000 && mv < BATTERY_EMPTY_MV) {    // under 1 V = no divider on this pin; ignore
    blink(2);
    sleepNow();
  }
  level = 0;
  onSince = millis();
  show();
  waitRelease();
}

void loop() {
  static uint32_t downAt = 0;
  static bool wasDown = false, held = false;
  bool down = touched();

  if (down && !wasDown) { downAt = millis(); held = false; }
  if (down && !held && millis() - downAt >= HOLD_MS) {
    held = true;
    flicker = !flicker;
    blink(flicker ? 2 : 1);
  }
  if (!down && wasDown && !held) {
    if (++level >= N_LEVELS) sleepNow();
  }
  wasDown = down;

  if (AUTO_OFF_MIN && millis() - onSince > AUTO_OFF_MIN * 60000ul) sleepNow();
  show();

  static uint32_t lastLog = 0;
  if (millis() - lastLog > 1000) {
    lastLog = millis();
    Serial.printf("touch %u / threshold %u, level %d%%, flicker %d\n",
                  touchRead(PIN_TOUCH), threshold(), LEVELS[level], flicker);
  }
  delay(POLL_MS);
}
