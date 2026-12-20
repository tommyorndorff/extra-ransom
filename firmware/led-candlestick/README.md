# LED candlestick firmware

PlatformIO / Arduino firmware for the LED candlestick lamp: a DFRobot FireBeetle 2 ESP32-E, one 3 V LED filament switched by a transistor, and a brass collar on a touch pin. Parts, drawings and build steps are on the site page (`src/content/docs/docs/electronics/led-candlestick.md`); the printed parts come from `public/static/led-candlestick/generate_candlestick.py`.

## What it does

- A tap on the collar steps through 30%, 50%, 100% and off (`LEVELS` in `include/config.h`).
- Holding the collar for 1.5 s toggles a candle flicker. Two blinks mean on, one means off.
- Off is deep sleep with the touch pad as the wake source. It also switches off after 8 hours.
- At power-on or reset it reads the untouched pad for a baseline, blinks once and sleeps. Keep your hands off the collar while it does.
- If the battery reads below 3.3 V on wake it blinks twice and goes back to sleep.

## Wiring (ESP32 GPIO numbers)

| GPIO | To |
|---|---|
| 25 | 1 kΩ to the base of a 2N3904; 10 kΩ from base to GND; emitter to GND; collector to the filament's cathode |
| 13 (touch T4) | the brass collar |
| 3V3 | through R1 (start at 22 Ω) to the filament's anode |
| GND | the stem tube |

## Build and tune

```bash
pio run -t upload
pio device monitor     # prints the touch reading and threshold once a second while lit
```

Set `TOUCH_RATIO` from the readings in the monitor: the touched reading has to fall below baseline × ratio. This has been compiled but not run on hardware.
