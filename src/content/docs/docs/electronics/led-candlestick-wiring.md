---
title: 'LED Candlestick Wiring, Step by Step'
date: 2026-12-23T00:00:00.000Z
sidebar:
  order: 10
---

How to wire the [LED candlestick](/docs/electronics/led-candlestick/) on a breadboard, one hole at a time, then solder the same circuit for the lamp. It assumes you haven't used a breadboard before.

> **Status (2026-12-23):** on the breadboard, the filament flashes at power-up and the touch pad reads correctly. The brightness steps, LED current and soldered version haven't been confirmed yet. Use USB power for all of this and leave the battery unplugged until the end.

## What the circuit does

The board can't safely power the LED filament straight from one of its signal pins, so the transistor (Q1) acts as a switch. Current runs from 3.3 V, through R1, through the filament, through Q1 and to ground. A small signal from pad D2 turns Q1 on and off. The brass collar is a touch sensor on pad D7.

## What you need

- The FireBeetle, filament, 2N3904, R2 (1 kΩ) and R3 (10 kΩ) from the [parts list](/docs/electronics/led-candlestick/#parts).
- **R1: 20 Ω.** 22 Ω works just as well; both are starting points.
- A half-size breadboard (30 columns) and solid-core 22 AWG hookup wire. Stranded wire won't push into the holes, and 30 AWG is too thin to grip.
- One alligator clip lead, a multimeter and a soldering iron.

## How a breadboard works

[![Breadboard with the joined holes coloured: each long rail is one connection, and each column has two separate groups of five](/static/led-candlestick/candlestick-bb-how.svg)](/static/led-candlestick/candlestick-bb-how.svg)

- Five holes in a column (f to j, or a to e) are joined inside. Push two leads into the same group and they're connected.
- Neighbouring columns are **not** joined, and nothing crosses the trench.
- The long red (+) and blue (−) rails run the length of the board. On some boards red and blue are the other way round from the drawing, so go by the colour. On some longer boards the rails have a gap halfway.

## Which way round the parts go

[![2N3904 with its flat face toward you: emitter, base, collector from left to right. The filament tab with the hole is positive. Resistor colour bands](/static/led-candlestick/candlestick-bb-parts.svg)](/static/led-candlestick/candlestick-bb-parts.svg)

- **Transistor:** hold it with the **flat face toward you and the legs down**. Left to right, the legs are **E, B, C** (emitter, base, collector).
- **If yours is a 2N2222, read the marking.** The P2N2222A is the other way round: **C, B, E**. Turn it so its flat face points away from you and the rest of the layout stays the same. For any other version, look up its datasheet.
- **Filament:** the tab with the small hole is **+**.
- **Resistors** have no direction. If yours have five bands the colours differ, so measure each one with the meter on Ω.

## Step 1: Solder leads on

Do this with nothing plugged in.

[![FireBeetle lying with USB-C to the left. On the near edge, counting from the USB end: 3V3 is pad 2, GND is pad 4, D7 is pad 12, D2 is pad 16](/static/led-candlestick/candlestick-bb-firebeetle.svg)](/static/led-candlestick/candlestick-bb-firebeetle.svg)

1. Lay the FireBeetle parts side up with its USB-C socket to your left. The four pads are all on the edge nearest you.
2. Solder a 100 mm solid wire to each: **3V3** (red), **GND** (black), **D7** (purple) and **D2** (blue). Any colours will do if you label them. Don't fit header pins, because the board won't then fit the lamp's base.
3. Some boards are printed with the chip's own numbers: D7 is then **13** and D2 is **25**. Go by the printed label over the count.
4. Solder a 150 mm solid wire to each filament tab. Be quick, since the tabs are thin film. Mark the wire from the tab with the hole.

Then, before wiring anything else, [load the firmware](#loading-the-firmware-from-ubuntu) and unplug the board again.

### Loading the firmware from Ubuntu

Use a USB-C cable that carries data; some only charge.

1. Install the tools:

   ```bash
   sudo apt update
   sudo apt install -y git pipx
   pipx ensurepath
   pipx install platformio
   ```

2. Give yourself access to serial ports, then **log out and back in** (or reboot) so this and the new `pio` command take effect:

   ```bash
   sudo usermod -aG dialout $USER
   ```

3. Get the code:

   ```bash
   git clone --depth 1 https://github.com/tommyorndorff/extra-ransom.git
   cd extra-ransom/firmware/led-candlestick
   ```

4. Plug in the board and check that Ubuntu sees it. It should be listed as `/dev/ttyUSB0` or similar. The driver for its CH340 USB chip is already part of Ubuntu.

   ```bash
   pio device list
   ```

5. Build and load it. The first run downloads the ESP32 tools, so it takes a while. It ends with `SUCCESS`.

   ```bash
   pio run -t upload
   ```

6. Later, once the lamp is wired, watch the touch readings with `pio device monitor` (Ctrl+C to quit). They print only while the lamp is lit.

| Problem | Fix |
|---|---|
| `pio: command not found` | Open a new terminal, or run `~/.local/bin/pio`. |
| `Permission denied: '/dev/ttyUSB0'` | You haven't logged out since step 2. `groups` should list `dialout`. |
| No `/dev/ttyUSB` device | Try another cable and port, then unplug, replug and run `sudo dmesg \| tail -20`. If it mentions `brltty` taking the port, and you don't use a braille display, run `sudo apt remove brltty` and replug. |
| Loads fine, blinks once, but touch readings are always 0 | The ESP32 library is a version with a [touch bug](https://github.com/espressif/arduino-esp32/issues/13181). `platformio.ini` should say `platform = espressif32@6.5.0`; fix it and upload again. |
| It picks the wrong port | `pio run -t upload --upload-port /dev/ttyUSB0` |
| Stuck on `Connecting...` | Hold a wire between the **D5** (or **0**) pad and **GND**, tap RST, start the upload, and remove the wire once it starts writing. Tap RST again afterwards. |

## Step 2: Place the parts

Turn the breadboard so column 1 is on your left and row j is farthest from you. Keep USB **unplugged**.

[![Breadboard layout with the FireBeetle above, R1, R2, R3 and Q1 in rows f to j, the filament and the brass collar in front](/static/led-candlestick/candlestick-bb-layout.svg)](/static/led-candlestick/candlestick-bb-layout.svg)

| # | Part | One end | Other end |
|---|---|---|---|
| 1 | Q1, flat face toward you | E in **g14**, B in **g15** | C in **g16** |
| 2 | R2, 1 kΩ (brown, black, red) | **f8** | **f15** |
| 3 | R3, 10 kΩ (brown, black, orange) | **i10** | **i15** |
| 4 | Short black wire | **j10** | − rail |
| 5 | Short black wire | **j14** | − rail |
| 6 | R1, 20 Ω (red, black, black) | **h20** | **h26** |
| 7 | Short red wire | **j26** | + rail |
| 8 | Filament **−** (no hole) | **f16** | |
| 9 | Filament **+** (hole) | **f20** | |
| 10 | Wire to the collar, with the clip lead | **f5** | brass collar |
| 11 | FireBeetle **D2** | **j8** | |
| 12 | FireBeetle **D7** | **j5** | |
| 13 | FireBeetle **GND** | − rail | |
| 14 | FireBeetle **3V3** | + rail | |

Bare resistor leads mustn't touch each other. Trim them so the parts sit low.

## Step 3: Check before power

USB still unplugged, meter on continuity (the beep setting):

| Touch the probes to | Should be |
|---|---|
| + rail and − rail | **No steady beep.** If it beeps, 3.3 V is shorted to ground. Find it before plugging in. |
| Q1's left leg (E) and the − rail | Beep |
| Q1's right leg (C) and the filament's − wire | Beep |
| The collar and the FireBeetle's D7 pad | Beep |

## Step 4: Power it

1. Lay the collar on something that isn't metal, take your hands off it and plug in USB.
2. The filament **blinks once** and goes dark. That is correct: the lamp is now asleep.
3. Tap the collar: 30%, 50%, 100%, off.
4. At 100%, set the meter to DC volts and put the probes on the **two ends of R1** (columns 20 and 26). Compare with the table.

| R1 | 25 mA | 40 mA | 50 mA (limit) |
|---|---|---|---|
| **20 Ω** | 0.50 V | 0.80 V | 1.00 V |
| 22 Ω | 0.55 V | 0.88 V | 1.10 V |
| 15 Ω | 0.38 V | 0.60 V | 0.75 V |
| 10 Ω | 0.25 V | 0.40 V | 0.50 V |

Aim for the 25 to 40 mA columns. A lower reading only means a dimmer lamp, so if you like the brightness, leave it. For more light, unplug, fit a smaller R1 and measure again. Two 20 Ω resistors side by side in the same columns make 10 Ω.

## If it doesn't work

| What you see | Try |
|---|---|
| No blink at power-up | Swap the filament's two wires. Then check that Q1's flat face is toward you and the 3V3 wire is in the + rail. |
| Still no blink | With USB in, measure from the + rail to the − rail. It should read about 3.3 V. If not, the fault is the 3V3 or GND wire. |
| Lit all the time | Q1's C and E are joined somewhere, or Q1 is damaged. Check nothing bridges columns 14 and 16. |
| Blinks once, then ignores taps | Check the clip on the collar and the wire in column 5. Press the board's RST button with your hands off the collar so it learns a new baseline. |
| Changes by itself, or misses taps | Adjust `TOUCH_RATIO`, as in the [bench-test step](/docs/electronics/led-candlestick/#3-bench-test-the-electronics). |
| Anything gets hot or smells | Unplug it at once and go back to step 3. |

## Step 5: Solder it for the lamp

Once the breadboard version works, build the same connections without the breadboard. Follow the lamp's [build steps](/docs/electronics/led-candlestick/#4-build-the-top) for the order, because the wires have to go through the stem before some joints are made.

[![Soldered version: R1 in line with the filament's plus wire, R2 and R3 joined at Q1's base leg, emitter and R3 to ground, stem tube to ground, collar to D7](/static/led-candlestick/candlestick-bb-soldered.svg)](/static/led-candlestick/candlestick-bb-soldered.svg)

Unplug USB and keep the battery disconnected. **The wires have to go through the stem before they're soldered to the electronics.** Slide heat-shrink on before each joint and cover every bare leg.

1. **Filament:** swap its stiff breadboard wires for 350 mm of 30 AWG on each tab. Be quick, mark the + wire, and make sure the two joints can't touch.
2. **Collar:** solder a 350 mm wire to the inside, about 3 mm from one end. Do it away from the printed parts, because hot brass melts them.
3. **Thread it:** follow [Build the top](/docs/electronics/led-candlestick/#4-build-the-top), then run all three wires down the stem and through the cap. Don't glue yet.
4. **Test it:** use clip leads to connect the wires to the breadboard circuit (+ to column 20, − to column 16, collar to column 5). Tap RST with hands off, tap the collar, then grip the stem. If all is well, glue the top and the stem.
5. **Transistor bundle:** hold Q1 with its flat face toward you and its legs down.

   | Joint | Solder together |
   |---|---|
   | **B** (middle leg) | one end of R2 and one end of R3 |
   | **E** (left leg) | the other end of R3 and a GND wire |
   | **C** (right leg) | the filament's − wire |
   | R2's free end | the D2 wire |
   | R1, one end | the 3V3 wire |
   | R1, other end | the filament's + wire |

6. **FireBeetle:** take off the breadboard wires and solder on 3V3, GND, D7 (collar) and D2, plus a brass stem's ground wire to GND. Leave about 60 mm of slack so the base can open.
7. **Check with the meter before power:** no steady beep from 3V3 to GND, and none between Q1's neighbouring legs. The collar should beep to D7 but **not** to GND. A brass stem should beep to GND.
8. Plug in USB first. Connect the battery only once the lamp works on USB.

**With the [printed stem](/docs/electronics/led-candlestick/#optional-printed-stem):** leave out the ground wire to the stem, because plastic doesn't conduct. Everything else is the same, including the ground wire to Q1 and R3, and the brass collar still goes to D7. Three wires run up the bore: filament +, filament − and the collar wire. Without the grounded brass around it, the collar wire may sense a hand through the plastic. If gripping the stem changes the light, lower `TOUCH_RATIO` in `config.h` a little (say 0.70 to 0.60) and load the firmware again. Test this before gluing the stem in.

**Battery, last of all.** On the FireBeetle's battery socket, **−** is on the USB side and **+** is on the far side, and both are printed on the board. Hold the battery's plug up to the socket and check that its red wire lines up with +. If it doesn't, don't plug it in: reversed polarity can destroy the board.

## Sources

- Pad order, labels and battery polarity: DFRobot's pinout and dimension drawings on the [FireBeetle 2 ESP32-E wiki](https://wiki.dfrobot.com/dfr0654/) ([archive](https://web.archive.org/web/2024/https://wiki.dfrobot.com/dfr0654/)).
- 2N3904 legs (1 emitter, 2 base, 3 collector): [onsemi datasheet](https://www.onsemi.com/pdf/datasheet/2n3903-d.pdf) ([archive](https://web.archive.org/web/2024/https://www.onsemi.com/pdf/datasheet/2n3903-d.pdf)). P2N2222A (1 collector, 2 base, 3 emitter): [onsemi datasheet](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf) ([archive](https://web.archive.org/web/2024/https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf)).
- Filament polarity and the 50 mA limit: [Adafruit 6141](https://www.adafruit.com/product/6141).

<!--
provenance:
  generators:
    - public/static/led-candlestick/generate_wiring_drawings.py
-->
