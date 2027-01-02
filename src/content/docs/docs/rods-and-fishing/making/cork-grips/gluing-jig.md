---
title: Cork gluing jig
sidebar:
  order: 3
  label: Gluing jig
---

Designed, not built. Rings go onto a waxed ¼-20 threaded rod and are squeezed between two platens. A spring keeps the pressure on as glue squeezes out and the cork settles. The grip stays on the same rod for [turning](/docs/rods-and-fishing/making/cork-grips/sherline-turning/).

[![Cork gluing jig](/static/rod-tools/cork-grips/glue-jig.svg)](/static/rod-tools/cork-grips/glue-jig.svg)

The rod is plain ¼-20 threaded rod, so the same nuts, knobs and washers fit the [printed cork press](/docs/rods-and-fishing/making/printable-rod-tools/#cork-press), which does the same job for grips up to about 10″. The threads collect glue and can leave a ragged bore, so wax the rod well, wipe the squeeze-out and expect to ream the bore afterwards.

## Parts

| Qty | Part | Note |
|---|---|---|
| 1 | ¼-20 threaded rod (steel or stainless), 12″; **15″ or longer for the 11″ spey fore grip** | centre-drill one end for the live centre |
| 2 | [Platen (STL)](/static/rod-tools-3d/cork_glue_platen.stl) | 1¾″ dia × ½″; small enough to clear the Sherline carriage |
| 2 | [V saddle (STL)](/static/rod-tools-3d/cork_glue_saddle.stl) | holds 1¼″ rings in line with the rod while the glue is wet; print on its side |
| 1 | compression spring, about 1½″, slides on the rod | rate not specified or tested |
| 2 | ¼-20 nuts, plus washers | or the printed ¼-20 knobs from the cork press |
| | paste wax, waterproof wood glue | Titebond II and III are the usual picks |

**The 11″ [spey fore grip](/docs/rods-and-fishing/making/cork-grips/templates/) does not fit a 12″ rod.** With platens, spring, washers and nut as drawn it needs 14.85″ (derived), so use at least 15″ (cut from a 24″ length). The spey rear grip (8.6″) and fighting butt (5.35″) fit the 12″ rod. The rear grip's knob uses [1½″ rings](/docs/rods-and-fishing/making/cork-grips/templates/), which the platens cover but the saddles are not drawn for.

Generator: `public/static/rod-tools-3d/generate_cork_grip_stls.py`.

For a different rod size, change `ROD_D` in the drawing script and regenerate.

## Glue-up

1. Ream the rings to a snug fit on the rod. Sand the faces flat.
2. Dry-stack, turning each ring to hide flaws. Number them.
3. Wax the rod.
4. Spread a thin film on both faces, twist each ring on and wipe the squeeze-out.
5. Add platens, washer, spring and nuts. Rest the stack in the saddles.
6. Tighten until glue beads at every joint and the stack has shortened by about ⅛″. Do not crush the end rings. No source gives a clamping force.
7. Leave overnight, and another day for the glue deep in the stack.

For an uplocking hooded seat, glue the rear two rings separately and inlet them before adding them, so the thin hood wall is not crushed.

## Wall hanger

[![Printed wall hanger: a slotted arm with a knob seat, two side gussets and a screw plate](/static/rod-tools-3d/previews/cork_jig_hanger.png)](/static/rod-tools-3d/cork_jig_hanger.stl)

Hangs the loaded jig upright while the glue cures. Designed, not printed or tested yet. [`cork_jig_hanger.stl`](/static/rod-tools-3d/cork_jig_hanger.stl), 60 × 72 × 59 mm, holds the rod 35 mm off the wall.

- Print it on its back (as exported), wall face on the bed, no supports. PETG, 4 walls (untested).
- Fix with two #8 × 1½″ pan-head screws into a stud, or into anchors.
- Spin a [printed knob](/docs/rods-and-fishing/making/printable-rod-tools/#cork-press) onto the top end of the rod, **nut pocket up**, leaving at least ¼″ of bare rod between it and the clamp stack below.
- Slide the bare rod into the slot from the front with the knob held just above the arm, then lower the knob into its seat.

Generator: `public/static/rod-tools-3d/generate_cork_jig_hanger_stl.py`.

## Open questions

- Which spring gives enough pressure without crushing Flor-grade rings. Try it on scrap rings.
- Whether PETG platens stay flat under it.

## Sources

- [Global FlyFisher: threaded-rod clamping](https://globalflyfisher.com/rod-building/making-grips-ii) ([archive](https://web.archive.org/web/2024/https://globalflyfisher.com/rod-building/making-grips-ii))
- [Rodmakers' tips: gluing](https://www.bamboorodmaking.com/Tips-files/Grips-files/Gluing.html) ([archive](https://web.archive.org/web/2024/https://www.bamboorodmaking.com/Tips-files/Grips-files/Gluing.html))
- [J. Shafer: cork ring glue-up](https://www.slideshare.net/slideshow/cork-ring-glue-up-by-jeffrey-shafer/55054672)
- [In-Fisherman: custom cork grips](https://www.in-fisherman.com/editorial/7-reminders-for-building-custom-cork-grips/154570) ([archive](https://web.archive.org/web/2024/https://www.in-fisherman.com/editorial/7-reminders-for-building-custom-cork-grips/154570))
