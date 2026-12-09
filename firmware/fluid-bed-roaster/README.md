# Fluid-bed roaster firmware

PlatformIO / Arduino firmware for the fluid-bed coffee roaster controller: ESP32 DevKit + two MAX31856 thermocouple boards (a third optional) + two SSRs (zero-cross for the heater, random turn-on for the blower), with Artisan connected over the TC4 serial protocol. Parts, wiring, the hardware safety chain, Artisan setup and the bench checks are on the site page: https://www.extra-ransom.net/docs/coffee-roasting/fluid-bed-roaster/ (`src/content/docs/docs/coffee-roasting/fluid-bed-roaster.md`).

```bash
pio run -t upload     # build and flash (mains OFF: the blower SSR input floats ON while flashing)
pio device monitor    # 115200 baud debug console; type "help"
```

Pins, limits and tuning are in `include/config.h`; `HAVE_EXHAUST = true` adds the third thermocouple, and `FAN_MAX` caps the oversized blower. Artisan talks on UART2 (an FTDI Friend on GPIO16/17) using `READ`, `CHAN`, `UNITS`, `FILT`, `OT1`, `OT2`/`IO3`/`DCFAN` and `PID;…`, plus `ARM`, `CHARGE`, `COOL`, `IDLE`, `RESET` and `STATUS` from Artisan buttons. The USB console adds `status`, `raw`, `zc`, `heat n`, `fan n`, `pid kp ki kd`, `sv C`, `log on|off`, `save` and `wdtest`.

The firmware is not the safety system. The E-stop, Inkbird limit, bimetal, thermal fuse, chamber switch and airflow switch drop the contactor without it.

Status: compiles; not yet run on hardware.
