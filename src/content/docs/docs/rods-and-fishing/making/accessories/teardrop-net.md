---
title: 'Steam-Bent Teardrop Net with a Curved Handle (Proposed)'
sidebar:
  order: 46
---

A **proposed** one-hand landing net: the [tamo](/docs/rods-and-fishing/making/accessories/tamo-net/)'s sibling, drawn from a photo of a Western-style wooden net.

- **Hoop:** a teardrop, wide at the far end, its sides narrowing into a swollen handle head. It is steam-bent from one strip of **white oak** with the tamo's section, so the tamo's printed drill guide and groove scraper fit it.
- **Handle:** one piece of **cherry**. Its wedge-shaped head fills the gap between the legs, and its grip **curves 20° in the hoop's own plane**, where the tamo's curves out of it.
- **Bag:** the same Fishpond rubber bag, laced into a groove round the outside.

Nothing here has been built. Every number is tagged **(stated)** for a published figure, **(chosen)**, **(derived)** by the drawing script, or **(est.)**, which includes everything read off the photo. Most of the steaming method, the test bend and the lacing are the tamo's, so this page links to it instead of repeating them.

**What to expect.** The hoop is **10⅜″** across the outside and **14¾″** long inside, from the far end to the throat. The net is about **23¾″** long. The frame weighs about **5.0 oz (140 g)** without the bag **(est.)**.

**A bamboo hoop.** The same hoop can be laminated from four 1/16″ strips of Tonkin rod cane instead of steamed oak: see [Laminated Tonkin Bamboo Net Hoop](/docs/rods-and-fishing/making/accessories/bamboo-net-hoop/).

## What the photo shows, and what this plan does about it

| In the photo | Here |
|---|---|
| Egg-shaped hoop, the far end round and the sides running in toward the handle; inside length about 1.45 times the width **(est.)** | The same proportion: 14¾″ × 9⅞″ inside (1.49), sized to the bag's rim |
| The hoop meets the handle in a smooth concave flare; the handle's head is about twice as wide as the grip **(est.)** | A gentle reverse curve each side of the throat, and a head that tapers from 2⅜″ at the throat to 1⅛″ at the shoulder |
| The grip bends away from the hoop's axis in the hoop's plane, about 20 to 25°, mostly near the head, then runs nearly straight to a slightly flared butt **(est.)** | 20° over the first 3″ of the grip, straight to a butt that flares to 1 3/16″ |
| Laminated hoop and handle, in a striped wood that looks like zebrawood | One steam-bent white oak strip; a cherry handle (no imported woods) |
| A dark band with thin light rings on the grip | An optional band of rod-wrapping thread with trim rings |
| A brass pin in the end of the butt | A ⅛″ brass pin for a lanyard or a magnetic net release |
| Black nylon mesh bag | The Fishpond rubber bag from the tamo |

The giraffe and the oxpecker in the lower half of the picture are not part of the net, so I left them out.

## The finished net

Drawn from the plan dimensions; not a photograph. Click any drawing for full size.

[![Plan and side view of the teardrop net: egg-shaped white oak hoop, legs either side of a cherry head under two thread wraps, a grip curving 20 degrees in the hoop's plane with an optional wrapped band, and the bag hanging below](/static/woodworking/teardrop-net-overview.svg)](/static/woodworking/teardrop-net-overview.svg)

## How it goes together

- **Hoop.** One strip, **¼″ × ⅝″**, 44½″ long before trimming. From the far end:
  - a 180° **head arc** of 5 1/16″ radius;
  - a **side arc** each side, of 11⅛″ radius, that brings the sides in to 41° off the axis;
  - a 29° **reverse curve** each side at the throat, of 5½″ radius, that turns them to 12°;
  - two straight 3″ **legs**.

  The steel strap protects every curve but the two reverse curves. Those are the same 5½″, 22-times-thickness bend as the tamo's neck, for the same reason ([why](/docs/rods-and-fishing/making/accessories/tamo-net/#why-the-neck-is-unstrapped-and-why-5)).
- **Head.** The handle's first 3″ is a cherry wedge, ⅝″ deep, that fills the V between the legs: 1⅞″ wide at the throat and ⅝″ at the shoulder. The legs are epoxied to its sides, pinned with two ⅛″ dowels and bound with two thread wraps. Seen from above, the head is oak, cherry, oak, tapering into the grip, which is the photo's flare.
- **Grip.** Below the shoulder the cherry carries on alone, 1⅛″ wide and swelling from ⅝″ to 15/16″ deep, and curves 20° in the hoop's plane. A curve in plane is cut into the part with the template, not bent: the hoop and its form stay symmetrical, and only the handle is handed.
- **Bag.** Laced through 38 holes from a groove on the outside face, as on the tamo. Across the throat it is laced through one 3/32″ hole through the head's depth, just below its top edge.

## Drawings

[![Bending form in plan: a one-layer ply form shaped like the inside of the teardrop, keepers and wedges, a steel strap, two cauls at the throat and a hardwood wedge spacer between the legs, on a 14 by 22 inch base](/static/woodworking/teardrop-net-form.svg)](/static/woodworking/teardrop-net-form.svg)

[![Sections through the head at the throat and at the shoulder, and grip sections at stations A to E](/static/woodworking/teardrop-net-details.svg)](/static/woodworking/teardrop-net-details.svg)

The hoop's own section, with the groove, a hole and the cord, is on the [tamo page](/docs/rods-and-fishing/making/accessories/tamo-net/#drawings): the strip is the same.

**Full-size templates**, on letter sheets with a 1″ grid. Print at 100 % and check the scale bar.

- [teardrop-net-form-template-print.pdf](/static/woodworking/teardrop-net-form-template-print.pdf) (six sheets, from [the SVG](/static/woodworking/teardrop-net-form-template.svg)). It has the form, the cauls and the wedge spacer as cut lines, the strip, keepers and tip block as thin lines, the throat and shoulder lines, and a red tick at each lacing hole.
- [teardrop-net-handle-template-print.pdf](/static/woodworking/teardrop-net-handle-template-print.pdf) (four sheets, from [the SVG](/static/woodworking/teardrop-net-handle-template.svg)). It has the plan profile on the blank's outline, with the stations, the dowel lines and the lacing hole, and the depth profile measured along the grip.

The drawings come from `tools/woodworking/teardrop_net_drawings.py`. It solves the head arc's radius from the bag's rim, and the sides' angle so that the legs close on a ⅝″ shoulder. It refuses to draw if:

- any bend is tighter than 20 times the thickness;
- the strip's section differs from the tamo's;
- the head is too wide;
- the handle outgrows its blank;
- the wedge spacer runs out to a point;
- the form does not fit its base.

## Numbers

| Item | Value |
|---|---|
| Bag | Fishpond Nomad replacement rubber net, **12½″** (NRRN-12.5), **9″ deep**, with 50 lb Dacron and a needle **(stated)** ([FishUSA](https://www.fishusa.com/Fishpond-Nomad-Replacement-Rubber-Net/)); rim **39″** from a retailer listing **(est.)**: measure yours |
| Hoop, inside | **9⅞″** wide, **14¾″** from the far end to the throat; inside perimeter **38.95″**, including the 1⅞″ across the head **(derived)** |
| Hoop, outside | **10⅜″** wide **(derived)** |
| Strip | white oak, **¼″ × ⅝″**, the tamo's section **(chosen)**; cut **44½″**, which includes ½″ at each end for the strap's stops **(derived)** |
| Head arc | radius **5 1/16″** on the centreline, 180°: 20.2 times the thickness, strapped **(derived)** |
| Side arcs | radius **11⅛″** (2.2 times the head arc), 41° each: 44.6 times the thickness **(chosen, derived)** |
| Throat | reverse curve, radius **5½″**, 29° each side: 22 times the thickness, not strapped **(chosen, derived)** |
| Legs | **3″** each, converging at **12°** a side **(chosen)** |
| Head of the handle | cherry, **⅝″** deep; **1⅞″** wide at the throat, **⅝″** at the shoulder. With the legs: **2⅜″** at the throat, **1⅛″** at the shoulder **(derived)** |
| Lacing | **38** holes, 3/32″, **0.994″** apart on the centreline, groove 3/32″ × 1/16″, as on the tamo; plus **one** hole through the head's depth, 7/32″ below its top edge **(derived, chosen)** |
| Grip | **6″** from the shoulder to the butt. It curves **20°** in the hoop's plane over its first **3″** (radius 8 9/16″), then runs straight. The butt sits **1 9/16″** off the hoop's axis **(chosen, derived)** |
| Grip stations | A **1⅛″ × ⅝″** at the shoulder; B, 1¼″: **1 1/16″ × 13/16″** (3.08″ round); C, 3″: **1⅛″ × 15/16″** (3.37″); D, 5 3/16″: **1″ × ⅞″** (3.10″); E, the butt: **1 3/16″ × 15/16″** (3.48″) **(chosen)** |
| Pins | two **⅛″** dowels through leg, head and leg, ¾″ and 2¼″ above the shoulder; a **⅛″** brass pin in the butt **(chosen)** |
| Accent band, optional | rod-wrapping thread on the grip from 2½″ to 5 5/16″ below the shoulder, with five trim rings **(chosen)** |
| Overall | about **23¾″** from the far end to the butt **(derived)** |
| Weight | frame about **140 g (5.0 oz)**: white oak at 0.68 g/cm³ and cherry at 0.56, no bag **(est.)** |

## Printed parts

| Part | File | Qty | Preview |
|---|---|---|---|
| Handle template, 6 mm: head wedge, shoulders and the curved grip; awl holes for the dowels, the throat's lacing hole and stations B to E | [`teardrop_handle_template.stl`](/static/woodworking-3d/teardrop_handle_template.stl) | **1** | <img src="/static/woodworking-3d/previews/teardrop_handle_template.png" width="120"> |
| Grip gauge: stations B to E cut out of one plate, 0.3 mm over size | [`teardrop_grip_gauge.stl`](/static/woodworking-3d/teardrop_grip_gauge.stl) | **1** | <img src="/static/woodworking-3d/previews/teardrop_grip_gauge.png" width="120"> |
| Lacing-hole drill guide | the tamo's [`tamo_drill_guide.stl`](/static/woodworking-3d/tamo_drill_guide.stl) | **1** (or the one you already printed) | <img src="/static/woodworking-3d/previews/tamo_drill_guide.png" width="120"> |
| Groove scraper | the tamo's [`tamo_groove_scraper.stl`](/static/woodworking-3d/tamo_groove_scraper.stl) | **1** (or the one you already printed) | <img src="/static/woodworking-3d/previews/tamo_groove_scraper.png" width="120"> |

The two new parts come to about **67 g** of PETG **(derived)**. Print settings, and the notes on the drill guide's brass bushing and the scraper's cutter, are on the [tamo page](/docs/rods-and-fishing/making/accessories/tamo-net/#printed-parts). The template is 226 mm long and prints flat.

The source is [`generate_teardrop_net_stls.py`](/static/woodworking-3d/generate_teardrop_net_stls.py) (`pip install manifold3d trimesh numpy matplotlib`). It imports the drawing script for the outline and sections, checks that the template matches the drawn outline and fits the plate, and that the strip's section still matches the tamo's jigs.

## Materials

Not priced. The list is the tamo's with these changes:

| Item | Qty | Notes |
|---|---|---|
| White oak, 4/4, straight-grained, air-dried | one board about 4″ × 5′ | four strips, ¼″ × ⅝″ × 46″ (one test, one to use, two spare) |
| **Cherry**, 5/4 | a 4½″ × 11″ piece | handle blank, milled to 1″ × 4″ × 10″ |
| Fishpond Nomad replacement rubber net, 12½″ (NRRN-12.5) | 1 | as on the tamo |
| Baltic birch ply, ¾″ | about 2′ × 4′ | form and its 14″ × 22″ base |
| Hardwood scrap | | two cauls, a wedge spacer (1⅞″ tapering over 3¾″), six keepers, a tip block, six wedges |
| Steel strap, 1″ × 0.025–0.032″ | 46″ | with narrow end stops: the two strip ends finish only about 7/16″ apart |
| Brass rod, ⅛″ | 1″ | the butt pin |
| Rod-wrapping thread: a dark colour for the band and wraps, a light one for the trim rings | 1 spool each | |
| Epoxy, ⅛″ dowel, marine spar varnish, packing tape, wax paper, PETG | | as on the tamo |

## Build sequence

1. **Measure the bag's rim** and count its meshes. If the rim is not 39″, set `BAG_RIM` and re-run both scripts, then re-tile the templates (`print_tiles.py … --ppi 40 --grid`). If 38 holes don't suit the mesh count, change `HOLE_PITCH`.
2. **Print** the templates and the parts. If you already printed the tamo's drill guide and scraper, use those.
3. **Make the form** as for the tamo: glue the template to ¾″ ply, bandsaw it and sand to the line. Cut the cauls and the wedge spacer from hardwood. Screw the form and the spacer to the base on the centreline and screw the keepers down. Tape every face the strip touches.
4. **Make the strap** with end stops no wider than ½″, because the strip's ends nearly meet below the spacer. Tape its face so the oak does not stain.
5. **Mill the strips**, ¼″ × ⅝″ × 46″, and mark each one's middle.
6. **Test bend** a spare strip as on the tamo. Look hardest at the **inside face at the throat**, the only unstrapped bend ([tamo: test bend](/docs/rods-and-fishing/making/accessories/tamo-net/#test-bend)).
7. **Bend.** Steam the strip for about 20 minutes **(est.)**, and work quickly:
   1. Clamp the strip's middle and the strap at the tip block.
   2. Pull both handles round the head arc and down the side arcs together.
   3. Set the cauls into the throat and clamp them together across the legs, so they close on the wedge spacer.
   4. Wedge the keepers.
   5. When the strip is cool, slide the strap out.
8. **Dry it on the form** for at least three days **(est.)**, a week if you can.
9. **Make the handle.** Mill the cherry to 1″ × 4″ × 10″.
   1. While the blank is still square, mark the head's 3″ and cut both its faces down to **⅝″**, centred: two tenon-style passes on the table saw or bandsaw. Stop ⅛″ short of the shoulder line; the step blends into the grip's swell later. Measure the dried strip's depth and match it, rather than trusting ⅝″.
   2. Trace the plan template, grain running along the head.
   3. Bandsaw the profile and sand to the line.
   4. Drill the lacing hole through the head's depth, and the ⅛″ hole in the butt for the brass pin.
   5. Leave the grip square for now, for clamping.
10. **Fit the legs.** Take the hoop off the form and lay the head between the legs. Mark the shoulder line from the template and cut both legs square to the hoop's axis, so they butt the shoulders.
11. **Glue up** as on the tamo: sand both faces, wipe with alcohol, epoxy thickened lightly with 406, cauls and clamps. Check the hoop lies flat on the template.
12. **Pin** with two ⅛″ dowels at the template's lines, drilled on the drill press with the net supported flat.
13. **Shape the grip** with a spokeshave, rasp and file until each opening of the gauge slides on at its station. Blend the head's ⅝″ into the grip's swell between A and B. Fair the flare where the hoop's outside face runs into the head. Round all corners of the head and grip.
14. **Cut the groove and drill the holes** as on the tamo:
    1. Run the scraper from throat to throat.
    2. Scribe the centreline on the top face.
    3. Set dividers to **0.994″** and step off from half that either side of the far end.
    4. Drill each hole through the guide.
15. **Wrap** the two bands over the head. If you want the accent band, wrap it now, from 2½″ to 5 5/16″ below the shoulder, with five light trim rings. Epoxy the brass pin into the butt.
16. **Finish** with marine spar varnish: a thinned first coat, then at least six coats, varnish pushed through every hole, the wraps coated with the wood.
17. **Lace the bag** as on the tamo. At the throat, take the cord through the hole in the head and over its top edge.

## Safety

As on the tamo: steam burns, a strap under load, epoxy and varnish rags. The handle's curve means a bandsaw cut across short grain at the butt end, so support the blank and feed slowly there.

## Open questions

- **Every proportion from the photo is estimated.** No scale is shown, and the camera may have been at a slight angle to the hoop. If the shape matters, give me the net's maker or real dimensions and I'll redraw it.
- **Is the handle's curve really in the hoop's plane?** The hoop is seen almost face on and the handle bends visibly, so I read it that way. A curve out of the plane would look foreshortened in a face-on photo. If it is out of the plane, it is the tamo's construction with this hoop.
- **The bag's rim and mesh count**, as for the tamo.
- **Will the throat take an unstrapped bend at 22 times the thickness?** Only the test strip will tell.
- **Grain at the butt.** A 20° curve cut from a straight blank leaves the grain running out across the butt. Look for cherry whose grain sweeps the same way.
- **Head glue line.** The legs meet the head at 12°, so grain runs at 12° across each glue line. Epoxy, the dowels and the wraps should cover it, but it is untested.
- **The wrapped band** is decoration on a part the hand holds. Varnish or rod epoxy over it should keep it, but a grip band takes more wear than a guide wrap.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, derived, chosen, est.]
  generators:
    - tools/woodworking/teardrop_net_drawings.py
    - public/static/woodworking-3d/generate_teardrop_net_stls.py
    - tools/woodworking/print_tiles.py public/static/woodworking/teardrop-net-form-template.svg --ppi 40 --grid
    - tools/woodworking/print_tiles.py public/static/woodworking/teardrop-net-handle-template.svg --ppi 40 --grid
  sources:
    - brief: a net like the tamo but in the style of a supplied photo of a teardrop wooden net with a curved handle (2026-12-12). The photo shows a laminated striped-wood net with a black mesh bag, a dark ringed band on the grip and a brass butt pin; its lower half (a giraffe with an oxpecker) is not part of the net and was ignored
    - all proportions read off that photo are (est.): hoop length to width about 1.45, head about twice the grip's width, grip bend about 20-25 degrees in the hoop's plane
    - bag, strip section, groove, holes, steaming and lacing: see tamo-net.md and its sources
  notes: |
    (stated) = a published figure. (derived) = computed by the drawing script. (chosen) = a design
    decision. (est.) = an estimate to replace with a measurement. The strip section is imported from
    tamo_net_drawings.py so the tamo's drill guide and groove scraper fit; the script asserts it. Tables
    are written by hand: re-run both scripts and update them after changing a constant.
-->
