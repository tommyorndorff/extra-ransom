---
title: 'Laminated Tonkin Bamboo Net Hoop (Proposed)'
sidebar:
  order: 47
---

A **proposed** alternative hoop for the [tamo net](/docs/rods-and-fishing/making/accessories/tamo-net/) and the [teardrop net](/docs/rods-and-fishing/making/accessories/teardrop-net/), made from the **Tonkin cane** kept for six-sided fly rods instead of steamed white oak.

- **The shape and section stay the same.** The hoop has the same outline and the same **¼″ × ⅝″** section as the oak one. The handle, joint, groove, lacing holes, printed drill guide and scraper, and the bag are unchanged.
- **What changes is how the strip is made and bent.** A single ¼″ strip of cane will not take the hoop's bends. The hoop is a **bent lamination** instead: four strips **1/16″** thick, glued with epoxy round the net's own plywood form, under a ring of outer cauls.

Nothing here has been built. Every number is tagged **(stated)** for a published figure, **(chosen)**, **(derived)** by the drawing script, or **(est.)**.

The page covers only what differs from the oak hoop. Everything from the handle onward links back to the two net pages.

**What to expect.** The hoop looks like a rod blank's flats bent into a ring, with three fine glue lines on each face. The cane hoop weighs about **½ oz (14 g) more** than the oak one **(est.)**: Tonkin cane is denser than white oak. It should also be stiffer in its own plane **(est.)**.

## Why laminate

Bending stretches a strip's outside face by its thickness divided by twice the bend's radius. This is the strain at the tightest bend in each hoop **(derived)**:

| Hoop | Curve | One ¼″ strip | Tightest of four 1/16″ laminations |
|---|---|---|---|
| Tamo | head, 5 7/16″ radius | **2.30 %** | **0.58 %** (radius 86× its thickness) |
| Tamo | neck (reverse), 5½″ | **2.27 %** | **0.56 %** (90×) |
| Teardrop | head arc, 5 1/16″ | **2.47 %** | **0.63 %** (80×) |
| Teardrop | side arcs, 11⅛″ | 1.12 % | 0.28 % (177×) |
| Teardrop | throat (reverse), 5½″ | 2.27 % | 0.56 % (90×) |

- **Why a solid strip will not do.** Steam lets white oak's lignin soften enough to take about 2¼ % of strain against the strap. Cane's outside is a skin of dense, straight fibres, and they break rather than stretch **(est.)**. You can heat-bend a rod strip a few degrees to straighten a node. Bending a ¼″ solid strip a full 294° is a different thing.
- **Why four laminations work.** They each take a quarter of the strain, and the epoxy holds the shape. Strips 1/16″ thick bend round a 5″ form cold, by hand **(est.)**. The test lamination below checks that for your cane before you commit four good strips.

The script refuses any lamination over 0.8 % (`MAX_STRAIN`). Three laminations of 1/12″ would strain 0.83 % at the teardrop's head, so four is the fewest it accepts. Five of 0.05″ (`N_LAM = 5`, `LAM_T = 0.05`) take it down to about 0.5 %.

## Drawings

Drawn from the plan dimensions; not a photograph. Click any drawing for full size.

[![Left: a Tonkin culm in section, about 2 inches across, showing the enamel and the dense fibres under it, a first flat lamination cut just under the enamel and a second, dashed, from the pith side. Right: the hoop section at 8 to 1, four 1/16 inch laminations making 1/4 inch, three epoxy glue lines, the densest strips on the outside and inside faces, the groove cut through the outer lamination and a lacing hole through the rest](/static/woodworking/bamboo-hoop-section.svg)](/static/woodworking/bamboo-hoop-section.svg)

[![Both lamination forms on 17 by 22 inch bases: the tamo's and the teardrop's own plywood forms, throat cauls and spacers, with six numbered plywood caul segments round the head and sides of each, each pressed onto the stack by a wedge against a keeper](/static/woodworking/bamboo-hoop-forms.svg)](/static/woodworking/bamboo-hoop-forms.svg)

[![Node map: each hoop's strip drawn as a bar from end to end, grey legs at both ends, red keep-out zones over each throat curve, green elsewhere, and the tip marked in the middle](/static/woodworking/bamboo-hoop-node-map.svg)](/static/woodworking/bamboo-hoop-node-map.svg)

**Full-size caul templates**, nine letter sheets each with a 1″ grid. Print at 100 % and check the scale bar.

- [bamboo-hoop-tamo-caul-template-print.pdf](/static/woodworking/bamboo-hoop-tamo-caul-template-print.pdf) (from [the SVG](/static/woodworking/bamboo-hoop-tamo-caul-template.svg))
- [bamboo-hoop-teardrop-caul-template-print.pdf](/static/woodworking/bamboo-hoop-teardrop-caul-template-print.pdf) (from [the SVG](/static/woodworking/bamboo-hoop-teardrop-caul-template.svg))

Each template has the six caul segments, numbered, and the keepers and wedges as cut lines. The net's form, strip and throat cauls are thin lines, so you can lay it over the net's own form template and line them up.

The drawings come from `tools/woodworking/bamboo_hoop_drawings.py`. It imports the hoop shapes from the tamo and teardrop scripts, so a change to either net (its `BAG_RIM`, its section, its curves) carries through. Re-run all three scripts after changing one. It refuses to draw if:

- the laminations do not add up to the strip's thickness;
- the rough width is not wider than the finished depth;
- any lamination strains over 0.8 %;
- the laminations are too short for the hoop;
- the ring does not fit the base;
- a caul segment is too short to press evenly.

## Numbers

| Item | Value |
|---|---|
| Laminations | **4 × 1/16″ = ¼″**, rough **¾″** wide, cut **48″** for either hoop **(chosen)**. The glued hoop is planed to the nets' ⅝″ depth |
| Hoop strip, as cut | tamo **46⅞″**; teardrop **44½″** (from the net scripts). The rest of the 48″ is trimmed off **(derived)** |
| Stack order | **outer and inner** laminations: the densest strips, each cut just under the enamel, enamel side facing **out** of the stack; **two middle** laminations: pith-side strips are fine **(chosen)** |
| Why that order | the outside of the head and the inside of each throat curve are the faces in tension, and those take the densest fibres **(chosen)** |
| Culm | butt sections about **2″** across, so a ¾″ strip lies nearly flat. Flattening a ¾″ strip from a 2″ wall takes **0.073″** off its crown, so the strip under the enamel must start thicker than 1/16″ by that much **(derived, est.)** |
| Nodes | none in the **red zones** (each throat curve and ½″ either side); nodes in neighbouring laminations at least **2″** apart along the hoop **(chosen)** |
| Red zones, along the strip from its left end | tamo **3½–10″** and **36 15/16–43⅜″** of 46⅞″; teardrop **3–6 13/16″** and **37¾–41½″** of 44½″ **(derived)** |
| Legs, along the strip | tamo **0–4″** and **42⅞–46⅞″**; teardrop **0–3½″** and **41–44½″**. They are glued to the handle and can carry a node **(derived)** |
| Glue | **West System 105 with 206 slow hardener**, unthickened or with a pinch of 406 **(chosen)**; about **108 sq in** of glue face per hoop, both faces coated **(derived)** |
| Outer cauls | **6** plywood segments per hoop, **1¼″** wide, ⅛″ apart, each pressed by a wedge against a keeper **(chosen)** |
| Base | **17″ × 22″**: the tamo's form needs 15⅓″ × 21¾″ with the ring, the teardrop's 15¼″ × 21¼″ **(derived)** |
| Hoop weight | tamo **92 g** of cane against 78 g of oak; teardrop **89 g** against 76 g; **+½ oz** either way, at **0.80 g/cm³** for Tonkin cane **(est.)** |
| Frame weight | tamo about **165 g (5.8 oz)**; teardrop about **153 g (5.4 oz)**, without the bag **(est.)** |

## Getting laminations out of rod cane

This is rod-shop work with a different target. A flat lamination that is wide, thin and parallel, and long enough to round the hoop, replaces the 60° triangle.

- **Which culm.** Choose the culms with the thickest walls and the most even node spacing. A 48″ piece holds three or four nodes **(est.)**. Use the [node map](/static/woodworking/bamboo-hoop-node-map.svg) to choose where along the culm each piece is cut, so that its nodes fall outside the red zones. Shift the cut by a few inches until they do.
- **Splitting.** Split the culm into strips about **⅞″** wide. That leaves room to straighten them and to lose the crown. Take the node dams off inside, and file the nodes on the enamel side flush.
- **Straightening nodes.** Heat and press each node flat, as you would for a rod strip, until the strip lies flat on a board on both faces. A lamination that rocks at a node will leave a void in the glue line.
- **The outer and inner laminations.** Plane or sand them from the pith side until they are **1/16″** thick with the dense fibres on one face. Scrape the enamel off that face last and lightly, as on a rod. Glue does not hold on enamel, and nor does varnish, so it comes off every face. The power fibres are just under it.
- **The middle laminations.** These are the second strip down from the same split, or the pith-side half of a thicker strip. They carry little of the strain and only need to be flat and sound.
- **Thicknessing.** Bring all four to 1/16″ ± 0.003″ **(chosen)**. A drum sander, or a planer with the strips on a carrier board, does it faster than a hand plane on a flat board with a stop. Measure along each strip with a dial caliper. Thick spots press the stack apart, and thin ones starve the glue line.
- **Heat treatment.** Skip the oven treatment you would give rod strips, or keep it light **(est.)**. Heat-treated cane is stiffer and more brittle. Here the strips need to bend, and the hoop's stiffness comes from the lamination. Dry them in the shop for a week, as for any glue-up.
- **Width.** Leave the strips at ¾″ rough. The stack slides a little across the form as it is clamped, and the extra width is planed off afterwards.
- **Marking.** Mark the middle of each strip and number the strips 1 to 4, from outside to inside. Draw a pencil line on the edge of each, so you can see the order when the stack is wet.

## Test lamination

Do this before you prepare all four good strips.

1. **Bend a single spare lamination dry** round the net's form at the tightest point: the head for the teardrop, the throat for the tamo. Then reverse it round a throat caul. If the enamel side crazes or a fibre lifts, these strips are too thick for this cane. Set `N_LAM = 5` and `LAM_T = 0.05` and re-run.
2. **Glue up a short stack.** Laminate four 12″ offcuts round a scrap form with a 5″ radius: a disc of ply screwed to a board, with a strip of ply as a caul. Use the same epoxy and clamping pressure as the real glue-up.
3. **After two days, unclamp it and lay it back on the disc.** Measure how far it has opened: this is the spring-back. With four laminations and epoxy it should be small **(est.)**. If the gap at the ends of the arc is more than about ⅛″, plan to bend the hoop slightly tighter, or to hold it to the template while it is glued to the handle.
4. **Break it.** Split it in a vise along a glue line with a chisel. Torn cane fibres on both faces mean the glue line is stronger than the cane, which is what you want. A clean, shiny epoxy face means the enamel was not fully removed or the joint was starved.

## Gluing up the hoop

Use the net's own form, throat cauls and spacer from its page, but screw them to a **17″ × 22″** base. Cut the six caul segments, six keepers and six wedges from the caul template. Tape every face that touches the stack: the form's edge, the throat cauls, the spacer and the inside face of each segment. Lay wax paper on the base.

1. **Dry run first, with a timer.** The glue-up has to be done within the epoxy's pot life: about 20 minutes with 206 at 72 °F **(est.)**.
   1. Clamp the stack's middle at the tip.
   2. Work round both sides together, setting each segment and tapping its wedge home.
   3. Set the throat cauls and clamp them together across the legs.
   4. Time it. If it takes too long, mix in two batches, or use the 209 extra-slow hardener in a warm shop.
2. **Optional pre-bend.** Warm the two throat zones of each lamination with a heat gun. Coax them round the throat caul's curve and let them cool. This takes out some of the stress the epoxy would otherwise hold. It is useful mainly for the outer and inner laminations, the stiffest.
3. **Coat.** Wipe each glue face with alcohol. Roll or brush **neat** 105/206 thinly on both faces of every glue line: six faces in all, about 108 sq in. Let it soak in for a few minutes, then add a little more where it has gone dull. Cane is dense and soaks up less than oak, so a starved joint is less likely than a slipping stack. A pinch of 406 in the last coat helps the stack grip.
4. **Assemble the stack** in order, lining up the middle marks. A turn of masking tape every 8″ holds it together while you carry it to the form. Each turn comes off as the segment beside it goes on.
5. **Clamp** as in the dry run: tip first, segments outward in pairs, then the throat cauls. The legs close on the spacer. Check that the stack stands square on the base all the way round, and press it down with a block where it lifts. Squeeze-out should show along both edges the whole way.
6. **Cure** for **24 hours** at 70 °F or warmer, and leave it on the form for three days before unclamping **(est.)**. Cold epoxy under a bending load creeps, and a hoop that opens up in the first warm week of the season is the failure to avoid. PVA glues creep worse, which is why this hoop is not glued with them.

## Cleaning up the hoop

- **Edges.** Scrape the squeeze-out off both edges. Then plane or sand both edges flat to **⅝″**, so they match the net's handle and the printed saddles. A block plane on a hoop held in a cradle works, or the disc sander with the hoop flat on its table. Check with a caliper that both faces are still parallel.
- **Faces.** Do not plane the outside and inside faces. Scrape them only until the hoop is clean, and leave the outer lamination's dense fibres intact.
- **The groove.** The groove is 1/16″ deep. That is one lamination, so the scraper stops at the first glue line, and the outer lamination becomes two ribbons either side of the groove. Each ribbon is still glued over its whole width. Stop as soon as the pad rides the surface, and do not scrape into the glue line beneath.
- **Drilling.** Cane splits along its fibres where a bit exits.
  - Use a sharp **brad-point** bit in the drill guide.
  - Drill slowly, with light pressure, into a scrap block held against the inside face.
  - After drilling, run a drop of thin epoxy into each hole with a pipe cleaner and wipe it out. This seals the fibres in the hole's wall before varnish, and stops the cord from fraying them.
- **Varnish** as for the oak nets. Cane takes varnish well once the enamel is gone.

## Build sequence

1. **Measure the bag's rim** and count its meshes, as on the net's page. If anything changes, re-run that net's script and this one, and re-tile every template.
2. **Build the net's form**, throat cauls and spacer from its page: [tamo step 3](/docs/rods-and-fishing/making/accessories/tamo-net/#build-sequence) or [teardrop step 3](/docs/rods-and-fishing/making/accessories/teardrop-net/#build-sequence). Screw them to a 17″ × 22″ base. No strap or steam box is needed.
3. **Print and tape together** the caul template. Lay it over the form to check that it lines up, then cut the segments, keepers and wedges (above).
4. **Choose and split the cane**, using the node map to place the cuts.
5. **Make the laminations** (above), plus one spare for the test.
6. **Test lamination** (above).
7. **Dry run, then glue up** the hoop (above), and leave it on the form for three days.
8. **Clean up the edges** to ⅝″ (above).
9. **From here, follow the net's page** from where the hoop comes off the form: [tamo steps 9–19](/docs/rods-and-fishing/making/accessories/tamo-net/#build-sequence) or [teardrop steps 9–17](/docs/rods-and-fishing/making/accessories/teardrop-net/#build-sequence). They cover the handle, the leg joint, pins, grip, groove, holes, wraps, finish and lacing. Two changes:
   - **Before gluing the legs** to the handle, scuff them with 80-grit. Cane glues well with epoxy once its surface is broken. The alcohol wipe for oily oak does no harm.
   - **Drill and seal the holes** as above, not as on the oak hoop.

## Materials

Not priced: say the word and I'll check prices as for the paddle. The handle, bag, thread, dowels, varnish and printed parts are on the net's own page.

| Item | Qty | Notes |
|---|---|---|
| Tonkin cane | one culm, or the butt halves of two, with **48″** of clear length or more | ten strips about ⅞″ × 48″: four laminations, a spare for the test, and room for rejects; offcuts from the rod bench serve for the 12″ test stack |
| Epoxy: West System 105 with 206 slow hardener (209 extra slow if the shop is warm), 406 silica | about 2 fl oz mixed per hoop **(est.)** | plus the joint at the handle, as on the net's page |
| Baltic birch ply, ¾″ | about 2′ × 2′, plus the 17″ × 22″ base | six caul segments |
| Hardwood scrap, ¾″ | a few feet | six keepers and six wedges |
| Packing tape, wax paper, masking tape | | release on the form, cauls and base; masking tape to carry the stack |
| Brad-point bit, 3/32″ | 1 | for the lacing holes in cane |
| The net's form, throat cauls and spacer | | from the net's page; the oak strap and steam box are not needed |

## Safety

- **Epoxy sensitizes.** Wear nitrile gloves when mixing and gluing, and work with the shop ventilated.
- **Splitting cane** throws sharp slivers, and the enamel edge cuts. Wear gloves and eye protection, as at the rod bench.
- **Sanding dust** from cane is fine and silica-rich **(est.)**. Wear a dust mask and run dust collection when thicknessing or sanding.
- **The heat gun** in the optional pre-bend scorches cane fast. Keep it moving, and set the strip down on something that will not burn.

## Open questions

- **Will the cane take the bend at 1/16″?** The test lamination answers it for your culms. Five thinner laminations are the fallback, and the script supports that.
- **Spring-back.** It is not known until the test stack comes off its disc. It is small for laminations in general **(est.)**.
- **Node placement.** Whether every 48″ strip can be cut clear of both red zones depends on your culms' node spacing. If one cannot, a node in a middle lamination does less harm than one in the outer or inner.
- **Heat treatment.** Untreated cane bends better, but it may be less stable in the wet. The hoop is varnished all over and that should cover it, but this is untested.
- **The groove through the outer lamination.** It splits that lamination into two ribbons from throat to throat. Epoxy over their full width should hold them, but rocks will hit the outside face. Two alternatives are open: set the scraper's cutter to **3/64″**, so the groove stays inside the outer lamination, or leave the groove out and lace the cord across the outside face.
- **Weight and stiffness.** The ½ oz is an estimate from a typical density; weigh the strips. Stiffer cane might allow a thinner hoop, but the section is shared with the nets' printed parts, so changing it means re-running everything.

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
    - tools/woodworking/bamboo_hoop_drawings.py (imports tamo_net_drawings.py and teardrop_net_drawings.py)
    - tools/woodworking/print_tiles.py public/static/woodworking/bamboo-hoop-tamo-caul-template.svg --ppi 40 --grid
    - tools/woodworking/print_tiles.py public/static/woodworking/bamboo-hoop-teardrop-caul-template.svg --ppi 40 --grid
  sources:
    - brief: can the tamo/teardrop hoop be made from the Tonkin cane kept for six-sided fly rods, formed and planed in a particular way? Answer given: yes, as a bent lamination; build that page (2026-12-12)
    - hoop shapes, section, groove, holes, handle and bag: see tamo-net.md and teardrop-net.md and their sources
  notes: |
    (stated) = a published figure. (derived) = computed by the drawing script. (chosen) = a design
    decision. (est.) = an estimate to replace with a measurement. Cane density (0.80 g/cm3), the
    culm diameter, node spacing, pot life, cure times, spring-back and the claims about cane's
    behaviour in bending and heat treatment are rod-shop and woodworking rules of thumb, not
    measured or checked against a published source for this build. No external sources were
    consulted for this page. Tables are written by hand: re-run the three scripts and update them
    after changing a constant.
-->
