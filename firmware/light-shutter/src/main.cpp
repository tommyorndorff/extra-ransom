// Grow-light shutter. Open while the sun is up, closed otherwise. If the clock has never been set
// it stays closed. A button or the web page overrides until the next sunrise or sunset.
#include <Arduino.h>
#include <EEPROM.h>
#include <time.h>
#ifdef ESP8266
#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>
#include <ESP8266mDNS.h>
#include <Servo.h>
ESP8266WebServer server(80);
#else
#include <WiFi.h>
#include <WebServer.h>
#include <ESPmDNS.h>
#include <ESP32Servo.h>
WebServer server(80);
#endif
#include "config.h"
#include "solar.h"

static_assert(ANGLE_CLOSED >= ANGLE_MIN && ANGLE_CLOSED <= ANGLE_MAX, "ANGLE_CLOSED out of range");
static_assert(ANGLE_OPEN >= ANGLE_MIN && ANGLE_OPEN <= ANGLE_MAX, "ANGLE_OPEN out of range");

static Servo servo;
static int angle = ANGLE_CLOSED;    // last angle sent; kept in flash so a reboot doesn't make it jump
static int target = ANGLE_CLOSED;
static bool moving = false;
static uint32_t stepAt = 0;

enum Override { AUTO, FORCE_OPEN, FORCE_CLOSED, JOG };
static Override override_ = AUTO;
static bool lastSun = false;

static const uint8_t MAGIC = 0xA7;

static void loadAngle() {
  EEPROM.begin(4);
  int a = EEPROM.read(1);
  if (EEPROM.read(0) == MAGIC && a >= ANGLE_MIN && a <= ANGLE_MAX) angle = a;
  target = angle;
}

static void saveAngle() {
  EEPROM.write(0, MAGIC);
  EEPROM.write(1, (uint8_t)angle);
  EEPROM.commit();
}

static bool clockSet() { return time(nullptr) > 1700000000; }

static void moveTo(int a) {
  a = constrain(a, ANGLE_MIN, ANGLE_MAX);
  if (a == target) return;
  target = a;
  Serial.printf("move %d -> %d\n", angle, target);
}

// One degree every STEP_MS, then stop the pulses so the servo doesn't buzz all day.
static void runServo() {
  uint32_t now = millis();
  if (!moving) {
    if (angle == target) return;
    servo.attach(PIN_SERVO, SERVO_MIN_US, SERVO_MAX_US);
    servo.write(angle);
    moving = true;
    stepAt = now + STEP_MS;
    return;
  }
  if ((int32_t)(now - stepAt) < 0) return;
  if (angle != target) {
    angle += target > angle ? 1 : -1;
    servo.write(angle);
    stepAt = now + (angle == target ? SETTLE_MS : STEP_MS);
    return;
  }
  servo.detach();
  moving = false;
  saveAngle();
}

static void applySchedule() {
  bool sun = clockSet() && sunIsUp(time(nullptr), LATITUDE, LONGITUDE, OPEN_AFTER_SUNRISE, CLOSE_BEFORE_SUNSET);
  if (sun != lastSun) {             // the next sunrise or sunset ends an override
    lastSun = sun;
    override_ = AUTO;
  }
  if (override_ == JOG) return;
  bool open = override_ == FORCE_OPEN || (override_ == AUTO && sun);
  moveTo(open ? ANGLE_OPEN : ANGLE_CLOSED);
}

static bool isOpen() { return abs(target - ANGLE_OPEN) < abs(target - ANGLE_CLOSED); }

static void readButton() {
  static bool stable = true, last = true;
  static uint32_t since = 0;
  bool v = digitalRead(PIN_BUTTON);
  if (v != last) { last = v; since = millis(); }
  if (v != stable && millis() - since > 40) {
    stable = v;
    if (!v) override_ = isOpen() ? FORCE_CLOSED : FORCE_OPEN;
  }
}

static String hhmm(double utcMinutes) {
  time_t now = time(nullptr);
  time_t t = now - now % 86400 + (time_t)(utcMinutes * 60);
  char b[8];
  strftime(b, sizeof b, "%H:%M", localtime(&t));
  return b;
}

static void page() {
  String h = F("<!doctype html><meta name=viewport content='width=device-width'><title>Shutter</title>"
               "<style>body{font:18px sans-serif;max-width:24em;margin:2em auto;padding:0 1em}"
               "button,input{font:inherit;padding:.6em 1em;margin:.2em 0}</style><h1>Shutter</h1><p>");
  static const char* const MODES[] = {"automatic", "held open", "held closed", "jogging"};
  h += isOpen() ? F("Open") : F("Closed");
  h += String(" (") + MODES[override_] + "), servo at " + angle + "&deg;.<p>";
  if (clockSet()) {
    SunTimes s = sunTimes(time(nullptr), LATITUDE, LONGITUDE);
    h += "Opens " + hhmm(s.noon - s.halfDay + OPEN_AFTER_SUNRISE) + ", closes " + hhmm(s.noon + s.halfDay - CLOSE_BEFORE_SUNSET) + ".";
  } else {
    h += F("Clock not set yet, so staying closed.");
  }
  h += F("<form method=post action=/set><button name=m value=open>Open</button> "
         "<button name=m value=close>Close</button> <button name=m value=auto>Automatic</button></form>"
         "<form method=post action=/set>Jog to <input name=a type=number min=");
  h += String(ANGLE_MIN) + " max=" + ANGLE_MAX + " value=" + angle + "> <button name=m value=jog>Go</button></form>";
  server.send(200, "text/html", h);
}

static void set() {
  String m = server.arg("m");
  if (m == "open") override_ = FORCE_OPEN;
  else if (m == "close") override_ = FORCE_CLOSED;
  else if (m == "auto") override_ = AUTO;
  else if (m == "jog") { override_ = JOG; moveTo(server.arg("a").toInt()); }
  else { server.send(400, "text/plain", "bad mode"); return; }
  applySchedule();
  server.sendHeader("Location", "/");
  server.send(303);
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_BUTTON, INPUT_PULLUP);
  loadAngle();
  WiFi.mode(WIFI_STA);
  WiFi.hostname(HOSTNAME);
  WiFi.setAutoReconnect(true);
  WiFi.begin(WIFI_SSID, WIFI_PASS);      // not waited for: the button works without a network
#ifdef ESP8266
  configTime(TIME_ZONE, "pool.ntp.org", "time.nist.gov");
#else
  configTzTime(TIME_ZONE, "pool.ntp.org", "time.nist.gov");
#endif
  server.on("/", HTTP_GET, page);
  server.on("/set", HTTP_POST, set);
  server.begin();
}

void loop() {
  static uint32_t checkAt = 0;
  static bool mdns = false;
  if (!mdns && WiFi.status() == WL_CONNECTED) {
    mdns = MDNS.begin(HOSTNAME);
    Serial.printf("http://%s.local/ or http://%s/\n", HOSTNAME, WiFi.localIP().toString().c_str());
  }
#ifdef ESP8266
  if (mdns) MDNS.update();
#endif
  server.handleClient();
  readButton();
  if ((int32_t)(millis() - checkAt) >= 0) {
    checkAt = millis() + 250;
    applySchedule();
  }
  runServo();
  delay(2);
}
