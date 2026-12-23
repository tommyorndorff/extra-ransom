#pragma once
#if __has_include("local.h")
#include "local.h"
#else
#warning "include/local.h not found: building with the placeholders in local.example.h"
#include "local.example.h"
#endif

#ifdef ESP8266
#define PIN_SERVO   14    // D5
#define PIN_BUTTON  12    // D6, to GND
#else
#define PIN_SERVO   13
#define PIN_BUTTON  27    // to GND
#endif

#define HOSTNAME  "shutter"         // http://shutter.local/

// Servo angles, degrees. Find them with the web page's jog box, then set them here. The linkage
// needs 83 degrees between them; which end is larger depends on which side the servo is on.
#define ANGLE_CLOSED   48
#define ANGLE_OPEN    131
#define ANGLE_MIN      40           // the jog box can't go outside these
#define ANGLE_MAX     140

#define SERVO_MIN_US  500           // pulse widths at 0 and 180 degrees; check your servo's listing
#define SERVO_MAX_US  2500
#define STEP_MS       50            // one degree per step: 83 degrees takes about 4 s
#define SETTLE_MS     600           // hold at the end of a move before the pulses stop

// Minutes inside daylight: open this long after sunrise, close this long before sunset.
#define OPEN_AFTER_SUNRISE   15
#define CLOSE_BEFORE_SUNSET  15
