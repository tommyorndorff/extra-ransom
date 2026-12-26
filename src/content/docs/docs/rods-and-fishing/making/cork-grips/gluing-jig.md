---
title: Cork gluing jig
sidebar:
  order: 3
  label: Gluing jig
---

Designed, not built. Rings go onto a smooth waxed rod and are squeezed between two platens. A spring keeps the pressure on as glue squeezes out and the cork settles. The grip stays on the same rod for [turning](/docs/rods-and-fishing/making/cork-grips/sherline-turning/).

[![Cork gluing jig](/static/rod-tools/cork-grips/glue-jig.svg)](/static/rod-tools/cork-grips/glue-jig.svg)

A smooth rod with threaded ends replaces all-thread, whose threads collect glue and leave a ragged bore. If you already have the [printed M8 cork press](/docs/rods-and-fishing/making/printable-rod-tools/), it does the same job for grips up to about 10″.

## Parts

| Qty | Part | Note |
|---|---|---|
| 1 | ¼″ steel or stainless rod, 12″ | thread ¼-20 for 1¾″ at each end; centre-drill one end for the live centre |
| 2 | [Platen (STL)](/static/rod-tools-3d/cork_glue_platen.stl) | 1¾″ dia × ½″; small enough to clear the Sherline carriage |
| 2 | [V saddle (STL)](/static/rod-tools-3d/cork_glue_saddle.stl) | holds 1¼″ rings in line with the rod while the glue is wet; print on its side |
| 1 | compression spring, about 1½″, slides on the rod | rate not specified or tested |
| 2 | ¼-20 nuts, plus washers | |
| | paste wax, waterproof wood glue | Titebond II and III are the usual picks |

Generator: `public/static/rod-tools-3d/generate_cork_grip_stls.py`.

For an 8 mm or 5/16″ rod, change `ROD_D` in the drawing script and regenerate.

## Glue-up

1. Ream the rings to a snug fit on the rod. Sand the faces flat.
2. Dry-stack, turning each ring to hide flaws. Number them.
3. Wax the rod.
4. Spread a thin film on both faces, twist each ring on and wipe the squeeze-out.
5. Add platens, washer, spring and nuts. Rest the stack in the saddles.
6. Tighten until glue beads at every joint and the stack has shortened by about ⅛″. Do not crush the end rings. No source gives a clamping force.
7. Leave overnight, and another day for the glue deep in the stack.

For an uplocking hooded seat, glue the rear two rings separately and inlet them before adding them, so the thin hood wall is not crushed.

## Open questions

- Which spring gives enough pressure without crushing Flor-grade rings. Try it on scrap rings.
- Whether PETG platens stay flat under it.

## Sources

- [Global FlyFisher: threaded-rod clamping](https://globalflyfisher.com/rod-building/making-grips-ii) ([archive](https://web.archive.org/web/2024/https://globalflyfisher.com/rod-building/making-grips-ii))
- [Rodmakers' tips: gluing](https://www.bamboorodmaking.com/Tips-files/Grips-files/Gluing.html) ([archive](https://web.archive.org/web/2024/https://www.bamboorodmaking.com/Tips-files/Grips-files/Gluing.html))
- [J. Shafer: cork ring glue-up](https://www.slideshare.net/slideshow/cork-ring-glue-up-by-jeffrey-shafer/55054672) ([archive](https://web.archive.org/web/2024/https://www.slideshare.net/slideshow/cork-ring-glue-up-by-jeffrey-shafer/55054672))
- [In-Fisherman: custom cork grips](https://www.in-fisherman.com/editorial/7-reminders-for-building-custom-cork-grips/154570) ([archive](https://web.archive.org/web/2024/https://www.in-fisherman.com/editorial/7-reminders-for-building-custom-cork-grips/154570))
