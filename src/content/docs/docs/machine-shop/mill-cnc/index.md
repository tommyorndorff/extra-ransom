---
title: Sherline 5400 CNC conversion
sidebar:
  order: 0
  label: Plan
---

Status: **collecting parts.** Nothing is bought or modified yet.

Tags: **(Sherline)** comes from a Sherline sheet or page, **(judgment)** is planning opinion that hasn't been tried.

A [readout on the manual mill](/docs/machine-shop/mill-dro/) is the smaller alternative.

## The machine

The "12″ Deluxe Tabletop Mill, Package A, inch" is the 5400A ([part numbers](https://www.sherline.com/product-information/understanding-sherline-part-numbers/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product-information/understanding-sherline-part-numbers/))). Before buying anything, check it against these ([5400 page](https://www.sherline.com/product/54005410-deluxe-mill/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product/54005410-deluxe-mill/))):

- Travel: X 8.65″, Y 5.00″, Z 6.25″ (Sherline)
- Handwheels read .001″ (Sherline)
- Inch leadscrews are 20 threads per inch, .050″ per turn (Sherline)

## What the conversion changes

Sherline's kit for this mill is **P/N 6700** (6710 metric). It bolts a motor mount on each of the three axes, preloads each leadscrew with two ball bearings and a nut, and **replaces the Z leadscrew** ([6700 sheet](https://sherline.com/wp-content/uploads/2015/12/6700inst.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/12/6700inst.pdf))).

## Shopping list: mechanical parts

Quantities and numbers are the inch 5000/5400 parts list on the 6700 sheet (Sherline). Fill in the last column as parts arrive.

| Part | P/N | Qty | Have |
|---|---|---|---|
| CNC Z-axis leadscrew, inch | 67028 | 1 | |
| Stepper motor mount | 67102 | 3 | |
| Stepper motor mount cap | 67103 | 1 | |
| Preload nut, Z (right-hand) | 67104 | 1 | |
| Preload nut, X (right-hand) | 67106 | 1 | |
| Preload nut, Y (**left-hand**) | 67107 | 1 | |
| Coupler | 671052 | 3 | |
| Ball bearing | 67120 | 6 | |
| 8-32 × ⅞″ socket head screw | 67111 | 6 | |
| 5-40 × ⅞″ socket head screw | 67115 | 3 | |
| 8-32 × ⅜″ socket head screw (motor to mount) | 12050 | 12 | |
| 10-32 × 3/16″ cup-point set screw | 40520 | 3 | |
| Drill template, round (column bed) | 67116 | 1 | |
| Drill template, rectangular (table and base) | 67117 | 1 | |

The screws are ordinary hardware. The templates are only needed once, so a borrowed set will do.

Also:

- **Z backlash lock, 4017Z.** Sherline says a manual mill being converted also needs it ([CNC-ready kits](https://www.sherline.com/product/cnc-ready-mill-upgrade-kits/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product/cnc-ready-mill-upgrade-kits/))). It locks the Z screw partway to take up backlash ([4017Z sheet](https://sherline.com/wp-content/uploads/2015/12/4017zinst.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/12/4017zinst.pdf))).
- Some listings show mount 67101. That is the number on the lathe parts list and in the mill sheet's motor drawing; the mill parts list says 67102. Compare before buying.
- Older kits and listings mention coupler 67105. 671052 replaces it for the high-torque motor (Sherline).

## Drilling

From the 6700 sheet (Sherline):

1. Mills made after 2002 may already have the holes in the table and base. Look first.
2. Start each hole with a #29 (.136″) drill through the template, then finish it 0.5″ deep.
3. Tap 8-32, at least 0.4″ deep.
4. On Z, turn the movable clamping disk (35170) so its four holes are toward the top, and check that the new leadscrew doesn't sit below the disk, or its threads can be damaged.

## Motors

Sherline used NEMA 23 motors, 200 steps per turn, 2.0 A per phase: 67127 (0.775 N·m) and 67126 (1.35 N·m, high torque) ([CNC-ready kits](https://www.sherline.com/product/cnc-ready-mill-upgrade-kits/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product/cnc-ready-mill-upgrade-kits/)), [motor sheet](https://sherline.com/wp-content/uploads/2015/10/67127inst.pdf) ([archive](https://web.archive.org/web/2024/https://sherline.com/wp-content/uploads/2015/10/67127inst.pdf))).

Generic NEMA 23 motors should work (judgment). Each needs a flat on the shaft for the coupler set screw (Sherline), and the shaft diameter has to match the coupler bore, so measure a coupler before ordering. A rear shaft lets you keep a handwheel for manual use; turn the driver power off first, and crank no faster than about one turn a second (Sherline).

## Electronics

| Path | What it is | Trade-off |
|---|---|---|
| Used Sherline driver box | 4-axis box on a parallel port, run by LinuxCNC on an old PC | Made for this mill, but second-hand and needs a parallel port |
| New generic controller | Stepper drivers with LinuxCNC, grblHAL or FluidNC | Current parts with support; you wire and configure it |

The plan is to buy the Sherline-specific mechanical parts second-hand and the electronics new (judgment).

For a used Sherline box, its parallel port pins are X direction 2, X step 3, Y 4/5, Z 6/7, A 8/9, ground 18–25, and it moves 800 microsteps per turn, 16,000 per inch ([8771 kit](https://www.sherline.com/product/8771-cnc-mill-upgrade-w3-high-torque-stepper-motors/) ([archive](https://web.archive.org/web/2024/https://www.sherline.com/product/8771-cnc-mill-upgrade-w3-high-torque-stepper-motors/))).

## Order of work

1. Save the sheets and check the machine against the travel figures above.
2. Buy the Z leadscrew and mounts first. They are the hard parts to find (judgment).
3. Bearings, nuts, couplers and screws.
4. Motors, then electronics. Test them on the bench before anything is bolted on.
5. Drill, tap and assemble one axis at a time.

## Open questions

- Does this mill already have the table and base holes?
- Is there a Z locking lever fitted now?
- Coupler bore and leadscrew end dimensions, to be measured. A parts page could record them in case anything has to be made.
