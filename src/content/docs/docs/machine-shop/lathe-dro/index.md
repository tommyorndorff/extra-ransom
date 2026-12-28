---
title: Sherline 4400 lathe DRO
sidebar:
  order: 0
  label: Plan
---

Status: **collecting parts.** Nothing is bought or modified yet.

Yes, it can be done. Sherline sold a digital readout as a retrofit and says it fits any Sherline lathe, regardless of age ([8200 sheet](https://sherline.com/wp-content/uploads/2015/02/8200inst_2021.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/02/8200inst_2021.pdf))).

## How it works

The Sherline DRO doesn't use linear scales. A toothed ring on each replacement handwheel passes a sensor, so it measures leadscrew rotation: .0005″ resolution on the inch screws, with spindle RPM on the same box (Sherline). Backlash stays in the screws; the box can be told how much to ignore.

On a lathe it reads two axes: the crosslide (X) and the leadscrew (Z). X shows the change in **radius**, so the diameter changes by twice the reading (Sherline).

## Shopping list: Sherline kit

The inch lathe readout is **P/N 8200** (8260 metric). Buy it complete if one turns up. For parts bought singly, these numbers come from the [3-axis lathe DRO page](https://www.sherline.com/product/82108215-3-axis-dro/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product/82108215-3-axis-dro/)) and the 8200 sheet.

| Part | P/N | Qty | Have |
|---|---|---|---|
| Readout box and power supply | 81010 | 1 | |
| Encoder handwheel, 2″ (crosslide) | see note | 1 | |
| Encoder handwheel, 2.5″ (leadscrew) | see note | 1 | |
| Encoder housing and sensor | 81100 | 2 | |
| Grooved thrust collar, crosslide | 81300 | 1 | |
| Grooved thrust collar, leadscrew | 81508 | 1 | |
| RPM sensor | 81500 | 1 | |
| Tach sticker, 6-pulse (leadscrew machines) | 81510 | 1 | |

A third handwheel, housing and collar are only needed with the vertical milling column.

**Handwheel numbers:** Sherline lists 81320, 81330 (2″) and 81340 (2.5″) by axis, in terms that don't map cleanly to the lathe. The two lathe wheels also number in opposite directions, so ask for photos.

## Fitting it

From the 8200 sheet (Sherline):

- The only hole is a 1/16″ one in the belt guard for the RPM sensor.
- The old handwheels and thrust collars come off; the grooved collars and encoder handwheels go on with the existing screws.
- On the 4400, the leadscrew sensor housing can't be turned straight down because of the base casting. Follow Figure 6 on the sheet.
- Anchor the housings. If one rotates, the reading moves.

## Setting the mode

For inch leadscrews showing inches, hold **Power** and **X** while plugging in the power lead. The display shows `ININT6` ([DRO modes](https://www.sherline.com/wp-content/uploads/2021/07/dro_mode_inst.pdf) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/wp-content/uploads/2021/07/dro_mode_inst.pdf))). Boxes sold before August 2021 can't convert between inch and metric (Sherline).

## Other routes

If no kit turns up (all judgment, none designed):

| Route | What it is | Trade-off |
|---|---|---|
| Used mill DRO kit | The [mill kit](/docs/machine-shop/mill-dro/) lists the same box (81010) and handwheels | Needs the lathe leadscrew collar (81508); untried |
| Add-on linear scales | Generic scales on the crosslide and bed with their own display | Reads actual position, but space on a lathe this small is tight |
| Home-built encoder readout | Encoders on the screws and a microcontroller | A design project of its own |

## Open questions

- Is there a used 8200 kit at a sensible price, or only mill boxes?
- How much room is there for scales along the crosslide and bed?
