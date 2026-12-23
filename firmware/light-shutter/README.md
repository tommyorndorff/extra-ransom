# Grow-light shutter firmware

PlatformIO / Arduino firmware for the motorized window shutter: one hobby servo on an ESP32 DevKit. The build is on the site page (`src/content/docs/docs/hydroponics/light-shutter.md`).

## What it does

- Opens 15 minutes after sunrise and closes 15 minutes before sunset, worked out on the board from the time (NTP) and your latitude and longitude.
- Stays closed until the clock has been set once. If Wi-Fi drops later it keeps going on its own clock.
- A button, or the page at `http://shutter.local/`, overrides until the next sunrise or sunset. The page also jogs the servo to an angle.
- Moves one degree every 50 ms, then stops the pulses so the servo goes quiet. The last angle is saved in flash so a reboot doesn't make it jump.

The web page has no password. Keep it on your home network and don't forward a port to it.

## Build

```bash
cp include/local.example.h include/local.h    # then fill in Wi-Fi, latitude, longitude, time zone
pio run -t upload
pio device monitor
```

`include/local.h` is git-ignored. Pins, angles and offsets are in `include/config.h`.

| | ESP32 |
|---|---|
| Servo signal | GPIO13 |
| Button to GND | GPIO27 |

## Test

`solar.h` is plain C++ and runs on a computer:

```bash
c++ -std=c++17 -I include test/solar_test.cpp -o /tmp/solar_test && /tmp/solar_test
```

The firmware compiles and the sun-time test passes. None of it has run on hardware.
