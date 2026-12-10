---
title: 'FreshRoast SR800 Upgrades: Extension Tube, Quieter Fan, ESP32 Control'
sidebar:
  order: 25
---

A plan for improving the FreshRoast SR800 (120 V) that roasts the coffee here today, while the [DIY fluid-bed roaster](/docs/coffee-roasting/fluid-bed-roaster/) remains unbuilt. Three things are on the list: a taller chamber (an extension tube) so the chaff has somewhere to go and the fan and heat can run lower late in the roast, less fan noise, and later, ESP32 control of the heater and fan under Artisan. The page is deliberately a measure-first plan. Research on this roaster was thin, so most of what follows is a list of things to measure, with blank tables to fill in at the bench.

> **Status (2026-12-09):** designed, not built. Nothing has been opened, measured or bought. The SR800's internals are unknown. There is deliberately no schematic, pin map, firmware or drawing here: the control design is a second pass, after the roaster has been opened and the [teardown record](#teardown-record) filled in. Prices in the [bill of materials](#bill-of-materials-draft) were checked on 2026-12-09; the custom glass tube could not be priced.

Evidence tags used on this page: **(stated)** a maker's or vendor's own figure; **(derived)** calculated from other numbers on the page; **(est.)** engineering judgement; **(SR500)** from a teardown of the older SR500, not confirmed for the SR800; **(unverified)** seen only in a search-result snippet, page not read. A number with no tag is a measurement or fact from this site's own logs.

## What is known about the SR800

| Item | Value | Source |
|---|---|---|
| Supply | 120 V | the SR800 as sold in the US |
| Power | 1750 W | retailer listings **(unverified)** |
| Practical batch | 220 g, the one logged roast | [2026-07-05 Honduras roast](/docs/coffee-roasting/2026-07-05-honduras-finca-el-conejo-catuai-organic/) |
| Probe | one 1.5 × 100 mm K-type in a 1/8 NPT compression fitting, read by a Phidget VINT hub and TMP1101 input | [equipment list](/docs/coffee-roasting/) |
| Noise | about 75-80 dB | one review site **(unverified)** |

The one logged roast showed three problems. It ran too dark, chaff matted at the top of the chamber and did not pass into the lid (a chaff collector extension is already on order), and the bean probe read negative after the charge and spiked for the first three minutes.

What is not known, and what this page therefore treats as unknown:

- Every chamber and chaff collector dimension.
- The heater arrangement: how many coils, and their resistance.
- The fan type (AC or DC), how it is powered, and its intake path.
- Which protection devices are fitted, their ratings and where they sit.
- Joint and glass temperatures at any point in a roast.
- Whether anyone has documented a DIY SR800 extension tube, a noise fix, or an ESP32 or Artisan control build for this roaster. No such write-up was found.

## Order of work

1. **Outside measurements and a noise baseline.** Calipers and a sound meter; nothing is opened.
2. **Bean probe.** The cheapest improvement, and every later step depends on a bean temperature that can be trusted.
3. **Extension tube.**
4. **Teardown record.** Open the base, record, close it again. Nothing is changed.
5. **Control design,** as a later and separate change, from the teardown answers.

Steps 1 to 3 need no opening of the base and give the most benefit for the least risk: the mains wiring, the heater and the stock protection are untouched, and the roaster can be put back to stock at any point. Control is last because it is the only step that can make the roaster less safe than it is now, and because its design depends entirely on facts that are not known until step 4.

## Measure first (outside)

Do this unplugged and cold, with calipers. Record to the nearest 0.1 mm where the caliper allows. The tube design in the [extension tube section](#extension-tube) is parametric on these numbers; none are assumed.

| Item | What to measure | Value |
|---|---|---|
| Chamber | outside diameter, top | to measure |
| Chamber | outside diameter, bottom | to measure |
| Chamber | inside diameter, top and bottom | to measure |
| Chamber | wall thickness | to measure |
| Chamber | overall height, and whether the bore tapers | to measure |
| Base seat | how the chamber seats on the base (rim, step, gasket), diameter and depth | to measure |
| Chaff collector | lower lip outside and inside diameter | to measure |
| Chaff collector | depth the lip enters the chamber, or overlap | to measure |
| Seals | how each joint seats, and the cross-section of any seal | to measure |
| Stack | height from the base seat to the underside of the collector | to measure |

The chaff collector extension on order (see the Honduras log) changes the collector's lower lip. Measure the collector actually in use when the tube is built, and design the tube around that one.

Take the noise baseline now, so it is on record before anything changes. The method is in [Noise](#noise).

## Bean probe

The logged roast shows the problem: after the charge the bean probe went negative, then spiked to 350-370°F twice, too fast to be real bean-mass heating. Two likely causes are on record, neither confirmed.

- **Polarity.** A Home-Barista thread on a probe in an SR800 reports a user's negative readings suspected to be reversed polarity **(unverified)**: [thermocouple probe in SR800](https://www.home-barista.com/roasting/thermocouple-probe-in-sr800-t91623.html). Check the probe's connections against the TMP1101's channel markings, and confirm by warming the tip in a hand and watching the sign.
- **Placement.** The same thread reports that a probe near the chaff collector read the collector, not the beans, and that a 200 mm probe pushed into the bean mass works and is just long enough with the OEM tube **(unverified)**. The existing 100 mm probe is likely too short once a tube is added **(est.)**.

The probe's entry point and length are derived from the measured stack height, not stated: once the stack row of the table above is filled in, the probe has to reach the bean mass with its tip clear of the collector, and the fitting has to enter below the point where the tube joins. Do not drill the chamber glass. Keep the probe's present entry point if a longer probe from there still reaches the beans; if it does not, the alternative the thread describes is a long probe from the top, down into the bean mass. The choice waits on the measurements.

Check the thermocouple connection and seating before the next roast either way, as the Honduras log already says.

## Extension tube

### What an extension does and does not do

Sweet Maria's, which sells Fresh Roast's own glass extension tube for the SR540 and SR800, says it does not increase batch size, that it allows lower fan and heat settings late in the roast, and that overfilling can plug the chaff basket and cause a chaff fire **(unverified)**: [Sweet Maria's listing](https://www.sweetmarias.com/products/freshroast-coffee-roaster-glass-extension-tube-sr800). One Home-Barista owner reports the roaster is much quieter at the lower fan speed an extended chamber allows, and that first crack is easier to hear **(unverified)** (see [Noise](#noise)). A tube is therefore a way to give the beans and chaff more room, not a way to roast a bigger batch. Keep the batch at 220 g or less **(est.)**.

### Commercial references

| Product | Detail | Source |
|---|---|---|
| Fresh Roast glass extension tube, SR540/SR800 | $79.00 **(stated)** at [Burman Coffee](https://burmancoffee.com/product/accessories/roaster-parts/freshroast-sr-540-800-extension-tube/), whose page gives no dimensions. Other listings describe it as 10.25″ tall with high-temperature silicone base bands and a double-lip mid seal **(unverified)** | [Sweet Maria's](https://www.sweetmarias.com/products/freshroast-coffee-roaster-glass-extension-tube-sr800), [MoreBeer](https://morebeer.com/products/glass-extension-tube-fresh-roast-coffee-roasters-sr540-sr800) |
| Razzo Roasting chambers | 9.5″ and 12″ versions; no dimensions found | **(unverified)** |
| Home Roasting Supplies | lists Fresh Roast extension tubes and, separately, replacement silicone bands for them at $8.00; no dimensions or temperature rating found | [Home Roasting Supplies](https://homeroastingsupplies.com/products/sr800-and-sr540-extension-tube) **(unverified)** |

The OEM tube may well cost less than a custom-cut borosilicate tube plus joints, and buying it is a legitimate outcome of the measuring step. On 2026-12-09 no US supplier was found selling single cut-to-length pieces of borosilicate tube in this size range, so the custom tube is a quote from a scientific glassblower or a tubing distributor, and the comparison waits on that quote. No stock-chamber diameters, no documented DIY SR800 tube and no joint temperatures were found, so the design below is built from the owner's own measurements.

### Geometry

The extension sits between the stock chamber and the chaff collector. Three rules fix its shape:

- **Lower end:** reproduces the seat the chaff collector presents to the chamber rim, so the tube sits on the stock chamber the way the collector does.
- **Upper end:** reproduces the chamber rim, so the stock chaff collector fits on the tube unchanged.
- **Bore:** the tube's inner diameter matches the measured chamber inner diameter, so the air column has no step. A step is a place for chaff to catch.

Length is **(est.)**, anchored on the OEM tube's 10.25″ **(unverified)**. Start from that figure, and let the measured stack height, the collector clearance and the probe length decide whether to go shorter. A taller column also needs a longer probe, so settle length and probe together.

### Materials

First choice is borosilicate glass cut and fire-polished by the supplier, so the cut ends are not sharp and are less likely to start a crack. Second choice is stainless tube, which loses the view of the beans but is robust.

Do not use any of these in the hot air path:

- Any thermoplastic or 3D-printed part.
- Soda-lime glass: jars, bottles, and lamp chimneys of unknown glass.
- Galvanised or plated tube.
- Foam, rubber or neoprene gaskets.
- Adhesive tapes as a seal.

### Joints

The OEM tube uses high-temperature silicone bands at its base and a double-lip seal at its middle **(unverified)**. A DIY tube can use the same kind of part. The silicone's rating must be read from the part's own datasheet and must exceed the measured joint temperature with margin. No joint temperature is quoted here because none was found: measure the stock chamber's joints and glass surface first, as the first test below, with a surface thermocouple.

| Location | Temperature, hot empty | Temperature, full batch |
|---|---|---|
| Glass surface, mid-chamber | to measure | to measure |
| Glass surface, near top | to measure | to measure |
| Chamber to base joint | to measure | to measure |
| Collector to chamber joint | to measure | to measure |

### Test sequence

Run these in order; do not move on until each passes. Stop at once if any stop condition appears.

1. **Cold, air only.** Fan on, heat off, no beans. Check the stack seats squarely, nothing rattles, nothing leaks at the joints, and the tube does not walk. Stop if any joint is loose or the stack tilts.
2. **Hot and empty.** Heat on, no beans, while logging joint and glass surface temperatures. Compare each with the rating of the part at that joint. Stop if any part approaches its rating, if a seal softens or smells, or if the glass shows a crack or chip.
3. **Half batch.** About 110 g **(est.)**, attended. Watch that the chaff leaves the beans and reaches the collector rather than matting. Stop if chaff packs against the collector.
4. **Full batch.** The usual 220 g, attended. Check the collector afterwards for how much chaff is in it and whether the bean mass reached the top.

Empty the chaff collector after every roast.

## Noise

Plausible sources, by judgement **(est.)**: the blower itself, air turbulence in the intake, and the base and table resonating. The one published figure is about 75-80 dB from a review site **(unverified)**. An owner in a [Home-Barista thread](https://www.home-barista.com/roasting/is-fresh-roast-sr-800-extremely-loud-t73668.html) reports the roaster is much quieter at the lower fan speed an extended chamber allows, and that first crack is easier to hear **(unverified)**. No SR800-specific muffler or enclosure write-up was found.

### Measuring

Use the same method before and after every change. A-weighted, fast response, 1 m from the roaster at a fixed height and position, in the same room with the same door and window state, at each fan setting. A phone app is only indicative; use it for comparison, not as an absolute figure. Measure with the fan running and the heat off if the roaster allows it (the cool cycle), so the test does not need beans in the chamber.

| Fan setting | dBA before | dBA after |
|---|---|---|
| lowest | to measure | to measure |
| mid | to measure | to measure |
| highest | to measure | to measure |
| ambient (roaster off) | to measure | to measure |

### Interventions, least to most invasive

1. **Run the fan lower.** With the stock controls this is within what the roaster is designed to do, and it is the only fix an owner reports. The tube is what makes it practical late in the roast. The hazard of low fan with heat applies once the stock control is replaced, and that is what the interlocks in [ESP32 control](#esp32-control-what-the-teardown-decides) are for.
2. **An isolation pad under the base,** to stop the table acting as a sounding board. Keep it away from vents and anything that could get hot.
3. **Move the roaster** off resonant or reflective surfaces.
4. **A free-standing baffle** that deflects sound without enclosing the roaster.
5. **Intake ducting or a muffler,** only after the teardown has identified where the intake is and how air reaches it.
6. **Fan-speed control** as part of the later control change.
7. **Replace the blower,** last, and only with the teardown's fan answers in hand.

### Must not

- No restricted intake: the fan must get its full free air.
- No enclosure that traps heat or recirculates exhaust.
- No foam or fabric where chaff or hot air can reach it.

Crack audibility is part of the goal: a change that makes the roaster quieter but hides first crack is not an improvement.

## Teardown record

This is a record, not a repair. Opening the base is the first step that exposes mains wiring, and it may affect any warranty.

Rules for the whole teardown:

- Unplugged, and never powered while the case is open.
- Discharge any filter capacitor through a resistor before touching the board.
- Photograph every board and connector before disturbing anything, and again after.
- Heater resistance is measured at the element terminals inside. The SR800's controls are electronic, so measuring at the plug tells you nothing.

The SR500 column is for comparison only. Every entry in it is **(SR500)** from the [roastgeek SR500 teardown](https://www.roastgeek.com/wordpress/tag/teardown) ([archive](https://web.archive.org/web/2024/https://www.roastgeek.com/wordpress/tag/teardown)) and is not confirmed for the SR800.

| Item | What to record | SR500 for comparison | SR800 (to fill in) | What it decides |
|---|---|---|---|---|
| Nameplate | voltage, current, power as printed | about 1520 W measured at 120 V **(SR500)** | to measure | real current, and the rating the heater control must carry |
| Heater | number of coils and any taps; cold resistance of each, at the element terminals | a main outer coil plus a small centre coil that is always on **(SR500)** | to measure | real wattage and current; whether the fan supply comes off a heater coil |
| Fan motor | label, AC or DC, how it is fed | DC blower fed about 20 V DC from the centre coil through a bridge rectifier and a capacitor on the motor **(SR500)** | to measure | whether the fan can be driven independently of the heater at all |
| Thermal fuse | marking, rating, where it sits in the circuit | ThermoDisc Microtemp G4A01216C, 216 °C, one-shot **(SR500)** | to measure | what stays in series with the heater |
| Bimetal switch | marking, rating, where it sits | Klixon YS10, 150 °C **(SR500)** | to measure | same |
| Temperature sensor | type and location | an NTC on the heater housing **(SR500)** | to measure | whether the stock sensor can be reused or must be added to |
| Power board | triac and optoisolator part numbers, any zero-cross circuit, board markings | BTA08 and BTA16 triacs, MOC3043 optoisolator **(SR500)** | to measure | whether the stock power stage can be driven by an ESP32 |
| Fan-speed control | how the fan setting reaches the board | a fan-speed pot on connector JP2 **(SR500)** | to measure | where a controller can inject a fan command |
| Logic board | microcontroller marking, how knobs and buttons reach it | a separate Atmel logic board **(SR500)** | to measure | keep or replace the stock board |
| Air intake | location, path, any filter | not recorded | to measure | feeds the [noise](#noise) section |

Record the board markings you cannot read as photographs, not guesses.

## ESP32 control: what the teardown decides

This section is a decision tree and a set of fixed rules. It contains no pin map or wiring, because there is nothing yet to wire to.

### Prior work, and how little of it applies

- **SR500:** the same roastgeek author rebuilt an SR500 with an Arduino, an H11AA1 zero-cross detector, two Q4015L5 triacs driven by MOC3052 optoisolators, and moved the fan to a separate 25 VAC transformer **(SR500)**. That is a useful pattern, not a recipe for the SR800.
- **SR800:** no SR800 teardown and no open-source SR800 ESP32 or Artisan build was found. [Artisan's machine list](https://docs.artisan.tools/desktop/machines/) names only the SR900 among Fresh Roast machines.
- **Other roasters on ESP32:** a [coffee4randy ESP32 roaster](https://sites.google.com/view/coffee4randy/roaster/esp32) ([archive](https://web.archive.org/web/2024/https://sites.google.com/view/coffee4randy/roaster/esp32)) uses an ESP32, a MAX6675, an SSR on PWM and the TC4 protocol to Artisan over USB serial or Bluetooth, and notes the loop has to answer inside Artisan's serial timeout. A [Hackaday.io automated roaster](https://hackaday.io/project/186852-automated-coffee-bean-roaster) ([archive](https://web.archive.org/web/2024/https://hackaday.io/project/186852-automated-coffee-bean-roaster)) uses an ESP32 and an SSR, forces the fan to full and stops if heat is on without fan, and checks for over-temperature. The [hottop-sidecar firmware](https://github.com/lerebel103/hottop-sidecar-firmware) keeps the stock board, adds a hardware watchdog and a thermocouple cut-off, and its author warns of fire risk. None is an SR800.
- **Commercial:** RoastLink CORE, a WiFi dual-probe controller aimed at the SR800 and SR540, was listed as a preorder at around $290 and described as beta **(unverified)**. It is an alternative to building any of this, and worth a look before committing to a custom controller.

### Decision tree, keyed on the teardown

Read the teardown record top to bottom. The first question that is not yet answered is the one that blocks the design.

1. **Is the fan independent of the heater?** If the blower runs from its own supply or its own winding, the fan can be controlled on its own. If it runs from a rectified tap off a heater coil, as on the SR500 **(SR500)**, then the fan and that coil are one circuit: the fan cannot run without that coil heating, and changing the fan speed changes that coil's heat. A controller that needs heat fully off with the fan on, or a fan it can set freely, would first have to move the fan to its own supply, as the SR500 author did. That is the single most consequential unknown.
2. **Is the fan DC or AC?** DC: PWM from a separate supply, the SR500 author's route. AC: phase control.
3. **Keep the stock board or replace it?** Keeping it means injecting commands where the stock knobs do. Replacing it means taking over the power stage entirely, which makes the fixed rules below the only protection besides the stock devices.
4. **What current does the heater draw?** Measured resistance gives the real current (derived from the record), which sizes the switching device.

| Teardown answer | What it points to |
|---|---|
| Fan fed from a heater coil tap, no independent supply | Decide first whether the fan moves to its own supply; until it does, only the main coil can be switched and the fan cannot be set independently |
| Fan on its own supply, DC | PWM or voltage control of the fan from a separate supply |
| Fan on its own supply, AC | Phase control of the fan |
| Heater on a triac with a zero-cross stage | Burst-fire the heater as the fluid-bed design does, sized from the measured current |
| Stock logic board present and driveable | Inject at the stock control points and keep the board |
| Stock logic board not usable | Replace it, and rely on the fixed rules and the stock protection |
| Stock sensor on the heater housing | Keep it as a stock protection input |

### Fixed rules, whatever the answers

- **Every stock over-temperature device stays in series with the heater.** On the SR500 that is a thermal fuse and a bimetal switch **(SR500)**; on the SR800 it is whatever the teardown finds. None is removed, bypassed or relocated.
- **No heat without the fan proven running.** Proven means measured, not commanded.
- **A minimum fan for any heat,** set from measurement and not from a guess.
- **Latched over-temperature trips** on the bean and air probes. A trip stays tripped until a person resets it.
- **A watchdog.** If the control loop stops, heat goes off.
- **Loss of Artisan communication forces cool-down.**
- **Reset state is heat off and fan on.** The hardware must default to that when the ESP32 resets, is flashing, or loses power.
- **One over-temperature cut-out that does not depend on the ESP32.** In addition to the stock devices, an independent device watches the air temperature.

Firmware is not the safety system, as on the [fluid-bed page](/docs/coffee-roasting/fluid-bed-roaster/#safety). A firmware trip is a convenience; the protection that matters is the hardware that works when the firmware does not.

### Firmware, later

The firmware would be a port of `firmware/fluid-bed-roaster/`, not new code. Nothing is written here. From reading that firmware's README and `config.h`:

- **Carries over:** the state machine and fault latch; the MAX31856 thermocouple path; the TC4 serial parser for Artisan, with its `READ`, `CHAN`, `UNITS`, `FILT`, `OT1`, `OT2` and `PID` commands and the `ARM`, `CHARGE`, `COOL`, `IDLE`, `RESET` and `STATUS` actions; the PID loop; the burst-fire heater window; the comms timeout that forces cool-down; the watchdog.
- **Re-derived for the SR800:** the pin map; the drivers for whatever the heater and fan stages turn out to be; every threshold in `config.h` (fan limits, the fan-to-heat cap, over-temperature trips, the no-rise and shorted-output windows, PID gains); the heater and fan timing for a 120 V machine with a different heater and blower (the fluid-bed design is 240 V); and the hardware fail-safe state, which on the fluid-bed design holds the blower on when the ESP32 resets and would need its own answer here.
- **Not applicable:** the fluid-bed's 24 VAC safety chain, contactor and airflow switch. The SR800's equivalent is whatever the teardown shows it already has, plus the one independent cut-out above.

Artisan would see this as a TC4 machine, alongside or instead of the Phidget path. Artisan's own machine list only covers the SR900, so expect to configure it as a generic TC4 device.

## Bill of materials (draft)

Prices in USD, checked 2026-12-09, before tax and shipping. **†** marks a price seen only in a search result, because the retailer's page would not load. Nothing here has been bought. Control parts are not priced at all until the teardown says what is needed.

### Measuring and test

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| Digital caliper, 6″ | 1 | iGaging IP54, 0–6″ | $46.49† | for the outside measurements |
| Sound level meter | 1 | TOPTES TS-501B, 30–130 dB, A-weighted | $29.99† | for the noise table |
| K-type bead thermocouple | 2 | [Adafruit #270](https://www.adafruit.com/product/270), glass braid, 1 m | $19.90 | $9.95 each; good to 500 °C **(stated)**. Taped to the glass and a joint for the temperature table; the TMP1101 has spare channels |
| Polyimide (Kapton) tape | 1 | [Uline S-11730](https://www.uline.com/Product/Detail/S-11730/High-Temperature-Tape/Kapton-Tape-1-Mil-1-x-36-yds), 1 mil, 1″ × 36 yd | $42.00 | rated to 500 °F (260 °C) **(stated)**; holds the bead probes. A shorter roll would do; none was priced |

**Measuring and test subtotal: $138.38**, of which $76.48 is from search results only.

### Probe parts

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| K-type probe, 1/16″ × 8″ (203 mm), ungrounded, stainless sheath | 1 | [Omega TJ36-CASS-116U-8](https://zotsupply.com/Omega-CASS-116U-8) | $77.36 | rated to 920 °C **(stated)**. The compression fitting already on hand is for 1/16″ probes. Buy only after the stack height confirms 200 mm is the right length |

**Probe subtotal: $77.36.**

### Tube parts

Two routes. Only the first could be priced.

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| OEM glass extension tube | 1 | [Fresh Roast SR540/SR800 extension tube](https://burmancoffee.com/product/accessories/roaster-parts/freshroast-sr-540-800-extension-tube/) | $79.00 | Burman Coffee; the same price appeared at MoreBeer and Sweet Maria's† |
| Custom borosilicate tube, cut to length, ends fire-polished | 1 | quote from a scientific glassblower or tubing distributor | not priced | no single-piece supplier found; diameter, wall and length come from the measurements |
| Silicone bands for the joints | 1 set | Home Roasting Supplies, SR540/800 extension tube silicone bands | $8.00† | made for the OEM tube; temperature rating not stated, so check it against the measured joint temperature |
| Silicone strip, for a seat or gasket | 1 | [McMaster-Carr 8622K51](https://www.mcmaster.com/product/8622K51/), 1/2″ × 10′ × 1/32″ | not priced | rated −100 to 500 °F **(stated)**; the price would not load |

**Tube subtotal: $79.00 for the OEM route.** The custom route is not priced.

### Noise parts

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| Rubber-cork anti-vibration pad, 12″ × 12″ × 7/8″ | 1 | [Bluefin VPRC 1200](https://www.supplyhouse.com/Bluefin-VPRC-1200-Rubber-Cork-Anti-Vibration-Pad-12-x-12-x-7-8) | $10.18† | under the base; not foam |

**Noise subtotal: $10.18.**

**Total with the OEM tube: $304.92**, of which $86.66 is from search results only. The calipers, sound meter and tape are general shop tools and may already be on hand.

### Control (after teardown)

Part categories only, with no prices until the teardown decides what is needed:

- An ESP32 board and thermocouple amplifiers, as on the fluid-bed design.
- A power switching stage for the heater, sized from the measured current.
- A fan drive stage matching the fan type found in the teardown, and a separate fan supply if the stock one is tied to a heater coil.
- A zero-cross detector, if the heater stage needs one.
- An independent over-temperature cut-out for the air path.
- Fuses and an enclosure, with strain relief and mains-rated terminals.
- A USB serial or Bluetooth link to Artisan.

## Safety

This is a mains appliance that heats a combustible material in a glass chamber with a blower behind it. None of the changes here are listed or approved by Fresh Roast.

- **Mains and stored charge.** Unplug before opening anything. A filter capacitor can hold charge after unplugging; discharge it through a resistor and confirm with a meter before touching the board.
- **Never bypass stock protection.** Whatever thermal fuse, bimetal switch or sensor the roaster has stays as it is. A one-shot fuse that has blown means something was already wrong; replace it with the same part, do not jumper it.
- **Chaff fire and overfilling.** Overfilling can plug the chaff basket and cause a chaff fire **(unverified)**. Keep the batch at or below the stock batch, empty the collector after every roast, and never leave the roaster running unattended.
- **Glass.** Handle borosilicate with care; chips and scratches start cracks. Do not use glass of unknown type in the hot path. Wear safety glasses when cutting or fitting, and replace any piece that is chipped or crazed.
- **Ventilation and fire.** Roast where smoke is vented outdoors, keep an extinguisher in reach, and keep the roaster on a non-combustible surface.
- **Hot parts.** The chamber, tube and collector stay hot after a roast.
- **Warranty.** Opening the case or modifying the roaster may void it.
- **The firmware is not the safety system.** See [the control rules](#fixed-rules-whatever-the-answers).

## Verify before trusting it

In this order. Each stage adds one change, and nothing goes on to the next until the current one passes. Record the numbers in the tables above.

1. **Outside measurements** are filled in, and the noise baseline is on record.
2. **Bean probe:** polarity checked; at room temperature the reading is plausible; warming the tip in a hand raises it; the tip sits in the bean mass and clear of the collector.
3. **Joint and glass temperatures** are measured on the stock chamber, hot and empty and with a batch, and each silicone or seal part chosen has a datasheet rating above its joint's measured temperature with margin.
4. **Tube:** the four test stages above pass in order.
5. **Noise:** the table is repeated after each intervention, with the same method.
6. **Teardown:** every row filled in, with photographs. No change to the roaster is made at this stage.
7. **Control:** nothing is built until the decision tree has an answer for every row, and the fixed rules can be met in hardware.

## Open questions

- **Everything about the SR800's internals** is unknown until the teardown record is filled in. The SR500 column is comparison only.
- **Chamber and collector dimensions,** and therefore the tube's bore and ends.
- **Joint and glass temperatures,** and so which silicone parts and which glass are acceptable.
- **Whether the OEM tube is the better buy** once the custom tube and its joints are priced.
- **Probe length and entry point** once the stack height is known.
- **The SR800's power:** 1750 W is a retailer listing **(unverified)** and the SR500 measured about 1520 W at 120 V **(SR500)**; neither is the SR800's measured figure.
- **Fan arrangement:** whether the blower is fed from a heater coil, and so whether it can run without heat.
- **Where the intake is,** and so which noise interventions are possible.
- **Artisan:** how a TC4-style device sits alongside the Phidget path for an SR800.
- **Forum claims** about the probe, the noise and the tube rest on search snippets and need checking against the owner's own roaster.

## Sources

- **SR500 teardown and rebuild:** [roastgeek](https://www.roastgeek.com/wordpress/tag/teardown) ([archive](https://web.archive.org/web/2024/https://www.roastgeek.com/wordpress/tag/teardown)); opened and read. Every **(SR500)** figure comes from here.
- **ESP32 roaster builds on other machines:** [coffee4randy](https://sites.google.com/view/coffee4randy/roaster/esp32) ([archive](https://web.archive.org/web/2024/https://sites.google.com/view/coffee4randy/roaster/esp32)), [Hackaday.io](https://hackaday.io/project/186852-automated-coffee-bean-roaster) ([archive](https://web.archive.org/web/2024/https://hackaday.io/project/186852-automated-coffee-bean-roaster)) and [hottop-sidecar-firmware](https://github.com/lerebel103/hottop-sidecar-firmware); all opened.
- **Artisan machine list:** [Artisan docs](https://docs.artisan.tools/desktop/machines/); opened.
- **Extension tubes:** [Sweet Maria's](https://www.sweetmarias.com/products/freshroast-coffee-roaster-glass-extension-tube-sr800), [MoreBeer](https://morebeer.com/products/glass-extension-tube-fresh-roast-coffee-roasters-sr540-sr800) and [Home Roasting Supplies](https://homeroastingsupplies.com/products/sr800-and-sr540-extension-tube); search snippets only **(unverified)**. Razzo Roasting's chambers and RoastLink CORE are known from snippets only.
- **Noise and bean probe:** two Home-Barista threads, [noise](https://www.home-barista.com/roasting/is-fresh-roast-sr-800-extremely-loud-t73668.html) and [probe](https://www.home-barista.com/roasting/thermocouple-probe-in-sr800-t91623.html); search snippets only **(unverified)**. The site returns 403 to automated clients.
- **This site:** the [Honduras roast log](/docs/coffee-roasting/2026-07-05-honduras-finca-el-conejo-catuai-organic/) (batch size, the chaff note, the probe glitch), the [equipment list](/docs/coffee-roasting/) (probe and fitting), the [fluid-bed roaster page](/docs/coffee-roasting/fluid-bed-roaster/), and `firmware/fluid-bed-roaster/` (README and `include/config.h`) for what a later port would reuse. Roast logging is covered in [Logging Roasts](/docs/coffee-roasting/logging-roasts/).

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, derived, est., SR500, unverified]
  generators: none
  firmware:
    - planned port of firmware/fluid-bed-roaster/ (not started; second pass after the teardown record is filled in)
  sources:
    opened_and_read:
      - https://www.roastgeek.com/wordpress/tag/teardown (SR500 teardown and rebuild)
      - https://sites.google.com/view/coffee4randy/roaster/esp32
      - https://hackaday.io/project/186852-automated-coffee-bean-roaster
      - https://github.com/lerebel103/hottop-sidecar-firmware
      - https://docs.artisan.tools/desktop/machines/
    search_snippet_only:
      - https://www.sweetmarias.com/products/freshroast-coffee-roaster-glass-extension-tube-sr800
      - https://morebeer.com/products/glass-extension-tube-fresh-roast-coffee-roasters-sr540-sr800
      - https://homeroastingsupplies.com/products/sr800-and-sr540-extension-tube
      - https://www.home-barista.com/roasting/is-fresh-roast-sr-800-extremely-loud-t73668.html
      - https://www.home-barista.com/roasting/thermocouple-probe-in-sr800-t91623.html
      - Razzo Roasting 9.5 in and 12 in chambers; RoastLink CORE; SR800 1750 W retailer listing; 75-80 dB review figure
  notes: |
    (stated) = a maker's or vendor's own figure. (derived) = calculated from other numbers on the page.
    (est.) = engineering judgement. (SR500) = from the SR500 teardown, not confirmed for the SR800.
    (unverified) = seen only in a search-result snippet, page not read.
    No SR800 dimension, temperature, resistance, internal part number or pin appears on this page; blank tables are filled from the owner's measurements.
    BOM prices checked 2026-12-09; a dagger marks a price seen only in a search result. Keep the table rows summing to the printed subtotals.
-->
