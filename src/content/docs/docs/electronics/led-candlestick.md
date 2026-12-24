---
title: 'LED Candlestick: Brass Stem, Printed Base, Touch Collar'
date: 2026-12-05T00:00:00.000Z
sidebar:
  order: 9
---

A rechargeable table lamp shaped like a chamberstick: a low dished base with a finger ring, a thin brass stem, and a 40 mm frosted "flame" at the top. Touching the short brass collar under the flame steps it through 30%, 50%, 100% and off. It is a home-made take on the "Nordic Candlestick Light" sold by several lamp shops (26 cm tall, 2000 mAh, three-step touch dimming, USB charging).

The base and the flame are printed on the P1S, the stem is a 3/8″ brass tube, and the electronics are the same FireBeetle board and LiPo cell as the [e-ink frames](/docs/electronics/eink-gift-frames/).

> **Status (2026-12-05):** designed, not yet built. The STLs are watertight and the generator's fit check passes, and the firmware compiles. Nothing has been printed, soldered or lit, so every fit and every electrical value below needs checking on the bench. See [Open questions](#open-questions).

[![Side elevation of the lamp with overall height 260, rim diameter 104, stem, 12 mm touch collar and 40 mm diffuser](/static/led-candlestick/candlestick-elevation.svg)](/static/led-candlestick/candlestick-elevation.svg)

[![Render of the assembled lamp](/static/led-candlestick/previews/assembly.png)](/static/led-candlestick/previews/assembly.png)

## Design

All sizes are millimetres. **(stated)** is from the shop listing, **(est.)** is scaled off its photos, **(chosen)** is mine.

| Item | Size | Note |
|---|---|---|
| Overall height | 260 **(stated)** | |
| Rim diameter | 104 **(est.)** | The listing says 26 × 12 cm, but in its photos the base is about 0.4 of the height. Set `BASE_D = 120` in the generator if you want the stated number. |
| Bowl (lower half of the base) | 22 tall, 85.8 foot **(est.)** | The wall leaves the floor at 45° and is vertical at the rim, so it prints without supports. |
| Cap (upper half) | 33 tall **(est.)** | A 15° cone into an R20 flare and a Ø14 neck. Printed solid, so it is also the ballast. |
| Stem | 3/8″ (9.5) brass tube, cut 178 **(chosen)** | 26 of it sits in the neck socket and 152 shows. |
| Touch collar | 12 of the same tube **(est.)** | Separated from the stem by a 1 mm printed flange. |
| Diffuser | Ø9.5 × 40 **(est.)** | 1.2 mm wall, white or natural filament. |
| Finger ring | Ø20 × 7, Ø14 hole **(est.)** | Part of the cap, sunk 3 mm into the cone so it needs no support. |

**How it differs from the bought lamp.** The original is spun or cast metal and charges on a dock or by USB. This one has a painted printed base, a real brass stem, and a USB-C socket in the bowl wall, and a printed cradle that holds the battery still. The original's light looks like a solid glowing rod; a 25 mm filament inside a 40 mm printed tube will be brighter in the middle than at the ends.

**Why only the collar is touch-sensitive.** The collar is wired to a touch pin and the stem is wired to ground. That way you can lift the lamp by its stem or ring without changing the light, as on the original.

[![Section through the base showing the bowl, the solid cap, the tube socket, the battery on its rails above the board, a screw column with its insert, and the USB window](/static/led-candlestick/candlestick-base-section.svg)](/static/led-candlestick/candlestick-base-section.svg)

[![Plan of the bowl with the board between its rails, the battery outline above it, three screw columns and the USB window](/static/led-candlestick/candlestick-base-plan.svg)](/static/led-candlestick/candlestick-base-plan.svg)

[![Section through the top of the stem: diffuser with the LED filament, brass collar with the touch wire soldered inside, coupler flange, stem tube](/static/led-candlestick/candlestick-top-detail.svg)](/static/led-candlestick/candlestick-top-detail.svg)

## Files

- STLs, in print orientation: [`bowl.stl`](/static/led-candlestick/bowl.stl), [`cap.stl`](/static/led-candlestick/cap.stl), [`diffuser.stl`](/static/led-candlestick/diffuser.stl), [`coupler.stl`](/static/led-candlestick/coupler.stl), and the optional [`stem.stl`](/static/led-candlestick/stem.stl) (see [Optional printed stem](#optional-printed-stem)).
- [`generate_candlestick.py`](/static/led-candlestick/generate_candlestick.py) writes the STLs, the previews and the drawings on this page from one parameter block. Edit it and re-run `python3 generate_candlestick.py` (needs `pip install manifold3d trimesh numpy matplotlib`). Each run checks that the parts are watertight and that the board, battery, tube and collar don't collide with the prints or each other.
- Firmware: `firmware/led-candlestick/` in the site's repository (PlatformIO).

## Parts

| Part | Qty | Source | Notes |
|---|---|---|---|
| Round brass tube, 3/8″ OD × 0.014″ wall, 12″ long | 1 | K&S Precision Metals, at hobby and hardware shops | Makes the 178 mm stem and the 12 mm collar with plenty spare. Inside diameter 8.81 mm; the printed spigots are sized to it. |
| ESP32 board with LiPo charger and USB-C | 1 | [DFRobot FireBeetle 2 ESP32-E (DFR0654)](https://www.dfrobot.com/product-2195.html) | 60 × 25.4 mm, no headers soldered. Also at [Mouser (426-DFR0654)](https://www.mouser.com/en/ProductDetail/DFRobot/DFR0654); don't order the -F version, which has headers and won't fit the bowl. |
| LiPo pouch cell, 3.7 V, 2000 mAh, 10 × 34 × 50 mm | 1 | [Soldered 333433](https://www.mouser.com/ProductDetail/392-333433) (Mouser 392-333433; "103450", **with protection circuit**, JST-PH 2 mm lead) | **Check the lead polarity against the FireBeetle's socket before plugging in.** The datasheet doesn't give it. |
| LED filament, 3 V, 25 mm, warm white, single-ended | 1 | [Adafruit 6141](https://www.adafruit.com/product/6141) | Both leads at one end; the one with the small hole is the anode. Buy a spare. |
| NPN transistor, 2N3904 (or PN2222A) | 1 | [Mouser 512-2N3904BU](https://mou.sr/4jKqIdR) (bulk, TO-92) | Q1. Buy a few. A **P2N2222A** has its emitter and collector legs swapped; see the [wiring page](/docs/electronics/led-candlestick-wiring/). |
| Resistors, ¼ W | | | R1 20 Ω or 22 Ω to start (have 10 Ω, 15 Ω and 33 Ω to hand), R2 1 kΩ, R3 10 kΩ. |
| Wire-wrap wire, 30 AWG, three colours | about 1.5 m | | Four runs of about 350 mm up the stem. |
| M3 heat-set inserts, 5 mm long or shorter | 3 | | 4.0 mm holes in the cap. |
| M3 × 25 socket-head cap screws | 3 | | Up through the bowl's columns. |
| Filament | about 150 g | | Base: PETG or PLA. Diffuser: white or natural. Coupler: black. |
| Foam tape 1 mm, heat-shrink, 5-minute epoxy, CA glue, four stick-on bumpers | | | |
| Filler primer and paint | | | See [Finish](#finish). |

## Tools

Bambu P1S, soldering iron (also sets the inserts), multimeter, razor saw or fine hacksaw and a printed V-block, a flat file, 400 and 600 grit paper, a drill press (optional, for squaring the tube ends), a 2.5 mm hex key, a breadboard for the bench test, and a computer with PlatformIO.

## Printing

| Part | Orientation | Settings |
|---|---|---|
| `cap` | Flat underside on the bed | 0.12 mm layers so the 15° cone steps less. 4 walls, 100% infill for weight (68 cm³, about 86 g in PETG). No supports. |
| `bowl` | Floor on the bed | 0.2 mm layers, 4 walls. No supports; the USB window bridges 13 mm. |
| `diffuser` | Closed end on the bed | White or natural, 0.12 mm layers, 5 mm brim, slow outer wall. It is 58 mm tall on a 9.5 mm footprint. Print two. |
| `coupler` | Flange on the bed | Black. Print a few. |
| `stem` (optional) | Standing on its end | 0.12 mm layers, 6+ walls (the wall is 3 mm, make it solid), 5 mm brim, slow. 179 mm tall on a 9.5 mm footprint, so keep the print area draught-free. Replaces the brass tube and the coupler. |

[![Bowl cut in half along its length: the USB-C slot at the left end, the battery cradle's side wall and end stops, and a screw column](/static/led-candlestick/previews/bowl_section.png)](/static/led-candlestick/previews/bowl_section.png)

[![Exploded render of the base: bowl with the board, battery lifted, cap above](/static/led-candlestick/previews/base_exploded.png)](/static/led-candlestick/previews/base_exploded.png)

## Wiring

**New to breadboards?** [LED Candlestick Wiring, Step by Step](/docs/electronics/led-candlestick-wiring/) shows the same circuit hole by hole, with the transistor's legs, the board's pads and what to measure.

[![Wiring diagram: 3V3 through R1 to the filament, transistor Q1 switching its cathode to ground from GPIO25 through R2, R3 from base to ground, GPIO13 to the collar, ground to the stem](/static/led-candlestick/candlestick-wiring.svg)](/static/led-candlestick/candlestick-wiring.svg)

| From | To |
|---|---|
| 3V3 | R1, then the filament's anode (the lead with the hole) |
| Filament cathode | Q1 collector |
| GPIO25 (pad marked D2 or 25) | R2 (1 kΩ), then Q1 base |
| Q1 base | R3 (10 kΩ) to GND |
| Q1 emitter | GND |
| GPIO13 (pad marked D7 or 13, touch channel T4) | the brass collar |
| GND | the stem tube |

Both pins are set in `firmware/led-candlestick/include/config.h`.

## Build steps

### 1. Print and check the fits

1. Print all four parts. Clean the first layer's flare off the cap's underside groove and the bowl's lip.
2. Push the bowl and cap together dry. The lip should drop into the groove with the rims flush.
3. Try a tube offcut in the neck socket (9.7 mm hole) and the diffuser and coupler spigots in the tube (8.69 mm spigots in an 8.81 mm bore). They should slide in by hand without wobble. If not, change `TUBE_SOCKET_CLR` or `SPIGOT_CLR` and reprint the small part.
4. Set the three inserts in the cap's underside with the soldering iron, flush or a hair below the surface. Screw the halves together with the M3 × 25s to check, then take them apart.

### 2. Cut the brass

1. Mark **178 mm** and **12 mm** on the tube. Cut each a little long with the razor saw in a V-block. Don't use a pinch-type tubing cutter: it rolls the wall inward and the spigots won't go in.
2. File the ends square and to length. Chucking the tube lightly in the drill press and bringing a file up to the spinning end squares it quickly; pad the jaws with tape, since the wall is 0.36 mm.
3. Deburr inside and out. The two ends that face each other across the coupler flange are the ones that show.
4. Brush both pieces lengthwise with 400 and then 600 grit.

### 3. Bench-test the electronics

Do this on a breadboard before anything is glued.

1. Flash the firmware: `cd firmware/led-candlestick && pio run -t upload`.
2. Wire the circuit above with R1 = 20 Ω or 22 Ω ([hole-by-hole layout](/docs/electronics/led-candlestick-wiring/)). Clip the touch wire to the loose collar and lay it on the bench.
3. Plug in USB with your hands off the collar. The filament blinks once (it has taken its touch baseline) and goes dark.
4. Tap the collar: 30%, 50%, 100%, off. Hold it for 1.5 s to toggle the candle flicker (two blinks on, one blink off).
5. At 100%, measure the voltage across R1 and divide by its resistance. Aim for **25 to 40 mA** and never more than 50 mA. If it is low, go down to 15 Ω or 10 Ω.
6. Open `pio device monitor` and note the touch reading untouched and touched. If taps are missed or it triggers by itself, change `TOUCH_RATIO` in `config.h`.

### 4. Build the top

1. Solder a 350 mm wire to each filament lead and sleeve the joints with heat-shrink. Mark the anode wire.
2. Solder a 350 mm touch wire to the **inside** of the collar, about 3 mm from one end. Flux it and keep the blob small.
3. Push the filament, tip first, up through the diffuser's bore and into the cavity, leaving its wires hanging out of the nose.
4. Feed the touch wire through the slot in the spigot, into the bore and out of the nose. Slide the collar onto the spigot, soldered end last, taking up the slack until it seats against the diffuser's shoulder.
5. Thread all three wires through the coupler, flange first, and glue the coupler onto the nose with a drop of CA. The flange should sit tight under the collar.
6. Connect it to the breadboard again and check the light and the touch still work.

### 5. Stem and cap

1. Solder a 120 mm ground wire to the inside of the stem tube at its bottom end.
2. Thread the three wires from the top down through the stem and press the coupler's spigot into the tube. Check the collar, flange and stem line up, then fix the spigot with a drop of CA.
3. Feed all four wires through the cap's socket and out of the hole in its underside. Dry-fit the stem and sight it from two sides for plumb.
4. Finish the cap and bowl now if you are painting them (see [Finish](#finish)), with the socket masked.
5. Glue the stem into the socket with 5-minute epoxy, a thin smear on the bottom 20 mm of the tube. Stand it upright and check plumb until it sets.

### 6. Base

1. Solder R2 and R3 to Q1's legs, and R1 in line with the anode wire, as a small free-standing bundle. Sleeve everything in heat-shrink.
2. Solder the wires to the FireBeetle's pads: 3V3, GND (three wires share it: emitter, R3 and stem), GPIO25 and GPIO13. Leave about 60 mm of slack between the cap and the board so the base can be opened.
3. Stick the FireBeetle to the bowl floor between the rails with foam tape, parts up, with its USB-C socket in the window and its far end against the end stop. Plug a cable in to check it reaches.
4. Drop the battery into the cradle (the printed walls either side and at both ends; it should go in by hand with about 0.3 mm to spare) with its lead toward the board. Stick a 2 mm foam pad on top of it, since the cap's underside is 2 mm above the battery and will squeeze the pad, so the cell can't rattle or lift. Tuck the transistor bundle beside the board.
5. With your hands off the collar, plug in the battery. One blink.
6. Close the base without pinching wires and fit the three screws from below. Stick on the bumpers.

## Optional printed stem

For a lamp with no brass, print `stem.stl` instead of cutting the tube. It has the brass tube's 9.525 mm outside diameter, so the neck socket, collar and diffuser are unchanged; inside is a 3.6 mm bore for the wires, leaving a wall about 3 mm thick. Its 179 mm replaces both the 178 mm tube and the coupler (the diffuser's nose glues into a 6.2 mm counterbore, 7 mm deep, at the top, and the collar sits on the stem's top edge where the coupler's flange was).

- In the build steps, skip the coupler (step 4.5), the ground wire ("Stem and cap", step 1) and the CA on the coupler's spigot. Glue the diffuser's nose into the stem's top counterbore instead and feed the three wires down the bore. The stem is no longer grounded, so check the touch readings and adjust `TOUCH_RATIO`.
- The first version had a 6.2 mm bore along its whole length, a 1.66 mm wall that slicers print as two separate thin perimeters, and it came out floppy. The bore is now 3.6 mm (the wires only need about 3), so the wall is thick enough for seven or eight perimeters that fuse into one solid section. The outside diameter can't grow without changing the socket and collar, so this is about as stiff as a printed 9.5 mm stem gets. It will still flex more than brass: print in PETG or ASA (not PLA), set the slicer to at least 6 walls (or 100% infill), and add a brim. Check it's straight before gluing it into the socket.
- If it's still too bendy, use a stiffer filament (PETG-CF or ASA-CF) or glue a 3 mm carbon-fibre rod down the bore beside the wires.
- Finish it like the base (filler primer, then metallic paint). It won't pass for brass up close.
- The generator's fit check covers it (no collision with the cap, collar or diffuser).

## Finish

- **Brass stem and collar:** leave them brushed and wax them, or spray a thin clear lacquer. Bare brass will tarnish where it's handled.
- **Base, to match the gold lamp in the photo:** sand the cone's layer steps, spray filler primer, sand to 400, repeat until the steps are gone, then a metallic brass spray. Painted plastic will not match real brass exactly.
- **Base, the easier option:** matte black or white, as two of the shop's colours are. Flat paint hides what's left of the layer lines.
- Touch works through a thin clear coat, but check the readings afterwards and adjust `TOUCH_RATIO` if needed.

## Using it

- Tap the collar to step through 30%, 50%, 100% and off. Hold for 1.5 s to toggle flicker.
- Off is deep sleep; there is no power switch. It also switches off by itself after 8 hours.
- Charge through the USB-C window. The lamp works while charging.
- Two blinks and then dark means the battery is below 3.3 V.
- If touch stops responding after a change of surroundings, unplug and replug the battery (or press the board's reset) with hands off the collar so it takes a new baseline.

## Open questions

- **Nothing is built yet.** Fits, clearances and print quality are all untested.
- **Rim diameter:** 104 mm from the photos against the listing's 12 cm.
- **LED current:** the filament's forward voltage is near the 3.3 V rail, so R1 has to be found by measurement. If it is still dim with 10 Ω, feed the anode from the board's VCC pin instead and start again at 47 Ω; the brightness will then fall a little as the battery runs down.
- **Filament through the bore:** the diffuser's bore is 4 mm. The maker's datasheet gives the filament as 1.7 ± 1 mm across, so the body should pass, but it doesn't give the width of the two tabs. If they won't pass, raise `BORE_D` (up to about 4.6).
- **Touch through a grounded stem:** the touch wire runs 180 mm inside a grounded tube next to the PWM'd LED wires. That adds capacitance and maybe noise. If the readings are poor, twist the two LED wires together, or disconnect the stem's ground wire (the stem will then be slightly touch-sensitive too).
- **Battery plug (likely clash):** DFRobot's dimension drawing puts the battery socket on a long edge, about 10.6 to 18.6 mm from the USB end, with the plug leaving sideways. The bowl's rail on that side starts 12.5 mm from the USB end, so it probably blocks the plug. Check with the board in the printed bowl; the fix is to cut that rail back, or to start it later with `RAIL_X` and reprint.
- **USB-C window:** tightened after the first print from 13 × 7.5 to an 11.5 × 6.0 mm slot with round ends, centred on the connector (1 mm tape under a 1.6 mm board). It leaves about 1.3 mm either way around the 9 × 3.3 mm socket, and a cable's moulded head is often 10 to 12 mm wide, so measure yours with calipers and set `USB_W` / `USB_H` before printing again.
- **Battery cradle:** the walls leave 0.3 mm around the 10 × 34 × 50 mm cell (`CRADLE_CLR`). Real pouch cells swell and vary by a millimetre or two; if yours won't drop in, raise `CRADLE_CLR`.
- **Battery sense pin:** GPIO34, through two 1 MΩ resistors, confirmed on DFRobot's schematic (v1.0) but not yet read on a real board.
- **Run time:** about 30 hours at 100% and more at 30% is arithmetic (2000 mAh over roughly 35 mA for the LED plus 30 mA for the ESP32 at 80 MHz), not a measurement.
- **Even glow:** if the ends of the diffuser look dark, try a thicker wall, a wrap of baking paper inside, or sanding the outside.

## Sources

- Product listing read on 2026-12-05 (retail page, given as text): `https://restaurant.lighting/products/nordic-candlestick-light`. Stated there: 26 × 12 cm, 2000 mAh, 10 to 16 hours, warm light, dimming at 30% / 50% / 100%, USB rechargeable. Shape and proportions are scaled from its photos.
- FireBeetle 2 ESP32-E: [DFRobot wiki](https://wiki.dfrobot.com/dfr0654/) ([archive](https://web.archive.org/web/2024/https://wiki.dfrobot.com/dfr0654/)).
- LED filament: Adafruit's product page says to power it at 3 V with the anode at the end with the small hole; a reseller's listing for the cool-white version gives a 50 mA limit with a resistor.

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, est., chosen]
  generators:
    - public/static/led-candlestick/generate_candlestick.py
  notes: |
    (stated) = from the shop listing. (est.) = scaled from the listing's photos, taking the 260 mm height as the reference. (chosen) = picked for this build. The tube ID assumes K&S 3/8 in x 0.014 in wall; the part was not measured.
-->
