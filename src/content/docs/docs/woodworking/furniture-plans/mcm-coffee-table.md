---
title: Mid-Century Coffee Table (Oval or Rectangular)
sidebar:
  order: 62
---

A **proposed** build: a low cherry coffee table in the mid-century modern idiom, with **one base that takes either of two tops** of the same overall size. The lead version is an **oblong oval** (a superellipse); the alternate is a **soft-cornered rectangle**. The top is underbevelled so it reads thin, the legs are tapered and set in, and the aprons sit back from the leg faces and stop short of the leg tops, which leaves a shadow line under the top. A slatted lower shelf is optional.

This is a **study in the idiom, not a copy of a named piece**. No maker's dimensions were used and no reference pieces were looked up for it, so there is nothing **(stated)** here. Every number is tagged **(chosen)** (a design decision), **(derived)** (worked out so the rest closes) or **(est.)** (a judgment or handbook figure to check). It is a different piece from the [Shaker 2-Drawer Coffee Table](/docs/woodworking/furniture-plans/shaker-coffee-table/): no drawers, a new top, and a lighter frame.

- **Overall size:** 48″ × 22″ × 17″ high
- **Top:** ⅞″ cherry, underbevelled to a ⅜″ edge; oval or rectangle
- **Base:** four 1¾″ legs tapered to 1″, ¾″ × 3″ aprons, legs 7″ in from the ends
- **Joinery:** Festool Domino (hand-cut mortise and tenon as the alternative); top held by buttons

## Drawings

Click any drawing to open it full size. Regenerate with `python3 tools/woodworking/mcm_coffee_table_drawings.py`.

**Plan, both tops**

[![Plan of the coffee table showing the oval top and the rectangular top over the same leg frame](/static/woodworking/mcm-coffee-table-plan.svg)](/static/woodworking/mcm-coffee-table-plan.svg)

**Front elevation**

[![Front elevation of the coffee table](/static/woodworking/mcm-coffee-table-front.svg)](/static/woodworking/mcm-coffee-table-front.svg)

**End elevation**

[![End elevation of the coffee table](/static/woodworking/mcm-coffee-table-end.svg)](/static/woodworking/mcm-coffee-table-end.svg)

**Leg**

[![One leg: square at the top, tapered on the two inside faces, with the Domino positions](/static/woodworking/mcm-coffee-table-leg.svg)](/static/woodworking/mcm-coffee-table-leg.svg)

**Leg corner**

[![Plan section of a leg corner with the two apron Dominos](/static/woodworking/mcm-coffee-table-joinery.svg)](/static/woodworking/mcm-coffee-table-joinery.svg)

**Top edge, apron and button**

[![Section of the top edge showing the underbevel, the shadow line and a button](/static/woodworking/mcm-coffee-table-edge.svg)](/static/woodworking/mcm-coffee-table-edge.svg)

**Oval template, one quarter**

[![Quarter template of the oval top with offsets every 2 inches](/static/woodworking/mcm-coffee-table-template.svg)](/static/woodworking/mcm-coffee-table-template.svg)

**1:1 template:** [mcm-coffee-table-template-print.pdf](/static/woodworking/mcm-coffee-table-template-print.pdf) is the quarter oval tiled on 8 letter sheets with a 1″ grid. Print at 100% / "Actual size", check the scale bar with a ruler, and tape the sheets along the red dashes.

## Why this size

I was not given a room or sofa size, so the table is sized by rule of thumb (**est.**): about two-thirds of the sofa's length, the top level with the seat cushion or an inch or two below it, and 16–18″ of walkway between sofa and table. 48″ × 17″ suits a sofa of roughly 72–84″ with a 17–19″ seat. The length, width and height are single constants in the script, so the table rescales; see [Open questions](#open-questions).

The oval is the lead version because it has no corners to catch a shin in that walkway. The rectangle gives about 17% more surface on the same footprint.

## Numbers

| Item | Value | Tag |
|---|---|---|
| Top, both versions | 48″ × 22″ × ⅞″ | chosen |
| Height | 17″ | chosen |
| Oval | superellipse, exponent 2.5 | chosen |
| Rectangle | 3″ corner radius | chosen |
| Underbevel | 1″ wide, ½″ rise (about 27°), leaving a ⅜″ edge | chosen / derived |
| Leg frame, outside the legs | 34″ × 15″ | chosen |
| Overhang | 7″ at the ends, 3½″ at the sides | derived |
| Oval: leg corner to the top's edge | 1¼″ (clears the 1″ bevel) | derived |
| Leg | 1¾″ square × 16⅛″ | chosen / derived |
| Leg taper | two inside faces, from 3¾″ below the leg top to a 1″ foot (3.5° over 12⅜″) | chosen / derived |
| Aprons | ¾″ × 3″, set back 3/16″ from the leg faces | chosen |
| Shadow line | apron top edge ¼″ below the leg top | chosen |
| Long apron, shoulder to shoulder | 30½″ | derived |
| End apron, shoulder to shoulder | 11½″ | derived |
| Floor to the underside of the aprons | 12⅞″ | derived |
| Apron Dominos | two 8×40 per joint, 1½″ apart, 20 mm in the leg and 20 mm in the apron | chosen |
| Wood between the two mortises in a leg | 0.24″ | derived |
| Mortise wall to the leg's outside face | 0.41″ | derived |
| Seasonal movement across the 22″ top | about 0.22″ (7/32″) | est. |
| Weight, oval top, no shelf | about 23 lb (rectangle about 25 lb) | est. |
| Push on the top's edge that tips it | about 55 lb at an end, 48 lb at a side | est. |

**Optional shelf**

| Item | Value | Tag |
|---|---|---|
| End stretchers | ¾″ × 1¼″, top edge 6″ off the floor, set back 3/16″ | chosen |
| Stretcher, shoulder to shoulder | 12¼″ along the top edge, 12 7/16″ along the bottom edge; ends 3.5° off square | derived |
| Stretcher Domino | one 6×40 per end, 15 mm in the leg | chosen |
| Slats | 5 × ¾″ × 1⅞″ × 33⅝″, ½″ gaps | chosen / derived |
| Slat field | 11⅜″ wide, 0.4″ clear of the legs each side | derived |
| Shelf surface | 6¾″ off the floor, 6⅛″ of clear height under the aprons | derived |
| Added weight | about 5 lb | est. |

### How the oval and the base fit

The superellipse is the curve (x/24)^2.5 + (y/11)^2.5 = 1. With an exponent of 2 it would be a plain ellipse; at 2.5 the ends are fuller and the sides flatter, which keeps more usable top and leaves room for the legs. The four leg tops must land on the flat of the underside, inside the bevel. The 34″ × 15″ frame puts each leg's outside corner 1¼″ from the edge, ¼″ clear of the 1″ bevel; the script refuses a frame that gets closer than 1⅛″. That limit is why the legs are 7″ in from the ends: a longer or wider frame runs the leg corners into the bevel.

### Tipping, racking and clearance

- **Tipping.** A top that overhangs its legs can be levered up. Taking the table at 23 lb, a downward push of about **55 lb on the very end** or **48 lb on the edge at mid-length** lifts the far legs (**est.**; 67 lb and 60 lb with the shelf, more with anything on it). A hand or an elbow will not do it; a person sitting on the edge will. It is a table, not a seat. The rectangle has the same overhangs, so the same figures plus a little for its heavier top.
- **Racking.** Along the length, the frame relies on the four long-apron joints, each with two 8 mm Dominos spread over a 3″ apron. That is ordinary for an apron table this low (**est.**, judgment, not calculated). The optional end stretchers stiffen the ends a little; they add nothing lengthwise.
- **Shins and knees.** The legs sit 3½″ behind the long edges, so a shin meets the eased ⅜″ edge at 17″, below the knee, before it meets a leg. Nothing sits under this table, so the 12⅞″ under the aprons matters only for the shelf: it leaves 6⅛″ for books or a tray.

## Top glue-up

- **Four boards** about 5¾″ wide and 49″ long make a 23″ × 49″ blank (**chosen**). Three wider boards also work if the stock is flat; avoid a glue line on the centre line of the oval only if the figure makes it obvious.
- **Grain runs the length.** All movement is then across the 22″ width.
- Keep sapwood and gum streaks toward the long edges, where the oval cuts most of them away. The four corners of the blank are waste in the oval version (about a fifth of the blank).
- Buy 5/4 for a ⅞″ top. A 13/16″ top from good 4/4 also works: the bevel rise becomes 7/16″ and the leg 1/16″ longer.

## Cut list

Finished sizes for the Domino version, where an apron's cut length is its shoulder-to-shoulder length.

| Part | Qty | Size | Stock |
|---|---|---|---|
| Top boards | 4 | ⅞″ × 5¾″ × 49″, glued to a 23″ × 49″ blank, cut to 48″ × 22″ | 5/4 cherry |
| Legs | 4 | 1¾″ × 1¾″ × 16⅛″ | 8/4 cherry |
| Long aprons | 2 | ¾″ × 3″ × 30½″ | 4/4 cherry |
| End aprons | 2 | ¾″ × 3″ × 11½″ | 4/4 cherry |
| Buttons | 8 | ⅞″ × 1¼″ × 1¾″ | top offcuts |
| Dominos | 16 | 8 × 40 mm | |
| *Shelf:* end stretchers | 2 | ¾″ × 1¼″ × 12 7/16″, ends trimmed 3.5° | 4/4 cherry |
| *Shelf:* slats | 5 | ¾″ × 1⅞″ × 33⅝″ | 4/4 cherry |
| *Shelf:* Dominos | 4 | 6 × 40 mm | |

**Hand-cut version:** add two ⅞″ tenons to each apron, so the long aprons are cut 32¼″ and the end aprons 13¼″. The shoulder lengths do not change.

**Board feet** (rough, before waste; buy about 30% over): 5/4, 10.7 (buy 14); 8/4, 1.9 (buy 2½); 4/4, 2.0 (buy 2¾); shelf, another 2.8 of 4/4 (buy 3¾) (**derived**, waste allowance **est.**).

## Joinery

**Legs to aprons, Domino (primary).** Two 8×40 Dominos at each apron end, centred on the apron's ¾″ thickness, with their centres ¾″ and 2¼″ below the apron's top edge (1″ and 2½″ below the leg top). Plunge 20 mm into the leg and 20 mm into the apron. The apron is set back 3/16″, so the mortise sits 0.41″ to 0.72″ from the leg's outside face. Mortises from the two adjacent faces stop 0.24″ short of each other, so there is **no need to stagger them**. Set the 3/16″ set-back with a spacer under the Domino's fence or by referencing the leg and the apron from their inside faces.

**Legs to aprons, hand-cut (alternative).** A 5/16″ × 2¼″ tenon, ⅞″ long, in a mortise 15/16″ deep on the same centre line, with ⅜″ shoulders top and bottom. The two mortises pass with 3/32″ between them, so the tenon tips are not mitred. The ¼″ shadow line already keeps the mortise ⅝″ below the leg top, so no haunch is needed.

**Top.** The top rests on the four leg tops and is held down by eight buttons: three along each long apron and one at the middle of each end apron. Each button is ⅞″ thick (a top offcut) with a tongue that sits in an 8 mm Domino slot, 12 mm deep, cut 5/16″ below the apron's top edge on its inside face. The two end-apron buttons fit snug and keep the top centred. The six long-apron buttons stand ⅛″ off the apron, because the top moves about 0.22″ across its width through the year, half of that at each long side (black cherry, flatsawn, 0.00248 per 1% moisture content, over a 4% swing; **est.**). Make the tongue a hair low so the screw pulls the top down onto the legs. **Do not glue the top.**

**Shelf (optional).** The end stretchers meet the legs' tapered inside faces, so their ends are cut 3.5° off square. A Domino referenced from that angled end and from the tapered leg face lines up on its own: one 6×40 per end, 15 mm into the leg. Scribe the stretcher lengths from the dry-fitted end frames instead of trusting the table above. The slats lie on the stretchers, flush with their outside faces, and are screwed up from below through counterbored holes.

## Build sequence

1. **Top.** Mill, joint and glue the four boards. Flatten to ⅞″.
2. **Legs.** Mill four 1¾″ squares from 8/4, rift-sawn if the board allows so all four faces look alike. Mark the outside corner of each and lay them out as two mirrored pairs.
3. **Leg mortises.** Cut all the Domino mortises while the legs are still square: aprons on the two inside faces, and the stretcher mortise position marked for later.
4. **Aprons.** Cut to length, mortise the ends, and cut the eight button slots on the inside faces.
5. **Taper the legs.** Mark 3¾″ down from the top and a 1″ square at the foot. Saw the two inside faces on the band saw or with a taper jig and plane to the line.
6. **Shelf, if wanted.** Dry-fit the end frames, scribe the stretchers, cut their ends at 3.5° and mortise the stretchers and the legs.
7. **Glue-up.** Glue the two end frames first (two legs, an end apron, a stretcher), then join them with the long aprons. Check the diagonals.
8. **Shape the top.** For the oval, print the template or plot the offsets below on the underside, saw outside the line and fair the edge with a spokeshave and a sanding block. A ¼″ plywood quarter pattern and a flush-trim bit also works. For the rectangle, saw and fair the four 3″ corners.
9. **Underbevel.** Draw one line 1″ in from the edge on the underside and another ⅜″ down from the top face on the edge. Plane or spokeshave between them. Ease the top arris and the leg arrises about 1/16″.
10. **Finish, then fit the top.** Screw on the buttons last.

**Oval offsets.** Half-width of the top, measured from the long centre line, at each distance from the centre (**derived**):

| From the centre | 0″ | 2″ | 4″ | 6″ | 8″ | 10″ | 12″ | 14″ | 16″ | 18″ | 20″ | 22″ | 24″ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Half-width | 11″ | 11″ | 10 15/16″ | 10⅞″ | 10 11/16″ | 10½″ | 10 3/16″ | 9¾″ | 9 3/16″ | 8 7/16″ | 7⅜″ | 5¾″ | 0″ |

The curve is steep past 22″, so use the printed template for the ends.

## Finish

Oil: a hardwax oil or an oil-and-varnish blend, three coats on the top and two on the base, finishing the underside of the top as well so both faces take up moisture alike. Cherry darkens over the first months, so keep objects from sitting in one place on the top for a while.

## Open questions

- **The room.** The 48″ × 22″ × 17″ size is a rule-of-thumb guess. Measure the sofa's length and seat height and the space in front of it before buying wood.
- **Oval or rectangle.** The base is the same, so this can wait until the blank is glued up.
- **The exponent.** 2.5 is my choice. Print the template and look at it on the floor; 2.2 is rounder and 3 is squarer. A different exponent or a larger frame must still keep the leg corners out of the bevel, which the script checks.
- **Tipping.** The 48 lb and 55 lb figures are estimates from the weights. If people will sit on it, shorten the overhangs or change to the rectangle on a longer frame.
- **Splayed legs.** Not used: splay puts compound angles on every apron joint, and the taper on the inside faces already gives the leaning look. Splay in one plane only is a possible later variant.
- **Shelf.** Slats spanning 32″ will deflect under a stack of books (about 1/16″ under 10 lb at mid-span on one slat, **est.**). A centre cross-bearer under the slats would fix that.
- **Racking.** Judged, not calculated. If the dry-fitted frame feels loose along its length, deepen the long aprons to 3½″.
- **Movement figure.** The coefficient and the 4% swing are handbook-style estimates, not measurements of this house.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [chosen, derived, est.]
  generators:
    - tools/woodworking/mcm_coffee_table_drawings.py
    - tools/woodworking/print_tiles.py (mcm-coffee-table-template.svg --ppi 40 --grid --crop 30,60,1010,520)
  notes: |
    A study in the mid-century modern idiom, not a copy of a named piece: the owner asked for a rectangular or oblong oval coffee table to go with the MCM entry studies, and gave no room or sofa size. No maker's page or reference piece was fetched for this plan, so nothing is (stated) and no external links are cited. **(chosen)** = a design decision of mine. **(derived)** = worked out from those so everything closes. **(est.)** = a rule of thumb, judgment or handbook-style figure (sizing rule, cherry movement coefficient 0.00248 tangential and 4% swing, density 35 lb/ft3, weights, tip loads, racking, slat sag). The drawings come from `tools/woodworking/mcm_coffee_table_drawings.py`; change a constant and re-run, and the SVGs and the printed numbers move together. The tables on this page are written by hand, so update them afterwards, and re-tile the template. The script refuses a frame whose leg corners come within 1 1/8 in of the oval's edge, apron Dominos or hand-cut mortises that meet inside the leg, a taper that starts in the apron joint, a button gap smaller than half the movement, buttons thicker than the top stock, slats that foul the legs, and a table that tips under 40 lb on the edge.
-->
