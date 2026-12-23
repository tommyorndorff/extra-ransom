---
title: 'Motorized Grow-Light Shutter (ESP32)'
date: 2026-12-23T00:00:00.000Z
sidebar:
  order: 32
  label: Motorized Light Shutter
---

A louvered wooden shutter for the grow-room window. It closes before sunset, so the grow lights don't shine at the neighbors, and opens after sunrise to let the daylight in. One hobby servo turns all the slats, and an ESP32 works out sunrise and sunset by itself.

> **Status (2026-12-23):** designed, not yet built. The window size is a placeholder: **measure yours before cutting anything.** The firmware compiles and its sunrise math is tested, but nothing has been cut, printed or run on hardware.

[![Side section of the shutter closed, with lapped slats, and open, with the slats level](/static/hydroponics/shutter-section.svg)](/static/hydroponics/shutter-section.svg)

## The short version

- **There are two ways to build it.** The easier one is a [store-bought blind with a DIY servo](#store-bought-blind-diy-servo), which is what I plan to do first. The rest of the page is the wooden shutter, which blocks more light: its slats lap by about ½″ and close against stops.
- **The electronics and firmware are the same** for both.
- **It runs on an ESP32 dev board**, which I already have.
- **It follows the sun, not the grow lights.** Once it's dark out it is shut, whether the lights are on or not, so there is nothing to wire to the lights.
- **The wooden shutter should cost about $80–120** (est.), mostly wood, servo and power supply.

At 14–16 hours a day the lights have to run after dark in winter: a December day is only about 10 hours long at mid-US latitudes. Setting the light timer to start near dawn puts all the dark hours in the evening, instead of also lighting the window at 4 am. Daylight through the window is a bonus, so don't cut the [light schedule](/docs/hydroponics/garage-grow-setup/) because of it.

## Numbers

For a 30″ × 36″ window opening. All of it comes from the [drawing script](#files), so change `OPEN_W` and `OPEN_H` there and re-run it for your window.

| Item | Size |
|---|---|
| Box, outside | 32″ × 38″, 4½″ deep |
| Box, inside | 30½″ × 36½″ (¼″ past the opening on every side) |
| Slats | 12, each 3½″ × ⅜″ × 30⅛″ |
| Pivot spacing | 2.98″ (2.977) |
| Lap when closed | 9/16″ |
| Slat angle when closed | 7° off vertical |
| Turn from closed to open | 83° |
| Space needed beside the box for the servo | 59 mm (2⅜″) |
| Turning effort | About 2 kg·cm (est.); 6 with a 3× allowance for warped slats |
| Servo | 19 kg·cm at 5 V (seller's figure) |

Over 36″ wide, the script stops and asks for two boxes. Each would need its own servo.

[![The shutter from the room: 12 slats, centre tilt bar and servo on the right](/static/hydroponics/shutter-front.svg)](/static/hydroponics/shutter-front.svg)

### How it keeps light in

- The box mounts **over** the opening, flat on the wall or casing, with foam tape behind it.
- Closed, each slat lies on the next, and stop strips cover the top and bottom.
- Black brush strip on the side boards fills the 3/16″ gap at the slat ends.
- The box's inside, the slat edges and the lapped ½″ are painted flat black. The rest of the slats are white, which bounces some light back at the plants.
- The tilt bar's weight pulls the slats **closed**, not open.

It should end up dim, not photographic-darkroom black. The goal is no visible glare from outside.

[![Two closed slats at the sill, showing the 9/16 inch lap, pivot spacing and stop strip](/static/hydroponics/shutter-lap.svg)](/static/hydroponics/shutter-lap.svg)

## Parts

Prices are estimates, not checked listings.

| Part | Qty | Notes | Price (est.) |
|---|---|---|---|
| Poplar, ¾″ × 4½″ | about 12 ft | The box | $25 |
| Poplar or basswood, ⅜″ × 3½″ | 12 at 30⅛″ | Straight grain matters most here. Buy ⅜″ stock, or resaw 5/4. | $30 |
| Strip wood | | Stops, tilt bar, cleats: see the cut list | $5 |
| Metal dowel pins, 3/16″ × 1½″ | 23 | Slat pivots. The driven slat needs only one. | $8 |
| Small screw eyes | 24 | Two per slat, linked | $4 |
| Adhesive brush strip, black, ¼″ pile | 7 ft | Sold as weatherstrip | $6 |
| Closed-cell foam tape, ½″ wide | 12 ft | Behind the box | $5 |
| 20 kg·cm metal-gear servo, 180°, 25-tooth (DS3218 type) | 1 | Several makers use this name, so go by the listing's numbers. | $15 |
| Round aluminium 25T servo horn, M3 holes | 1 | | $4 |
| 5 V supply, 4 A or more, UL or ETL listed | 1 | | $12 |
| ESP32 dev board | 1 | On hand | $0 |
| 1000 µF 10 V capacitor, 3 A inline fuse, push button, wire | | | $6 |
| M3 × 20 screws and nuts (2), M3 flat-head screws (2), M4 × 12 screws and nuts (4), #6 × ¾″ screws (4) | | Shoe, coupler, servo, bracket | $4 |

### Cut list

| Part | Qty | Thick × wide × long |
|---|---|---|
| Stiles (sides) | 2 | ¾″ × 4½″ × 36½″ |
| Head and sill | 2 | ¾″ × 4½″ × 32″ |
| Slats | 12 | ⅜″ × 3½″ × 30⅛″ |
| Tilt bar | 1 | ½″ × ¾″ × 33⅜″ |
| Stop strips | 2 | ½″ × ¾″ × 30½″ |
| Wall cleats | 2 | ¾″ × 1½″ × 30″ |

### Option: ¼″ plywood slats

Scrap ¼″ plywood can replace the ⅜″ solid slats. It won't cup, though a strip can still bow along its length. The box's stiles stay ¾″: the pivot holes go ⅝″ into them and they carry the servo.

| | ⅜″ poplar (as drawn) | ¼″ plywood |
|---|---|---|
| Weight of 12 slats | 8 lb | About 5½ lb (est.) |
| Sag across 30″ when level | About 0.01″ (est.) | About 1/16″ (est.) |
| Lap when closed | 9/16″ | About ½″ |
| Pivots | 3/16″ pins in drilled ends | Printed end caps with a built-in pin; the ply is too thin to drill for the pins |

- Cut 12 strips, 3½″ × 30⅛″, with the **face grain running lengthwise**. Cross-grain strips sag noticeably more.
- Use the same plywood for all 12 and measure it with calipers. "¼″" is often nearer 0.2″, and the caps and the servo shoe have to fit it.
- Sight down each strip and reject any that aren't straight.
- Paint both faces and every edge.
- You need 23 end caps, plus the servo shoe on the driven slat. **The caps aren't designed yet**, and the shoe has to be regenerated for the thinner slat, so don't print the shoe linked below for this version. The drawings and cut list still show ⅜″ slats.

### Printed parts

Print in PETG with 5 walls, as exported, no supports.

- [`shutter_shoe.stl`](/static/woodworking-3d/shutter_shoe.stl): slips over the end of the driven slat, with a shaft that goes through the stile.
- [`shutter_coupler.stl`](/static/woodworking-3d/shutter_coupler.stl): joins that shaft to the servo horn.
- [`shutter_bracket.stl`](/static/woodworking-3d/shutter_bracket.stl): holds the servo on the outside of the box.

**Measure the servo and horn first.** The horn's 14 mm hole circle and the 18 mm from the servo's mounting ears to the horn's face are estimates. Change `HORN_BC` and `FLANGE_TO_HORN` to match yours and re-run both scripts.

[![Servo drive cut through the pivot: slat, shoe, shaft through the stile, coupler, horn, servo and bracket](/static/hydroponics/shutter-drive.svg)](/static/hydroponics/shutter-drive.svg)

## Build the shutter

1. **Measure.** Take the opening's width and height in three places. Check for a crank, latch or trim that sticks out past the wall: the open slats come within ½″ of the wall plane. Check there's 2⅜″ of free wall beside the box.
2. **Cut the slats** and leave them stacked with spacers for a few days. Reject any that bow or twist more than about 1/16″.
3. **Drill the slat ends.** One 3/16″ hole, ¾″ deep, centred in each end. Use a drill-press jig so they are all dead centre. Leave one end of the driven slat undrilled.
4. **Drill the stiles.** Clamp the two together and mark them as a pair, on the centreline of the 4½″ width. Heights above the sill board: 1⅞, 4⅞, 7 13/16, 10 13/16, 13 13/16, 16¾, 19¾, 22 11/16, 25 11/16, 28 11/16, 31⅝ and 34⅝″. Drill 13/64″, ⅝″ deep, from the inside faces. Don't go through, or light will get out.
5. **Drill the servo hole.** On the servo-side stile, the 7th hole from the bottom (19¾″) is ½″ and goes all the way through.
6. **Paint** everything before assembly: flat black inside the box, on the slat edges and on the outer ½″ of each slat face; white elsewhere. Keep paint out of the holes.
7. **Fit the pivots.** Epoxy the pins into the slats with ¾″ sticking out. Bolt the shoe onto the undrilled end of the driven slat, centred on its width.
8. **Assemble.** Stick the brush strip down both stiles beside the pivot line, leaving 2″ bare behind the shoe. Screw the head and sill to one stile, drop all the slats in, then add the other stile. Don't glue it until everything swings freely.
9. **Add the stop strips.** With the slats closed, set the head strip on the **room** side of the top slat and the sill strip on the **window** side of the bottom slat, just touching.
10. **Add the tilt bar.** A screw eye in the middle of each slat's room-side edge, a matching one in the bar every 2.977″, linked. Lay the bar's spacing out from one end so small errors don't add up.
11. **Test by hand.** One finger on the bar should move all 12 slats from closed to level with no sticking. Fix any drag now: the servo will only hide it for a while.
12. **Hang it.** Screw the lower cleat to studs or solid framing, rest the box on it, add the upper cleat on top and screw the box to both. Put the foam tape on the back first. The slats weigh about 8 lb and the whole thing perhaps 15 (est.).

If this window is a required emergency exit, don't screw a box over it.

## Wiring

[![Wiring: 5 V supply through a 3 A fuse to the servo and board, capacitor across the supply, signal to the servo, button to ground](/static/hydroponics/shutter-wiring.svg?v=20261223b)](/static/hydroponics/shutter-wiring.svg?v=20261223b)

| From | To |
|---|---|
| 5 V supply + | 3 A fuse, then the servo's red wire and the board's 5V (or VIN) pin |
| 5 V supply − | Servo's brown or black wire, and the board's GND |
| 1000 µF capacitor | Across 5 V and ground near the servo, stripe to ground |
| ESP32 GPIO13 | Servo's orange or white signal wire |
| ESP32 GPIO27 | Push button, other side to ground |

- **Power the servo from the supply, never through the board.**
- Unplug the 5 V supply before connecting the board to a computer by USB.
- Put the supply on a GFCI outlet, above the reservoir's water line, with a drip loop. Keep the board in a small closed box, since the room is humid.
- The signal is 3.3 V and the servo runs on 5 V. That usually works. If the servo twitches, add a 74AHCT125 level shifter.

## Firmware

It lives in `firmware/light-shutter/` in the site's repository and builds with PlatformIO.

```bash
cd firmware/light-shutter
cp include/local.example.h include/local.h   # Wi-Fi, latitude, longitude, time zone
pio run -t upload
pio device monitor
```

- **Opens** 15 minutes after sunrise and **closes** 15 minutes before sunset. Both offsets are in `include/config.h`.
- The button, or `http://shutter.local/`, opens or closes it by hand. It goes back to automatic at the next sunrise or sunset.
- It moves slowly, about 4 seconds end to end, then stops driving the servo so it doesn't buzz.
- If it has never been able to get the time, it stays closed. If the Wi-Fi drops later, it carries on. In a power cut it stays where it is.
- The web page has no password, so keep it on the home network.

### Set the angles

Do this with the servo **out of the bracket** first.

1. Power up and open the web page. The servo goes to its closed angle, 48°.
2. Bolt the coupler to the horn, and fit the horn on the servo so the coupler lines up with the shoe's shaft when the slats are closed. The splines step by about 14°, so get close and trim the rest in software.
3. Jog to 60° and see which way it turns. If that would close the slats harder, swap the numbers: closed 131, open 48. Refit the horn at the new closed angle.
4. Slide the bracket on and screw it down. Jog a few degrees at a time to find the exact closed and open angles.
5. Set `ANGLE_CLOSED` to where the slats just touch. Going further makes the servo push against the stops and overheat.
6. Put both numbers in `config.h` and flash again.

### Check it

1. Run it open and closed 20 times from the web page. The servo should be no more than warm.
2. After dark, with the grow lights on, look at the window from the neighbors' side. Add tape or brush strip where light shows.
3. Watch one sunset and one sunrise.

## Store-bought blind, DIY servo

**This is the version I plan to build first:** a SelectBlinds 2″ faux wood blind with its tilt gearbox swapped for a servo. The ESP32, [wiring](#wiring) and [firmware](#firmware) are the same as for the wooden shutter. Only the mechanical parts change.

It won't be quite as dark as the shutter, since the slat ends have no stops or brush strip.

### Which blind

| Blind | Notes |
|---|---|
| [SelectBlinds 2″ Lightblock Cordless](https://www.selectblinds.com/products/2-inch-faux-wood-blinds-routeless) | **The pick.** No cord holes through the slats, which are a main source of light leaks. |
| [SelectBlinds 2″ Privacy Grain Cordless](https://www.selectblinds.com/products/2-inch-privacy-faux-wood-blinds-value) | Also made without the holes. |
| Lowe's allen + roth 2″ cordless | Easy to buy in person, but I found no version listed without holes. |

- Order **wand tilt** if there's a choice.
- Order an **outside mount**, 2–3″ wider than the opening on each side.
- Buy one blind before buying more, and before buying the servo. Rods and headrails (the top rail) differ between models.
- Changing the tilt mechanism will probably void the warranty.

### Measure it when it arrives

| Measurement | Value |
|---|---|
| Tilt rod shape (square, hex, notched) and size | |
| Headrail inside width, at the top and at the bottom | |
| Headrail inside height | |
| Free length in the headrail once the gearbox is out | |
| Rod turn from level to fully closed, each way | |

Other builders found a [0.24″ square rod](https://community.home-assistant.io/t/esp8266-window-blinds-mqtt/14863?page=4) that was loose in a ¼″ coupler, and [notched rods and headrails narrower at the bottom](https://community.smartthings.com/t/release-esp8266-arduino-servo-controlled-smart-blinds/75998?page=9) on some store brands. I haven't found these sizes for the SelectBlinds model.

### Fit the servo

The adapter and mount aren't designed yet. They depend on the measurements above.

1. Mount the blind and check that it tilts and lifts properly by hand.
2. Take it down, open the headrail and remove the wand's gearbox. It takes many turns of the wand to tilt the slats, and a servo only makes about half a turn, so the servo has to drive the rod directly.
3. Turn the rod by hand. It should move freely, and the cordless lift should still work.
4. Join the servo horn to the rod with a printed adapter. Put the servo inside the headrail if it fits, or on the end if it doesn't. Don't cut the rod until the adapter fits.
5. [Set the angles](#set-the-angles) with the web page. Use only the travel from level to closed, and stop as soon as the slats close. The 83° between the two angles is for the wooden shutter, so expect a different number here.
6. Check it from outside after dark. Add black side strips if the edges glow.

The servo only tilts the slats. Raising and lowering stays manual, so leave the blind down.

## Open questions

- **The store-bought blind's rod and headrail sizes**, and so the adapter, the mount and whether the servo fits inside.
- **Window size, trim and what the neighbors see.** The 30″ × 36″ here is made up.
- **Servo and horn dimensions**, as above.
- **Slat movement.** Wide, thin slats in a humid room may cup. Paint every face, including the ends. If they cup anyway, use the [¼″ plywood option](#option--plywood-slats).
- **Brush drag** is the biggest and least certain part of the effort estimate.
- **Slop in the screw eyes** may leave a slat slightly open. Printed links would be tighter.
- **Heat.** Check the room isn't hotter with the window covered and the lights on.

## Files

- `tools/woodworking/light_shutter_drawings.py` holds every dimension, draws the pictures and prints the cut list and pivot heights.
- [`generate_light_shutter_stls.py`](/static/woodworking-3d/generate_light_shutter_stls.py) makes the printed parts from the same numbers and checks they fit together. It needs the repository.
- `firmware/light-shutter/` is the firmware.

## Sources

- Servo torque (19 kg·cm at 5 V) and body size (40 × 20 × 40.5 mm): retail listings for the DS3218, read as search results on 2026-12-23. No datasheet was found, and none of the listings gave a stall current, so the 4 A supply is a guess with room to spare.
- Sunrise and sunset: NOAA's general solar position equations.
- Blinds with a servo or motor on the tilt rod: [a Printables headrail mount](https://www.printables.com/model/931055-automated-tilt-venetian-blinds-internal-stepper-mo) ([archive](https://web.archive.org/web/2024/https://www.printables.com/model/931055-automated-tilt-venetian-blinds-internal-stepper-mo)), [TiltForge, an ESP32 retrofit](https://www.hackster.io/thejoehill/tiltforge-hidden-matter-blind-tilt-retrofit-cb8b9d) ([archive](https://web.archive.org/web/2024/https://www.hackster.io/thejoehill/tiltforge-hidden-matter-blind-tilt-retrofit-cb8b9d)), and the two forum threads linked above. These and the blind listings were read as search results on 2026-12-23, not in full.
- Everything about the shutter itself is my own design and arithmetic.

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |
