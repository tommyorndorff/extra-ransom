---
title: Reel-Seat Rack
sidebar:
  order: 50
---

A **proposed** wall rack for assembled aluminum fly-rod reel seats: a shallow open-fronted plywood case with three bays, each shelf carrying six upright ¼″ dowel pegs. **Twelve seats go in now** (two shelves of six); the third bay is built empty and takes six more later, **18 in all**. Each seat stands on its bore, so nothing touches the finish. **Designed, not built**, and every seat size below is a catalog figure, so measure your own before you cut.

It is a weekend project: one 24″ × 48″ panel of ½″ plywood, a board for the cleats, a dowel, a few screws and six small printed strips (a label spot and a loose-bit dish for each seat).

Labels: **(stated)** from the owner, **(est.)** from a catalog or assumed, **(chosen)** a design decision, **(derived)** worked out from those.

[![Front view: two shelves of six seats and an empty third bay](/static/woodworking/reel-seat-rack-front.svg)](/static/woodworking/reel-seat-rack-front.svg)

## What you told me

- **No more than a dozen reel seats now, a few more in five years** **(stated)**, so 12 now and room for 18.
- **All assembled, all aluminum** **(stated)**. Aluminum doesn't tarnish the way nickel silver does, so **the front is left open**. An open front is only a dust question; a slide-in ⅛″ acrylic panel can be added later if you want one.
- **No cork grips or winding checks** **(stated)**: this rack is for seats only.
- **Hang it on any wall.** It uses a French cleat into studs, like your tube rack. Which wall isn't part of the design: see *Hanging it*.

## Measure your seats first

The bay height, the peg and the spacing come from the biggest seat the rack has to take. These are catalog figures **(est.)**, not yours:

| Seat | Length | Diameter | Bore |
|---|---|---|---|
| REC trout seats | 3.25–3.90″ | 0.645–0.720″ | spacer bore 0.312″ or 0.375″ |
| REC largest saltwater and Spey | 4.70–5.15″ | 0.845–0.870″ | |
| CRB AFS7 / AFS8 | 3.65″ | hoods 0.870″ / 1.00″ | 0.550″ / 0.615″ |
| Fuji VSS 16 | 4.72″ (120 mm) | | 0.51″ (13.0 mm), from the [Rod 002 notes](/docs/rods-and-fishing/making/builds/002-french-broad-spinning-rod/) |

REC figures: [REC catalog](https://cdn.shopify.com/s/files/1/0356/7697/9245/files/Catolog.pdf) ([archive](https://web.archive.org/web/2024/https://cdn.shopify.com/s/files/1/0356/7697/9245/files/Catolog.pdf)). The CRB figures came from a search extract of the [CRB listing](https://mudhole.com/products/crb-aluminum-fly-seat-afs7-afs8), whose page would not load for me, so check them.

**The design maximum is a 5.15″ long seat with a 1.00″ hood and a bore of 0.312″ or more.** Before you cut anything, measure your **longest** seat, your **widest hood** and your **smallest bore**.

- **Longer seat:** the bay height is *strip ¼″ + pad ⅛″ + longest seat + peg engagement about 1″ + ¼″ to spare*. A 5.15″ seat gives 6.8″, and the bays are 6⅞″. For a longer seat, add the difference to `BAY` in the script and to the side length.
- **Wider hood:** the pitch is *widest hood + ¾″* (¾″ is room for your fingers). A 1.00″ hood gives 1¾″.
- **Smaller bore than 0.312″:** use a **3/16″ dowel** for the pegs instead of ¼″, and change `PEG_D` in the script.

The script asserts all three, so changing a constant and re-running tells you if something no longer fits.

## How it works

[![Side section through the three bays: shelf, strip, peg, seat and cleat](/static/woodworking/reel-seat-rack-section.svg)](/static/woodworking/reel-seat-rack-section.svg)

- A **¼″ hardwood peg**, 1¾″ long, is glued ⅜″ into the shelf. It stands about 1″ up the seat's bore above a ⅛″ foam or felt pad. The seat stands on its bore and its pad, with its open (grip) end down and the sliding ring left on it.
- To take a seat out, **lift it straight up** off the peg, about 1″. That is why the bay is 6⅞″ clear for a 5.15″ seat.
- A **printed strip** lies on each shelf against the back panel. It holds three pegs' worth of holes, and in front of each seat a **dish for a loose nut or ring** and a **label recess** (a strip of paper or tape).
- The sides, shelves and back are ½″ plywood. The back panel is ½″ too, because the French cleat is glued to it.

## Numbers

| Item | Value |
|---|---|
| Case | **11 7⁄16″ wide × 22½″ tall × 3½″ deep**, plus ¾″ of cleat: 4¼″ off the wall **(derived)** |
| Inside width | 10½″ = 6 × 1¾″ pitch **(derived)** |
| Plywood | "½″" is usually 0.47″ **(est.)**; measure yours |
| Shelf depth | 3.03″ (the sides are 3½″ with the back panel in front of the shelf edges) |
| Bay | 6⅞″ clear; shelf to shelf 7.345″ **(derived)** |
| Shelf tops above the bottom edge | 0.47″, 7.815″ and 15.16″ **(derived)** |
| Peg | ¼″ × 1¾″, ⅜″ in the shelf, 1.15″ above the strip, 1.02″ up the bore **(derived)** |
| Peg position | ¾″ from the back panel, then every 1¾″ along the shelf |
| Strip | 5.23″ × 3″ × ¼″ (three seats); two across a shelf |
| Capacity | 12 now (2 bays), **18** with the third bay **(derived)** |

**A fourth bay** would add 7.345″ of height (to 29.85″) and six more seats, for 24. It means longer sides and back and a new cleat position; the wall cleat and screws carry it easily, but you would build a new case rather than extend this one.

## Hanging it

**Total weight, loaded with 18 seats: about 10 lb (est.).** The seats are 2.7 lb of it (about 2.4 oz each, est.), the plywood case 5.7 lb, the cleats 0.7 lb and the printed strips 0.5 lb.

| Item | Value |
|---|---|
| Wall cleat | ¾″ × 1¾″ × **20″**, long enough to cross two studs at 16″ |
| Wall screws | **4 × #10 × 3″ structural screws**, 2 into each stud: about 2.4 lb each, against about 100 lb each in shear **(est.)**, as on your tube rack |
| Overturning | the load sits about 2½″ out from the wall, so the top two screws pull with about 13.7 lb between them, 7 lb each **(est.)** |

**Check before you hang it:** find the studs and mark them; keep clear of outlets and switches; keep it out of direct sun (anodized colours fade **(est.)**) and out of the path of a door. A wall cleat into a single stud with two screws would also hold ten pounds, but two studs are better.

## Cut list

| Part | Qty | Size (T × W × L) | Material |
|---|---|---|---|
| Side | 2 | 0.47″ × 3½″ × 22½″ | ½″ plywood |
| Shelf | 4 | 0.47″ × 3.03″ × 10½″ | ½″ plywood (bottom, two middle, top) |
| Back | 1 | 0.47″ × 11.44″ × 22½″ | ½″ plywood |
| Case cleat | 1 | ¾″ × 1¾″ × 11.44″, 45° bevel | hardwood |
| Wall cleat | 1 | ¾″ × 1¾″ × 20″, 45° bevel | hardwood |
| Peg | 18 | ¼″ dowel × 1¾″, tip chamfered | hardwood (12 now, 6 later) |
| Strip (printed) | 6 | 5.23″ × 3″ × ¼″ | ASA or PETG (4 now, 2 later) |

The plywood parts total about 3.8 ft², so one 24″ × 48″ panel cuts them with plenty over. Rip a ¾″ × 3½″ × 36″ hardwood board down the middle at 45°. One half is the wall cleat (20″), the other the case cleat (11.44″); the pieces are 1¾″ wide with the bevel through the full thickness.

**Joinery:** glue and **#6 screws**. **Don't use Dominos in ½″ plywood**: a 4 × 20 Domino mortise 10 mm deep in a 0.47″ (12 mm) panel leaves about 2 mm. If you build in ¾″ plywood instead, Dominos work and the cut list gains ¼″ on the shelf and side depths.

## Hardware and cost

Prices are **(est.)**, not checked.

| Item | Qty | Cost |
|---|---|---|
| ½″ maple-veneer plywood, one 24″ × 48″ panel (any ½″ hardwood plywood) | 1 | $24.00 |
| 1 × 4 × 36″ hardwood for the cleats, maple or oak (or from your stock) | 1 | $12.00 |
| ¼″ hardwood dowel, 36″ (cuts 18 pegs) | 1 | $2.50 |
| #6 × 1¼″ flat-head wood screws (shelves to sides) | 16 | $1.60 |
| #6 × 1″ flat-head wood screws (back to sides and shelves 20, case cleat 3) | 23 | $1.84 |
| #6 × ½″ pan-head wood screws (strips to shelves) | 12 | $1.44 |
| #10 × 3″ structural wood screws (wall cleat into studs) | 4 | $3.20 |
| ⅛″ closed-cell foam or felt sheet, for the pads under the seats | 1 | $5.00 |
| PETG or ASA filament, about 0.3 kg (6 strips) | 1 | $7.00 |
| Wood glue and a finish | 1 | $8.00 |
| **Total** | | **$66.58** |

Drill bits (inches): **3/32″** pilots for #6 screws, **9/64″** clearance holes, a **¼″** bit for the peg holes, a countersink for the flat heads.

## The printed strip

[![One printed strip, seen from above: peg holes, dishes, label recesses and two screw counterbores](/static/woodworking/reel-seat-rack-strip.svg)](/static/woodworking/reel-seat-rack-strip.svg)

[`reel_seat_rack_strip.stl`](/static/woodworking-3d/reel_seat_rack_strip.stl) · print **6** (4 for the first two bays, 2 more when you add the third bay). It is one flat plate, 5.23″ × 3″ × ¼″ (133 × 76 × 6 mm in the file), so it fits any bed.

| Setting | Value |
|---|---|
| Orientation | flat, top face up, no supports |
| Material | ASA or PETG |
| Walls / infill | 3 walls, about 20% |
| Layers | 0.2 mm |
| Mass | about 36 g each at those settings, 66 g solid **(est.)** |

Each strip has three **peg holes** (a 0.28″ clearance for the ¼″ peg, which doubles as the **drill guide** for the peg holes in the shelf), three **dishes** 1.10″ across and 0.2″ deep for a loose nut or ring, three **label recesses** (1.45″ × 0.5″, 0.06″ deep) and **two counterbored holes** on the seams for #6 pan-head screws. The generator is `public/static/woodworking-3d/generate_reel_seat_rack_strip_stl.py`; it checks that the strip is one watertight body and that the features keep clear of each other and of the screws.

## Steps

1. **Measure your seats** (longest, widest hood, smallest bore) and compare with the design maximum. If anything is bigger, change the constants and re-run the script.
2. **Cut the plywood** to the cut list: 2 sides, 4 shelves, the back. Measure your plywood thickness and adjust the shelf lengths if it is not 0.47″.
3. **Mark the shelves on the sides.** Shelf undersides are at 0, 7.345″, 14.69″ and 22.03″ from the bottom edge, each 0.47″ thick.
4. **Glue and screw the shelves between the sides**: pilot 3/32″ in the shelf ends, 9/64″ clearance and a countersink in the sides, **two #6 × 1¼″ screws** at each of the 8 joints. Check it is square.
5. **Glue and screw the back** to the edges of the sides and shelves with **#6 × 1″ screws**, about every 6″ along the sides and three along each shelf (20 in all). The back squares the case.
6. **Rip the cleat board at 45°** and glue the case cleat to the back, **its top edge ¼″ below the case's top edge**, its bevel facing down and toward the wall. Drive **three #6 × 1″ screws** through the back from inside the top bay into the cleat's full-thickness upper part (pilot 3/32″). Keep the screws within the top inch of the cleat.
7. **Lay a strip on a shelf** against the back panel and one side, with the strip's peg holes up, and drill the **¼″ peg holes** through the strip into the shelf, **about 0.6″ deep** (the strip is ¼″, the peg ⅜″ in the shelf: put a tape flag on the bit 0.6″ from its tip). Then drill the two screw holes through the strip with the **3/32″** bit, **0.3″ deep** into the shelf, and screw it down with **#6 × ½″ pan-head screws**. The screw stops 0.1″ short of the shelf's underside. Add the second strip against the other side. Repeat on the second shelf.
8. **Glue a peg into each hole**, with the dowel bottomed out so it stands 1.15″ above the strip. Chamfer the tops.
9. **Cut the foam or felt pads** about 1⅛″ across with a hole for the peg, and put one over each peg.
10. **Write labels** (maker, model, up- or downlocking, bore, length, the rod it belongs to) and press them into the recesses.
11. **Hang the wall cleat** on two studs with 4 #10 × 3″ screws, level, bevel facing up and out, then lift the case onto it.
12. **Stand the seats on their pegs**, grip end down. To add the third bay later, print two strips, repeat step 7 on the third shelf, and glue in the pegs.

## An optional front

An open front is the default. If dust bothers you, a ⅛″ acrylic panel in a groove or on small cleats along the front edges would close it. It isn't designed here.

## The cheaper alternative

If you stay at a dozen, a single **bench peg block** does the job for about **$10–15** **(est.)**: one ¾″ hardwood plank, about 11½″ × 5″, with two rows of six ¼″ pegs at 1¾″ pitch. It needs no case or cleat, you can carry it to the bench, and it costs an afternoon. It has no label strips and no loose-bit dishes, the back row of seats is half hidden behind the front row, and it is open to dust and easy to knock over. This page's wall case is the better answer if you want every seat visible and a place for loose parts.

## Safety

- **Weight:** about 10 lb loaded. The wall cleat must be screwed into studs with at least four #10 × 3″ screws.
- Keep the case clear of door swings and walkways.
- Don't use the shelves as a step or the pegs as hooks.
- Fine plywood and plastic dust: wear a mask when sanding, and print ASA in a ventilated place.

## Open questions

1. **Your longest seat, widest hood and smallest bore.** The design maximum is 5.15″, 1.00″ and 0.312″.
2. **How many seats you own exactly,** and whether you want the third bay's shelf now (the plan builds it) or a shorter case.
3. **Which wall,** its stud positions, and what is on it (outlets, doors, windows).
4. **The label style** you like: paper slips, small tags or tape.
5. **Plywood thickness** (0.47″ assumed) and the weight of your seats (2.4 oz assumed).
6. **Whether the pad and peg fit your seats:** a seat's bore should sit comfortably on a ¼″ peg, and a seat's bottom should clear the pad's edge.

<!--
provenance:
  status: designed, not built (2026-12)
  tags: "(stated) = from the owner; (est.) = a catalog figure or an assumption; (chosen) = design decision; (derived) = worked out from those"
  drawings: tools/woodworking/reel_seat_rack_drawings.py -> public/static/woodworking/reel-seat-rack-{front,section,strip}.svg
  printed_part: public/static/woodworking-3d/generate_reel_seat_rack_strip_stl.py -> reel_seat_rack_strip.stl
  checks_in_script: bay tall enough for a 5.15 in seat lifted off the peg (with 1/4 in to spare, and not more than 1/4 in over); peg thinner than the smallest bore; pitch leaves 3/4 in between 1.00 in hoods; the widest hood clears the back panel; dishes clear of seats and labels; strips fit the shelf, two across; screws stop short of the shelf's underside; wall screws and the top screws under their capacity
  sources: REC catalog (cdn.shopify.com/s/files/1/0356/7697/9245/files/Catolog.pdf); CRB AFS7/AFS8 listing (search extract); Fuji VSS 16 from ../../rods-and-fishing/making/builds/002-french-broad-spinning-rod.md
  design_origin: an Opus review of three concepts (peg case, drawer chest, bench peg block) recommended the peg case; the owner has at most a dozen assembled aluminum seats
-->
