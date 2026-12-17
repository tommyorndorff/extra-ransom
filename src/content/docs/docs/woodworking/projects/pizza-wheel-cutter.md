---
title: 'Pizza Wheel Cutter (Proposed)'
sidebar:
  order: 50
---

A **proposed** pizza cutter: a turned hardwood handle, two flat stainless arms, and a **bought 4″ replacement wheel** on a screw axle. The handle and arms are the shop work; the wheel is bought because a good edge is hard to make. Nothing here has been built.

**Measure the wheel first.** None of the replacement-wheel listings I found gives a bore size or a thickness, and the design hangs on both. They are **(est.)** here: bore ¼″, thickness 0.040″. The plan is to buy the wheel, measure it, put the numbers in `tools/woodworking/pizza_cutter_drawings.py` and re-run it. Other tags: **(chosen)** for a design decision, **(derived)** for a number the script works out, **(unverified)** for stock I haven't confirmed.

## The finished cutter

Drawn from the plan dimensions; not a photograph. Click any drawing for full size.

[![Side view of the cutter: a turned handle swelling to 1 inch, two flat steel arms running to a 4 inch wheel on a screw axle](/static/woodworking/pizza-cutter-overview.svg)](/static/woodworking/pizza-cutter-overview.svg)

- **Overall:** **9.6″** **(derived)**: a 5½″ handle, 2.05″ from its end face to the axle, and the wheel's 2″ radius beyond.
- **Grip height:** the axle is on the handle's axis and the wheel is 2″ in radius, so the handle's underside sits about **1½″** above the pizza **(derived)**. That is room for knuckles. Hold it a little tilted up; a cardboard mock-up will tell you how much.
- **No thumb guard** **(chosen)**. It keeps the plan simple, but it makes this a plain, sharp tool.

## How it goes together

- **Handle.** Cherry or hard maple, turned between centres: ø⅞″ at the end that holds the arms, **1″** through the middle, 5½″ long **(chosen)**.
- **Yoke.** Two arms of **1/8″ × ½″** stainless flat bar, 3.30″ long, with a **1/16″ spacer** between them where they are buried in the handle. The stack is **5/16″ thick** and goes into a **1″-deep mortise** in the handle's end **(derived)**. A **1/8″ cross pin** through the handle and the stack, 1/2″ from the end face, keeps it from pulling out, and epoxy holds it.
- **Wheel.** It sits in the 1/16″ gap between the arms. The gap is the wheel's thickness plus 0.010″ either side; the script gives 0.060″, and the 1/16″ spacer makes it 0.0625″.
- **Axle.** A **stainless Chicago screw** (a post and screw) whose barrel is about 0.31″ long and a few thousandths under the wheel's bore. It passes through both arms and the wheel. The wheel spins on the barrel. It goes in last, after the epoxy has cured.
- **Clearance.** The wheel's rim has to clear the handle's end corner, and the script asserts this: the corner is 2.1″ from the axle against a 2″ radius.

[![Handle end seen from above: a mortise holding two steel arms and a spacer, a cross pin through the handle, and the wheel's edge in the gap between the arms](/static/woodworking/pizza-cutter-details.svg)](/static/woodworking/pizza-cutter-details.svg)

**Full-size template**, one letter sheet with a 1″ grid. Print at 100 % and check the scale bar: [pizza-cutter-template-print.pdf](/static/woodworking/pizza-cutter-template-print.pdf) (from [the SVG](/static/woodworking/pizza-cutter-template.svg)). It has the handle outline with stations and the arm with its two holes.

The drawings come from `tools/woodworking/pizza_cutter_drawings.py`. It refuses to draw if the wheel would hit the handle, if less than 0.12″ of wood is left round the tang at the end face (it is **0.143″**), or if the arm is too narrow round the axle hole.

## Numbers

| Item | Value |
|---|---|
| Wheel | **4″** stainless replacement wheel, plain and flat. Bore ¼″ and thickness 0.040″ **(est.)**, to be measured |
| Handle | 5½″; ø⅝″ at the butt, **ø1″** from 1½″ to 3″, ø15/16″ at 4½″, **ø⅞″** at the end face **(chosen)** |
| Arms | 2 × 1/8″ × ½″ × **3.30″** 304 stainless flat bar **(unverified)**; a ⅛″ hole at 0.5″ from the buried end, an axle hole ø0.245″ at 3.05″ **(derived)** |
| Spacer | 1/16″ strip, ½″ × 1″, stainless or brass **(chosen)** |
| Tang | arm + spacer + arm = **0.310″** (5/16″ with the 1/16″ spacer) × ½″ **(derived)** |
| Mortise | 5/16″ × about ½″ × **1″** deep. File it a hair wide so the tang slides in with epoxy room **(chosen)** |
| Axle | stainless Chicago screw, barrel ø0.245″ × 0.31″ **(derived)**. Size it to the bore you measure |
| End face to axle | **2.05″** **(derived)** |
| Wood left round the tang | **0.143″** at the end face **(derived)** |

## Cut list

| Part | Qty | Size | Material | Notes |
|---|---|---|---|---|
| Handle blank | 1 | 1¼″ × 1¼″ × 6½″ | cherry or hard maple | straight grain; leaves room to part off the butt |
| Arm | 2 | 1/8″ × ½″ × 3.30″ | 304 stainless flat bar | round the axle end; drill both together |
| Spacer | 1 | 1/16″ × ½″ × 1″ | stainless or brass strip | |
| Cross pin | 1 | ø1/8″ × 1″ | stainless or brass rod | cut to the handle's width, ends flush |

## Shopping list

No prices: none were checked.

| Item | Note |
|---|---|
| 4″ replacement wheel | [Dexter-Russell 18010](https://www.webstaurantstore.com/dexter-russell-18010-4-pizza-cutter-replacement-blade/21018010.html) or [American Metalcraft PCW4](https://www.webstaurantstore.com/american-metalcraft-pcw4-4-stainless-steel-pizza-cutter-replacement-blade/69332864.html). Neither listing gives the bore, and the American Metalcraft one is made for their own cutters. **Buy this first and measure it.** Skip the Mercer M18605: it is high-carbon steel, not stainless |
| 1/8″ × ½″ 304 stainless flat bar | 12″ is plenty **(unverified)** |
| 1/16″ stainless or brass strip | a scrap does it |
| ø1/8″ stainless or brass rod | |
| Stainless Chicago screw | barrel diameter to match the bore **(unverified)**: this may be the hardest part to find |
| Epoxy | 30-minute |
| Mineral oil and beeswax | |

## Build sequence

1. **Buy the wheel and measure it.** Record the bore, the thickness and the diameter with a caliper, and check whether it is flat or dished. Put them in the script's constants, re-run it, and print the template. If the wheel is dished or has a raised hub, the 1/16″ gap won't do and the arms need spreading.
2. **Turn the handle** between centres with the end face at the tailstock. Follow the template as a story stick. Leave the end face square and flat: the arms and the epoxy bear on it.
3. **Cut the mortise** with a 5/16″ chisel in the mortiser, with the handle held in a V-block. It is 1″ deep and about ½″ long. Dry-fit the stack and ease it with a small file until it slides in.
4. **Drill the cross hole** ø1/8″ through the handle, 1/2″ from the end face, across the mortise's narrow direction.
5. **Make the arms.** Cut, round the axle end, drill both holes through the two arms clamped together, and deburr. Stainless wants slow speed and cutting oil.
6. **Dry-assemble** the arms, spacer, wheel and axle. The wheel should spin freely and wobble only a few thousandths. If the Chicago screw doesn't take, change the barrel.
7. **Epoxy the tang.** Leave the wheel out. Fill the mortise, push in the arms with the spacer between them, and push the pin through. Wipe off squeeze-out and keep the arms parallel and the gap even. Leave it to cure for a day.
8. **Finish the handle** with mineral oil and beeswax; keep it off the arms.
9. **Fit the wheel** and tighten the axle. Test it on a real pizza.

## Care

Hand wash and dry. The handle is oiled wood and the arms are held by epoxy, so neither belongs in a dishwasher. Check that the axle screw hasn't loosened.

## Open questions

- What are the wheel's bore, thickness and flatness? Everything on the axle follows.
- Is there a stainless Chicago screw at that barrel diameter? If not, use a ø1/4″ stainless pin with a washer and a peened or pinned end.
- Is 5½″ the right handle length, and is ø⅞″ thick enough at the end for the stack? Check on a pine mock-up.
- Should it get a thumb guard? It would add a part: a shaped brass or stainless plate fixed to the arms.
- Do you want stainless arms (slow to cut) or brass (easy, but it tarnishes)?

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
provenance:
  generator: tools/woodworking/pizza_cutter_drawings.py
  tags: (est.) guessed until the wheel is measured; (chosen) a design decision; (derived) worked out by the script; (unverified) not checked against a supplier
  sources: retailer listings for 4 in replacement pizza-cutter wheels (diameter only; no bore or thickness published)
-->
