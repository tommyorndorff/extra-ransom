---
title: Sherline 5400 mill DRO
sidebar:
  order: 0
  label: Plan
---

Status: **collecting parts.** Nothing is bought or modified yet.

The mill stays manual and gains a digital readout on all three axes. It is the smaller of the two mill projects: no new leadscrew, motors or electronics, and it can be undone by putting the old handwheels back (judgment).

Tags: **(Sherline)** comes from a Sherline sheet or page, **(judgment)** is planning opinion that hasn't been tried.

## Compared with CNC

| | DRO | [CNC](/docs/machine-shop/mill-cnc/) |
|---|---|---|
| Moving the table | By hand, reading position off the box | Motors, driven by a computer |
| Holes to drill | One small one for the RPM sensor | Mount holes on each axis, unless already there |
| Parts replaced | Handwheels and thrust collars | Handwheels, thrust collars and the Z leadscrew |
| Also needed | Nothing | Motors, drivers, controller, software |

## How it works

A toothed ring on each replacement handwheel passes a sensor, so the box counts leadscrew turns: .0005″ resolution on inch screws, plus spindle RPM (Sherline). It doesn't measure the table directly, so backlash is still yours to manage: approach every dimension from the same direction ([DRO modes](https://www.sherline.com/wp-content/uploads/2021/07/dro_mode_inst.pdf) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/wp-content/uploads/2021/07/dro_mode_inst.pdf))).

## Shopping list

The inch mill kit is **P/N 8100** (8160 metric), and Sherline says it fits any of their mills, regardless of age ([8100 sheet](https://sherline.com/wp-content/uploads/2015/11/8100inst_2021.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/11/8100inst_2021.pdf))). Buy it complete if one turns up. Numbers below are from the sheet's parts list (Sherline).

| Part | P/N | Qty | Have |
|---|---|---|---|
| 3-axis readout box | 81010 | 1 | |
| Handwheel, X, 2″ | 81320 | 1 | |
| Handwheel, Y, 2″ | 81330 | 1 | |
| Handwheel, Z, 2.5″ | 81340 | 1 | |
| Encoder housing with sensor and cable | 81100 | 3 | |
| Grooved thrust collar, X and Y | 81300 | 2 | |
| Grooved thrust collar, Z | 81350 | 1 | |
| Z handwheel screw | 45013 | 1 | |
| RPM sensor and cable | 81500 | 1 | |
| Tach sticker, 6-pulse | 81510 | 1 | |
| Power supply | 81050 | 1 | |
| Display stand | 81150 | 1 | |

The small screws (81270, 81280, 40440) and the encoder star gear (81310) are on the same list. A used kit is most likely to be missing the thrust collars, which stay on a machine when the handwheels come off (judgment), so ask for a photo of everything.

Sherline listed the version with CNC thrust collars at $521.33, a rough ceiling for a used one ([8100-CNC page](https://www.sherline.com/product/8100cnc-8160cnc-mill-dro-thrust-collars/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product/8100cnc-8160cnc-mill-dro-thrust-collars/))).

## Fitting it

From the 8100 sheet (Sherline):

1. Take the headstock and motor off to get room.
2. Remove the three handwheels and thrust collars.
3. Fit the grooved collars with the existing screws, keeping each leadscrew centered and any shim washer in place. The Z collar takes the ball bearing and two washers from the old one.
4. Fit the new handwheels, pushing out the end play before tightening each set screw, then clip the encoder housings around them.
5. Drill a 1/16″ hole in the plastic belt guard for the RPM sensor, and stick the tach sticker to the pulley.
6. Set inch mode: hold **Power** and **X** while plugging in. The display shows `ININT6`.

## If CNC comes later

The DRO parts aren't wasted. With CNC thrust collars the handwheel encoders can go on the back of the stepper motors, as a check on the controller, up to 15 in/min ([rear-of-motor sheet](https://sherline.com/wp-content/uploads/2015/12/dro_on_cnc_inst.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/12/dro_on_cnc_inst.pdf))).

## Open questions

- Is a used 8100 kit available, complete, and with a box new enough to convert inch and metric (sold after August 2021)?
- Is there a Z locking lever fitted now? The [4017Z backlash lock](https://sherline.com/wp-content/uploads/2015/12/4017zinst.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/12/4017zinst.pdf)) is worth having either way (judgment).
