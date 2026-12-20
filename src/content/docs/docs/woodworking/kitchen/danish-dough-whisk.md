---
title: 'Danish Dough Whisks, Four Gifts (Proposed)'
sidebar:
  order: 49
---

A **proposed** batch of four Danish dough whiskers for Christmas 2026: a turned hardwood handle, a short brass ferrule, and two nested loops of stainless wire. The wire gets formed around two plywood forms, and the four wire ends go into one epoxied hole in the handle. Nothing here has been built.

The proportions come from retail photos (a whisk in a hand, and two whiskers side by side), so every number is **(est.)** until the first test whisk is held in a hand. Other tags: **(chosen)** for a design decision, **(derived)** for a number worked out from others by the drawing script. The wire, the tube and their sizes are **(unverified)** until they are bought: nothing was checked against a supplier's page.

## The finished whisk

Drawn from the plan dimensions; not a photograph. Click any drawing for full size.

[![Plan view of the whisk: a long tapered handle, a short brass ferrule, and a large teardrop loop of wire with a smaller, twisted one inside it and a small curl at its tip](/static/woodworking/danish-whisk-overview.svg)](/static/woodworking/danish-whisk-overview.svg)

- **Overall:** **13⅛″** **(chosen)**: an 8″ handle, a ¾″ ferrule and a 4⅜″ head.
- **Handle:** a long, straight taper, thickest at the ferrule: **¾″** at the shoulder, ⅝″ at 4″ from the butt, ½″ at 5/16″ from it, with a rounded butt **(est.)**.
- **Head:** an outer loop **2¾″ wide** and 4⅜″ long, and an inner loop 1 11/16″ wide and 3″ long, **twisted 35° about the handle axis** so it lies at an angle to the outer one. A small **⅝″ curl** sits at the inner loop's tip **(est.)**.

## What I read from the photos

- **Outer loop:** one large teardrop, flat, narrowing to the ferrule.
- **Inner loop:** a smaller teardrop that is **not in the outer loop's plane**. In the hand photo it looks nearly edge-on, and in the pair it sits at a visible angle. I drew **35°** **(est.)**.
- **Curl:** a small round ring in the inner loop, near its tip, seen in all three photos. Whether the wire crosses itself there or just loops once is not clear. This plan makes it a ⅝″ ring formed round a mandrel at the tip **(chosen)**.
- **Ferrule:** a short band, about as wide as the handle's top, so this plan turns the shoulder to the tube's outside diameter. It looks like stainless; this plan uses **brass** **(chosen)**.
- **Handle:** a long slender taper, widest at the ferrule, with a rounded butt. The two in the pair are of different lengths and thicknesses, so there is no single right size.
- **Still unclear:** whether the wires pass through a small eye at the ferrule or go straight into it. This plan has them go straight in.

## How it goes together

- **Handle.** One piece of hardwood turned between centres, tapering from the butt up to a **¾″ shoulder**, with a **0.718″ tenon**, ¾″ long, that goes inside the ferrule **(derived)**.
- **Ferrule.** A ¾″ length of **¾″ OD brass tube**, 0.014″ wall **(unverified)**, epoxied over the tenon. Turn the shoulder to the tube's outside diameter so the two meet flush.
- **Hole.** A **5/16″** hole **1⅜″ deep** is drilled in the tenon's end face, so it runs 5/8″ into the handle behind the shoulder. The four wire tails go in together: the outer loop's two on the outside, the inner loop's two between them, turned to match the 35° twist. Each tail runs **1¼″** in and is **kinked ¼″** at the end so it cannot pull out.
- **Loops.** Each is one piece of **1/16″ stainless wire** bent flat round a plywood form. The inner loop is twisted at the neck, after forming, and the curl is made at its tip round a ⅝″ rod. The drawing script checks, in three dimensions, that the inner loop clears the outer by at least a wire's width (the closest approach is **0.070″**), and that no bend is tighter than 3 wire diameters. The tightest is **7× (inner loop)** **(derived)**.

[![Section through the ferrule joint: a shoulder, a tenon inside a brass tube, an epoxy-filled hole and four wire tails, each kinked at its buried end](/static/woodworking/danish-whisk-details.svg)](/static/woodworking/danish-whisk-details.svg)

**Full-size template**, two letter sheets with a 1″ grid. Print at 100 % and check the scale bar: [danish-whisk-template-print.pdf](/static/woodworking/danish-whisk-template-print.pdf) (from [the SVG](/static/woodworking/danish-whisk-template.svg)). It has the handle outline with stations, the wire centrelines, and the edge of each bending form in red. The forms are flat; the twist is put in afterwards.

The drawings come from `tools/woodworking/danish_whisk_drawings.py`. Edit its constants and re-run; it prints the wire lengths below and refuses to draw if the loops collide in three dimensions, a bend is too tight, the tails don't fit the hole or the tenon wall is too thin.

## Numbers

| Item | Value |
|---|---|
| Overall length | **13⅛″** **(chosen)** |
| Handle | 8″ butt to shoulder, a long taper: ø½″ at the butt end, ø9/16″ at 2″, ø⅝″ at 4″, ø11/16″ at 6″, **ø¾″** at the shoulder **(est.)** |
| Wire | **1/16″ (1.6 mm) 304 stainless, soft/annealed temper** **(unverified)**. Hard spring temper will not form by hand |
| Outer loop | 4⅜″ long × 2¾″ wide; perimeter **10.9″**; cut **13⅞″** with tails and kinks **(derived)** |
| Inner loop | 3″ long × 1 11/16″ wide, twisted **35°** **(est.)**; perimeter **7.3″**; with the curl (⅝″ ring, about 1.9″ of wire), cut **12⅛″** **(derived)** |
| Wire per whisk | **26.0″ (2⅙ ft)** **(derived)** |
| Wire to buy | four whisks, a test whisk and spares: **13.0 ft** (6 × 26.0″) **(derived)**, so buy **25 ft** |
| Ferrule | ¾″ OD brass tube, ¾″ long **(unverified)** |
| Tenon | **0.718″** dia., ¾″ long: the tube's inside diameter (0.722″) less 0.004″ **(derived)**. Check with your own tube and a caliper before turning |
| Hole | 5/16″ × 1⅜″ deep, drilled after turning **(chosen)** |
| Tails | 1¼″ in the hole, last ¼″ kinked **(chosen)** |

## Cut list

| Part | Qty | Size | Material | Notes |
|---|---|---|---|---|
| Handle blank | 4 | 1¼″ × 1¼″ × 9″ | cherry, hard maple or white oak | straight grain along the length; tenon end at the tailstock |
| Test handle | 1 | 1¼″ × 1¼″ × 9″ | pine or poplar scrap | for the test whisk |
| Ferrule | 5 | ¾″ OD tube × ¾″ | brass | cut square on the lathe or with a fine saw and file |
| Outer loop | 5 | 13⅞″ of wire | 1/16″ stainless | |
| Inner loop | 5 | 12⅛″ of wire | 1/16″ stainless | includes the curl |
| Forms | 2 | ½″ ply, about 5″ × 3″ | any plywood | one outer, one inner; cut to the red lines on the template |

**Lumber:** about **1 board foot**: a 5/4 × 5″ × 24″ piece of the chosen species gives the four blanks with room to spare **(derived)**. Cherry is the default here; maple is harder wearing.

## Shopping list

No prices: none were checked.

| Item | Qty | Note |
|---|---|---|
| 1/16″ 304 stainless wire, soft/annealed | 25 ft | **(unverified)**. Check the temper before ordering. |
| ¾″ OD brass tube | one 12″ length | hobby-shop (K&S-type) or hardware-store rack; check the wall and the inside diameter **(unverified)** |
| Epoxy | 1 small pack | **30-minute**, not 5-minute: you need time to seat four wires and a ferrule |
| Mineral oil and beeswax | | board butter or a home blend; ready to use at once |
| 5/16″ brad-point bit | 1 | |
| ⅝″ rod or dowel | 1 | mandrel for the curl |

## Build sequence

**Order the wire first.** It's the one thing that can't be made in the shop, and Christmas is 8 days off.

1. **Make the forms.** Print the template. Glue the two loop outlines to ½″ plywood, cut to the red lines on the band saw and sand to them. Round every edge a little so the wire doesn't catch.
2. **Test loops.** Bend one outer and one inner loop from the new wire. Hold the wire's middle at the form's tip with a thumb, pull both halves down the sides, and bring the tails together past the neck. Clamp them there. For the inner loop, first wrap one turn round the ⅝″ rod at the tip to make the curl, then form the sides. Stainless **springs back**, so expect the loop to open up; if it does, shave the form a little and try again. Then twist the inner loop 35° at the neck and see how it sits against the outer one. Record what worked.
3. **Test whisk** in pine, steps 4–10 below. Try it on a stiff dough. Change the constants if something is wrong, and re-run the script.
4. **Turn the handles.** Mount each blank between centres with the tenon end at the tailstock. Round it, turn the 8″ profile to the stations on the template (use the template as a story stick), then the shoulder and the tenon. Test the tenon in the tube, not on a number: it should push in with light friction.
5. **Drill the hole.** Hold the handle in a V-block or vise on the drill press and drill the 5/16″ hole 1⅜″ deep in the tenon's end face with the brad-point bit. Tape the depth.
6. **Sand** 120 to 320, then **oil** the handle with mineral oil. Keep oil off the tenon and out of the hole: wipe them clean, since epoxy won't hold on oil.
7. **Form the wire.** Make the loops for all four whiskers. Kink the last ¼″ of each tail, outer-loop tails away from the axis and inner-loop tails the other way, as in the section drawing. Twist each inner loop to the angle you settled on with the test whisk, then check that all four tails slide into a 5/16″ hole together.
8. **Dry fit** the wires, the ferrule and the handle. Mark which way the outer loop sits relative to the handle, and hold the inner loop's angle while you mark it.
9. **Epoxy.** Fill the hole, push the four tails in until the ferrule would seat, coat the tenon, then slide the ferrule on until it meets the shoulder. Wipe the squeeze-out off the wires and ferrule and check the loops' angles. Leave it to cure for a day, with the outer loop lying flat.
10. **Finish.** Rub in mineral oil and beeswax. Check the loops for sharp ends and rough epoxy.

**Schedule** (today is Thu 17 Dec 2026, Christmas is Fri 25 Dec). It runs only if the wire is in hand by the 19th.

| Day | Work |
|---|---|
| Thu 17 | order the wire and tube; print the template; cut the forms |
| Fri 18 – Sat 19 | test loops and the test whisk (steps 2–3) |
| Sun 20 | turn and drill the four handles (steps 4–5) |
| Mon 21 | sand, oil, form the wire (steps 6–7) |
| Tue 22 | epoxy all four (steps 8–9) |
| Wed 23 – Thu 24 | cure, oil with beeswax, wrap (step 10) |

## Care (to put in the card)

Hand wash and dry. The handle is oiled wood and the ferrule joint is epoxy: neither belongs in a dishwasher. Re-oil the handle now and then.

## Open questions

- Is the inner loop's 35° twist about right, and is its curl a single ring or a crossing of the wire? The three photos don't settle either, so the test whisk will.
- Which wire is actually stocked locally, and in what temper? A stiffer or thicker wire needs a larger hole and a rethink of the bend-radius check.
- What is the brass tube's true inside diameter? The tenon follows it.
- Does the Sherline take a 9″ blank between centres, or does it need the longer bed? If not, rough the blank to an octagon with a block plane and sand it round.
- Is a ½–¾″ taper enough to grip? The photos show a slender handle; check on the test whisk with the recipient's hands in mind.

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
provenance:
  generator: tools/woodworking/danish_whisk_drawings.py
  tags: (est.) read off a retail photo; (chosen) a design decision; (derived) worked out by the script; (unverified) not checked against a supplier
  sources: one product photo supplied by the owner (loops, ferrule, handle taper)
-->
