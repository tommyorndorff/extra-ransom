---
title: 'All-Printed Pickleball Paddle (Proposed)'
sidebar:
  order: 44
---

A **proposed** companion to the [Curly Maple Pickleball Paddle](/docs/woodworking/projects/pickleball-paddle/), made of nothing but 3D-printed parts. The head is **two identical ASA shells**, each a solid face with half a honeycomb core standing on it. One shell is turned over onto the other so their cell walls meet. A handle in **two identical ASA halves** has a tongue that runs into a pocket between the shells. A **TPU sleeve** forms the grip, an **ASA cap** closes the butt, and an optional **TPU edge guard** goes round the head. There is no wood, glass cloth, epoxy, leather or tape. The joints are **ASA dissolved in acetone**, which leaves only ASA once the acetone evaporates, with dowels cut from **1.75 mm ASA filament**. Like the maple paddle, it is sized inside the USA Pickleball envelope but is not, and cannot be, on the approved list. The plan is for **two paddles** and a set of test pieces. A [PETG version](#petg-version-for-fun-and-practice) prints from the same files and is easier to print, but it has to be glued with epoxy, is heavier, and must be kept out of the heat.

Nothing here has been built or printed. Every number is tagged **(rule)**, **(stated)** for a published figure, **(chosen)**, **(derived)** by the scripts, or **(est.)**. I found no published build of a paddle made of solvent-welded printed shells, so the joining method is design judgment and the [test pieces](#test-pieces) are a required step, not an optional one.

**What to expect.** The estimate is about **10.3 oz (292 g)**, or **10.9 oz** with the edge guard: heavier than the maple paddle's 9.6 oz and past the top of commercial paddles (roughly 6.5 to 9.5 oz), about what a heavy wooden paddle weighs. Two-thirds of it is the head, and most of that is the two 1.2 mm faces, because ASA is far less stiff than carbon or glass and has to be thicker to carry a ball hit across a cell. [Weight budget](#weight-budget) lists what to change to get under 9½ oz. Both faces come off the textured build plate, so they have the same fine grain. A printed honeycomb with ASA faces will sound and feel different from a polypropylene core, and I have no measurement to offer.

## How it differs from the maple paddle

| | Curly maple paddle | This paddle |
|---|---|---|
| Faces | Curly maple veneer over glass cloth, laid up in epoxy, varnished | 1.2 mm ASA, printed on the textured plate as part of each shell |
| Core | ASA honeycomb in two pieces spliced across the head; skins bonded on with epoxy | ASA honeycomb printed on the faces; two shells welded wall to wall at mid-thickness |
| Handle | Hardwood tongue and scales, leather wrap | Two ASA halves with a tongue, TPU sleeve, ASA butt cap |
| Edge | Veneer band and clear edge tape | Solid ASA rim with 45° chamfers; TPU guard optional |
| Joints | Epoxy | ASA slurry (ASA dissolved in acetone) and filament dowels |
| Size | 16″ × 7¾″, 10¾″ head | **15″ × 8″, 9½″ head**: the head shell has to fit the P1S plate in one piece |
| Weight (est.) | 9.6 oz | 10.3 oz, 10.9 with the guard |

## Face view

Drawn from the plan dimensions; not a photograph. Click any drawing for full size.

[![Face view of the finished paddle: ASA head and handle, orange TPU grip sleeve and edge guard, ASA butt cap](/static/woodworking/printed-paddle-face.svg)](/static/woodworking/printed-paddle-face.svg)

## Drawings

[![Plan of a head shell seen from the welded side: honeycomb, tongue pocket, the handle half in place, dowel holes, vent at the tip and main dimensions](/static/woodworking/printed-paddle-plan.svg)](/static/woodworking/printed-paddle-plan.svg)

[![Section through the head at the edge, true proportions: two shells with their skins, cell walls flared at the skins and at the weld line, vent windows, the rim and the TPU edge guard on the chamfered edge](/static/woodworking/printed-paddle-section.svg)](/static/woodworking/printed-paddle-section.svg)

[![Handle: side section showing the two halves, the tongue in the head between the shell skins, the ramp at the neck, the TPU sleeve and the butt cap; and a 3:1 cross-section of the octagon](/static/woodworking/printed-paddle-handle.svg)](/static/woodworking/printed-paddle-handle.svg)

The drawings come from `tools/woodworking/printed_paddle_drawings.py`. It refuses to draw if the outline breaks the size rule, if the head is too big for the plate, if the first head dowel comes too close to the tongue, or if the handle section does not give the grip size.

## How it goes together

- **Head.** Each shell prints face down: a 1.2 mm skin, then 6 mm of honeycomb with a solid rim and a solid ring round the tongue pocket. The cell grid is symmetric about the paddle's centreline, so the same part turned over about its long axis puts every cell wall on top of a wall of the other shell. Where the walls meet they flare to 1.2 mm, which gives the weld more area. Four solid bosses carry dowel holes.
- **Vents.** Once the shells are welded every cell is closed, and acetone trapped in closed cells would keep softening the walls. So every cell wall has a small window 2.2 to 3.4 mm above the face, which links all the cells, and the rim at the tip has a slot to the outside. Most of the acetone flashes off before the shells meet; the rest leaves through the tip.
- **Handle.** Two identical halves print with their mating faces on the plate, so the outer faces, chamfers and neck ramp are all top surfaces and nothing needs supports. Together they make an octagon 1¼″ × 1.05″ in the grip. At the neck the handle thins to the head's 14.4 mm as the neck fillets widen it, so its section never gets smaller than the grip's on the way into the head. Inside the head it steps down to the 11.8 mm tongue, which runs 2¼″ into the pocket and is welded to both skins and the pocket ring.
- **Grip.** A TPU tube, the octagon's shape and 0.15 mm under it, slides on from the butt with isopropyl alcohol as a lubricant, the way bike grips go on. An ASA cap welded to the butt holds it.
- **Edge.** The rim is solid ASA with a 45° chamfer on each face edge, so the paddle can go without a guard. The optional TPU guard is a C from one side of the neck round the tip to the other. Its inside follows the chamfers, so it holds on by gripping them, and it covers the weld seam.

## Numbers

| Item | Value |
|---|---|
| Size rule | length + width, edge guard and butt cap included, **24″** or less; length **17″** or less; no limit on thickness or weight **(rule)** ([2025 rules, section 2.E](https://playpickleball.com/2025-usa-pickleball-rules-section-2-court-and-equipment), [archive](https://web.archive.org/web/2024/https://playpickleball.com/2025-usa-pickleball-rules-section-2-court-and-equipment)) |
| Overall | **15″ × 8″** before the cap and guard **(chosen)**; **15.17″ × 8.09″** with them, so length + width is **23.26″** **(derived)** |
| Head | **9½″ (241 mm)** long, corners **2½″** radius at the tip and **1¾″** at the handle end; **72.0 sq in** **(chosen, derived)**. A shell with a 4 mm brim fits within 250 mm |
| Handle | **5½″** long, **1¼″ × 1.05″** octagon with **5/16″** chamfers; bare **3.87″** round, **4.26″** with the sleeve **(chosen, derived)** |
| Neck | **¾″** radius fillets; the handle thins from 1.05″ to 14.4 mm between **4¾″** and **5½″** from the butt **(chosen)** |
| Head shells | Bambu ASA; **1.2 mm** skin, **6.0 mm** of honeycomb, **10 mm** hex cells, **0.45 mm** walls (one line) flared to **0.9 mm** at the skin and **1.2 mm** at the weld, **1.8 mm** rim and pocket ring, **1.2 mm** 45° edge chamfer **(chosen)** |
| Vents | a **1.6 mm** window in every cell wall, **2.2 to 3.4 mm** above the face; a **2 mm** slot through the rim at the tip **(chosen)** |
| Finished thickness | **14.4 mm (9/16″)** in the head **(derived)** |
| Tongue | **2¼″** into the head, **2¾″** wide at the head's bottom edge tapering to a **1″** rounded tip, **11.8 mm** thick: **0.1 mm** under the pocket each side for slurry, **0.2 mm** clear of the pocket ring in plan **(chosen)** |
| Dowels | 1.75 mm ASA filament in **1.95 mm** holes **4 mm** deep: four in the head shells, three along the handle **(chosen)** |
| Grip sleeve | Bambu TPU 95A HF, **1.6 mm** wall (four lines), **4¼″** long, bore **0.15 mm** under the handle each face, fuzzy skin outside **(chosen)** |
| Edge guard | TPU, **1.2 mm** thick at the edge, lips **0.8 mm** thick reaching **1.0 mm** past the chamfers onto each face **(chosen)** |
| Weight | about **292 g (10.3 oz)**, **309 g (10.9 oz)** with the guard; balance point about **7.9″** from the butt **(est.)** |

### Weight budget

Printed by `generate_printed_paddle_stls.py`. The shells, sleeve, guard and cap are their models' volumes at ASA's **1.05 g/cm³** **(stated)** and TPU's **1.20 g/cm³** (stated for Bambu TPU 95A; the HF grade's sheet did not load). The handle halves are an estimate from their surface area and infill. Weigh each part as you go and write the real figure beside it.

| Part | Estimate | Measured |
|---|---|---|
| Head shells, two | 194.1 g | |
| Handle halves, two (15 % gyroid, 50 % from 4½″ to the tongue's tip) | 70.2 g | |
| TPU grip sleeve | 21.3 g | |
| ASA butt cap | 2.6 g | |
| Dried slurry in the welds | 4.0 g | |
| **Total** | **292.2 g (10.3 oz)** | |
| *Optional:* TPU edge guard | 17.2 g | |
| **With the guard** | **309.4 g (10.9 oz)** | |

Why the head is heavy: the two skins are about 116 g of the 194 g. The honeycomb's walls are only 9 % of the core's volume (twice the wall thickness over the cell size **(derived)**). The rest is rim, flares and bosses.

To take weight out, in rough order of how little each costs:

- leave off the edge guard: **−17 g**;
- change `SKIN` to 1.0 mm in both scripts: about **−19 g**, but the face is then less able to span a cell under a hard hit, so make it the dent test's question first;
- change `CELL` to 12 mm: about **−9 g**, with the same trade;
- drop the neck modifier to 30 %: about **−6 g**.

All four together come to about **8.5 oz (241 g)**.

## Printed parts

| Part | File | Material | Qty for two paddles | Preview |
|---|---|---|---|---|
| Head shell, 241 × 203 × 7.2 mm | [`printed_paddle_head_shell.stl`](/static/woodworking-3d/printed_paddle_head_shell.stl) | ASA | **4** | <img src="/static/woodworking-3d/previews/printed_paddle_head_shell.png" width="120"> |
| Handle half, 197 × 70 × 13.3 mm | [`printed_paddle_handle_half.stl`](/static/woodworking-3d/printed_paddle_handle_half.stl) | ASA | **4** | <img src="/static/woodworking-3d/previews/printed_paddle_handle_half.png" width="120"> |
| Butt cap | [`printed_paddle_butt_cap.stl`](/static/woodworking-3d/printed_paddle_butt_cap.stl) | ASA | **2** | <img src="/static/woodworking-3d/previews/printed_paddle_butt_cap.png" width="120"> |
| Grip sleeve, 108 mm long | [`printed_paddle_grip_sleeve.stl`](/static/woodworking-3d/printed_paddle_grip_sleeve.stl) | TPU | **2** | <img src="/static/woodworking-3d/previews/printed_paddle_grip_sleeve.png" width="120"> |
| Edge guard, optional | [`printed_paddle_edge_guard.stl`](/static/woodworking-3d/printed_paddle_edge_guard.stl) | TPU | **0 to 2** | <img src="/static/woodworking-3d/previews/printed_paddle_edge_guard.png" width="120"> |
| Test coupon: 100 mm square of the head shell | [`printed_paddle_test_coupon.stl`](/static/woodworking-3d/printed_paddle_test_coupon.stl) | ASA | **4** | <img src="/static/woodworking-3d/previews/printed_paddle_test_coupon.png" width="120"> |
| Guard test: 60 mm of the guard's section | [`printed_paddle_guard_test.stl`](/static/woodworking-3d/printed_paddle_guard_test.stl) | TPU | **1** | <img src="/static/woodworking-3d/previews/printed_paddle_guard_test.png" width="120"> |
| Grip test: 20 mm of the sleeve | [`printed_paddle_grip_test.stl`](/static/woodworking-3d/printed_paddle_grip_test.stl) | TPU | **1** | <img src="/static/woodworking-3d/previews/printed_paddle_grip_test.png" width="120"> |

Two paddles and the test pieces come to about **630 g of ASA** and **80 g of TPU** before brims and failures **(derived)**: one 1 kg spool of each, with about a third of the ASA left for brims, a failed print and the slurry. Failed prints and brims go into the slurry jar.

**Why ASA.** It is the same reason as for the maple paddle's core: a paddle left in a car gets hot, and Bambu's data sheet gives ASA a heat-deflection temperature of **100 °C** at 0.45 MPa **(stated)** ([data sheet](https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf), [archive](https://web.archive.org/web/2024/https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf)). It also dissolves in acetone, so it can be welded to itself and the joint is the same material: Prusa's guide to ASA says it can be glued with acetone and smoothed with acetone vapour **(stated)** ([Prusa](https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30636/), [archive](https://web.archive.org/web/2024/https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30636/)). PLA softens far below that temperature. PETG is marginal for heat and will not weld with acetone, but it makes a fine practice paddle: see [PETG version](#petg-version-for-fun-and-practice).

**Why TPU.** The grip and the guard have to stretch over the ASA, and TPU 95A is a Shore 95A elastomer **(stated)** ([Bambu TPU 95A data sheet](https://cdn.shopify.com/s/files/1/0645/5876/0155/files/Bambu_TPU_95A_Technical_Data_Sheet.pdf), [archive](https://web.archive.org/web/2024/https://cdn.shopify.com/s/files/1/0645/5876/0155/files/Bambu_TPU_95A_Technical_Data_Sheet.pdf)). Acetone does not weld it to ASA, so both TPU parts are held by their fit: the sleeve by its squeeze and the cap, the guard by the chamfers.

### Print settings

None of these have been tried; treat them as a starting point **(est.)**. Use a 0.4 mm nozzle and 0.2 mm layers throughout. Print ASA with the door and lid closed, and let each part cool in the chamber before lifting it.

- **Head shells and coupons.** Textured PEI plate, face down, with a 4 mm brim, long side along the plate's back edge (the front-left corner of a P1S plate is kept clear for the filament cutter). Set the wall generator to **Arachne**, **bottom shell layers to 6**, and sparse infill to 100 %. The model is only skin, walls, rim and bosses, so the infill setting only makes sure the skin prints solid. In the slice preview check three things: every cell wall is one unbroken line except at its vent window, the flares are two or three lines, and the window band shows a gap in each wall. If walls go missing, raise `WALL` to your line width and regenerate.
- **Handle halves.** Mating face down, so that face is flat. Use **3 walls, 6 top and 6 bottom layers, 15 % gyroid**, and add a **modifier** box from 4½″ (114 mm) from the butt to the tongue's tip with **50 %** infill: paddles break at the neck. The dowel holes are 1.95 mm, so check that a piece of filament slides in. If it does not, drill to 2 mm.
- **Butt cap.** Wide face down, 100 % infill.
- **TPU parts.** Bambu TPU 95A HF from the external spool holder, not the AMS, at the slicer's TPU profile speed. Print the sleeve standing up with **4 walls**, and turn on **fuzzy skin** for its outer walls (0.3 mm thickness, 0.5 mm point distance) to give the grip a tooth. Print the guard flat with no supports. Its inner lip has a 1 mm flat overhang, which the guard test shows whether your printer can do cleanly.

**Flatness.** A 241 mm ASA shell may lift at the corners. The two shells have to meet wall to wall, so put each one face up on a flat plate and press each corner. A shell that rocks by more than about **0.3 mm** should be reprinted, not clamped flat into the weld. A small gap fills with slurry; a large one leaves walls unjoined.

The source is [`generate_printed_paddle_stls.py`](/static/woodworking-3d/generate_printed_paddle_stls.py) (`pip install manifold3d trimesh numpy matplotlib`). It repeats the drawing script's numbers and imports that script to check they agree. It also checks that every part fits the plate, that a shell turned over meets the other wall for wall, that the tongue clears its pocket and that the handle halves make the grip thickness, and it prints the weight budget. Change both scripts together and run both.

## Materials and shopping list

For **two paddles and the test pieces**. Prices were checked on **2026-12-11**. A † marks a price taken from a search result because the product page would not load: confirm it before ordering. Shipping and tax are not included.

| Item | Qty | Source | Price |
|---|---|---|---|
| Bambu ASA, 1 kg | 1 | Bambu Lab store or a reseller | $29.99 † |
| Bambu TPU 95A HF, 1 kg | 1 | [Ultimate 3D Printing Store](https://ultimate3dprintingstore.com/collections/bambu-lab/products/bambu-lab-tpu-95a-hf-filament-1-75mm-1kg-white) or a reseller | $41.99 † |
| Klean-Strip acetone, 1 qt | 1 | Home Depot, Walmart or a hardware store | $10.98 † |
| 3M 6001 organic-vapour cartridges and 2091 P100 filters, a pair of each | 1 | hardware store | $27.98 † |
| **To buy** | | | **$110.94** |

Notes on the list:

- **Colour.** Any colour works. A lighter ASA shows the weld seam less once sanded, and a dark one shows the textured face's grain better.
- **Acetone.** The quart is far more than two paddles need. Pure acetone only: nail-polish remover has oils and water in it.
- **Cartridges.** The same pair the maple paddle's list has. If you have them already, take them off the total.

**Probably in the shop already:** a glass jar with a metal lid for the slurry (acetone attacks many plastic lids); a ½″ acid brush or two; flush cutters for the dowels; two flat plates about 10″ × 12″, such as melamine offcuts or glass, and 5 to 10 lb of weight; spring clamps; isopropyl alcohol; sandpaper from 120 to 400; nitrile gloves; a kitchen scale that reads to 0.1 g.

## Joining: the slurry, and why it has a working time

The slurry is ASA scrap (brims, failed prints, the coupons' offcuts) dissolved in acetone in a sealed glass jar. Start with about **1 part ASA to 4 parts acetone by weight**, shake it, and leave it a day or two **(est.)**. It should end up like thin honey: brushable, and leaving a film that goes tacky in a minute or two. Thicker slurry fills gaps better; thinner wets the plastic better. Make it a few days before you need it.

Acetone flashes off fast, so a slurried face has a working time of minutes, not the half-hour of slow epoxy **(est.)**. That decides the order in the build sequence: small welds first, the head last, and the head done in one go with everything laid out. Time your own slurry on the coupons.

Acetone also softens ASA wherever it sits. A thin coat that flashes off leaves a skin-deep weld, but a puddle in a cell softens the wall and can let the skins sink. So put slurry only on the faces that meet, never pour it.

## Test pieces

Do these before printing four shells.

1. **Weld strength.** Weld two coupons as in the build sequence, wall tops to wall tops. After a week, break them apart with a chisel in the joint. A good weld tears cell walls or the skin. A bad one parts cleanly along the weld line. If it parts cleanly, try a thicker slurry, or brush plain acetone on both faces a minute before the slurry.
2. **Off-gassing.** Weigh the second welded pair right after joining and every day after that, and write it down. When the weight stops falling, the acetone is out. The head has more than four times a coupon pair's weld area and one vent, so allow it at least twice as long. Cut a cured pair in half with a saw: the walls near the weld should be crisp, not slumped.
3. **Dents.** Hit a welded coupon hard with a ball, a few dozen times, over the same spot, then look along the face under a low light. Dimples between cell walls mean the skin is too thin for the cell size: raise `SKIN` or reduce `CELL`, and regenerate.
4. **Guard.** Push the guard test onto a welded coupon's edge. It should snap over the chamfers and take some force to pull off. If it is loose, reduce `GUARD_REACH`; if it will not go on, increase it or warm it in your hand.
5. **Grip.** Print the handle halves before the sleeves. Dowel them together dry, wet the grip test ring with isopropyl alcohol and slide it on. It should go on with a firm push and not turn once the alcohol has dried. Change `SLEEVE_SQUEEZE` to suit before printing the full sleeves.

## Build sequence

1. **Print** the coupons, guard test and grip test first, and do the tests. Then print the shells, handle halves and caps in ASA and the sleeves and guards in TPU. Weigh every part and write it in the weight budget.
2. **Check flatness** of every shell and every handle half's mating face on a flat plate. Scrape off brim and any elephant's foot at the edges.
3. **Cut dowels** from 1.75 mm ASA filament: 7.5 mm long for the head, 7.5 mm for the handle (each hole is 4 mm deep). Dry-assemble a whole paddle, dowels in, tongue in its pocket, and check that nothing rocks and the tongue goes fully home.
4. **Key the weld faces.** Sand the shells' wall tops and the handle halves' mating faces lightly on 120-grit stuck to a flat plate, just enough to dull them, then blow off the dust.
5. **Weld the handle halves.** Brush slurry on both mating faces, push the dowels into one half, press the halves together and clamp lightly between two flat boards. Wipe off any squeeze-out round the edges straight away. Leave them a day.
6. **Weld the head.** Lay everything out first. Lay shell A face down on a flat plate covered with packing tape, and push its four dowels in. Brush slurry onto its wall tops, its pocket floor and its pocket ring, then onto the tongue's faces and edges, and set the handle's tongue into the pocket. Brush shell B's wall tops and pocket floor, turn it over about its long axis, and lower it onto the dowels. Lay a second plate on top with 5 to 10 lb spread over it. Check that the handle lines up with the head's centreline, then leave it alone.
7. **Let it breathe.** Stand the paddle tip down for the first day so vapour, which is heavier than air, sinks to the tip vent. Weigh it daily, as with the coupon, until the weight stops falling. Do not put the guard on until then: it covers the vent.
8. **Clean up.** Sand the weld seam round the edge flush with 120 and then 220 grit, keeping the chamfers. Ease every corner at the neck and the butt.
9. **Grip.** Wet the handle and the inside of the sleeve with isopropyl alcohol and push the sleeve on from the butt until its end is flush with the butt. Let it dry for an hour. Brush slurry on the butt end and the cap, press the cap on so it covers the sleeve's end, and hold it for a minute.
10. **Guard (optional).** Start at the tip, push the guard over the chamfers, and work both ways to the neck. Weigh the paddle and hang it on a finger to find the balance point.

## Safety

- **Acetone is very flammable**, and its vapour is heavier than air and runs along a bench to a pilot light or a switch. Work outdoors or with a fan blowing out of a window, away from flames and sparks. Keep the slurry jar closed when not in use.
- Wear the **organic-vapour cartridges** while making and using slurry and while the welded head breathes, and **nitrile gloves**. Acetone gets through nitrile within minutes, so change gloves when they get wet. Put slurry-soaked rags in a closed metal can of water.
- **Wear the P100 filters** for sanding.
- **ASA gives off styrene** while printing. Run the printer in a ventilated room that nobody is sitting in, with the chamber closed, and let the chamber air out before opening it.

## PETG version, for fun and practice

The same STLs print in **Bambu PETG HF**. It is easier to print than ASA: it gives off no styrene, a 241 mm shell is less likely to lift at the corners, and the spool costs less. Three things change.

- **Heat.** PETG HF's heat-deflection temperature is **69 °C** at 0.45 MPa **(stated)** ([Bambu store](https://eu.store.bambulab.com/en-ro/products/petg-hf), [archive](https://web.archive.org/web/2024/https://eu.store.bambulab.com/en-ro/products/petg-hf)), against ASA's 100 °C. A car in the sun gets hotter than that, so keep this one out of cars and out of direct sun.
- **Joints.** Acetone does not dissolve PETG, so the slurry weld is out. The only solvent that does weld it is methylene chloride, which I would not use at home. The joints are **slow epoxy** instead: West System 105 resin with 206 hardener, the same kit as on the maple paddle's list. That makes this version printed parts held together by about 8 g of epoxy, not all-printed. Epoxy also gives more time: 20 to 25 minutes in the cup and 90 to 110 minutes as a thin film at 72 °F **(stated)** ([West System](https://www.westsystem.com/206-slow-hardener/), [archive](https://web.archive.org/web/2024/https://www.westsystem.com/206-slow-hardener/)), so the head can go together without hurrying.
- **Weight.** PETG HF is **1.28 g/cm³** **(stated)**, same source, against ASA's 1.05, so every rigid part weighs 22 % more. The paddle comes to about **12.5 oz (355 g)**, or **13.1 oz** with the guard: heavy for play, closer to a training paddle. Thinner skins, 12 mm cells and the lighter neck modifier from the [weight budget](#weight-budget) bring it to about **11.0 oz (313 g)**.

### Weight budget, PETG

Printed by the same script, which gives the budget for both materials.

| Part | Estimate | Measured |
|---|---|---|
| PETG head shells, two | 236.6 g | |
| PETG handle halves, two (15 % gyroid, 50 % from 4½″ to the tongue's tip) | 85.6 g | |
| TPU grip sleeve | 21.3 g | |
| PETG butt cap | 3.1 g | |
| Epoxy in the joints | 8.0 g | |
| **Total** | **354.6 g (12.5 oz)** | |
| *Optional:* TPU edge guard | 17.2 g | |
| **With the guard** | **371.8 g (13.1 oz)** | |

Two paddles and the test pieces come to about **764 g of PETG** and **82 g of TPU** **(derived)**. One 1 kg spool of PETG leaves about 240 g, which is two failed shells.

### What else changes

- **Printing.** Use Bambu's PETG HF profile on the textured plate, with the same walls, layers, infill, brim and neck modifier as the ASA parts. The chamber does not need to stay closed. Dry the spool first: PETG strings, and the honeycomb has thousands of short travel moves. Strings inside the cells do no harm, but cut off any that lie across the wall tops before gluing. The flatness rule is the same.
- **Vents and dowels.** Epoxy gives off no solvent, so the vents have nothing to do. Leave them; they do no harm. Cut the dowels from PETG filament.
- **Test pieces.** Do the same tests, but glue the coupons with epoxy. The off-gassing test drops out. The weld-strength test matters more, because epoxy holds on PETG only as well as the sanding lets it **(est.)**: a good joint breaks cell walls; a bad one peels off the plastic cleanly.
- **Safety.** No acetone, so the fire risk drops. Epoxy sensitizes instead: skin contact can cause an allergy that gets worse with each exposure ([West System](https://www.westsystem.com/safety/health-effects-from-overexposure-to-epoxy/), [archive](https://web.archive.org/web/2024/https://www.westsystem.com/safety/health-effects-from-overexposure-to-epoxy/)). Wear nitrile gloves and long sleeves, and the P100 filters when sanding cured epoxy.

### Gluing, in place of steps 5 to 9 of the build sequence

1. **Key every joint face.** Sand the wall tops, the pocket floors and rings, the tongue and the handle halves' mating faces on 120-grit until they are dull all over, then wipe them with isopropyl alcohol and let them dry.
2. **Handle halves.** Mix 105/206 and thicken it a little with 406 silica, to about ketchup. Spread a thin coat on both mating faces, push in the dowels, press the halves together and clamp lightly between flat boards. Wipe off squeeze-out. Leave it a day.
3. **Head.** With a foam roller, roll a thin, even film of unthickened 105/206 onto a sheet of polyethylene. Press shell A's wall tops into it so every wall picks up a bead, and lift it straight off. Do the same with shell B. Butter the pocket floors, the pocket rings and the tongue with the thickened mix. Then assemble as in step 6: shell A face down, dowels, tongue, shell B turned over onto the dowels, a plate and 5 to 10 lb on top. Cure 24 hours at 65 °F or warmer; the 206 hardener should not be used below 60 °F **(stated)**.
4. **Clean up.** Wait three days, then wash the seam with water and a Scotch-Brite pad to take off the amine blush before sanding it ([West System](https://eu.westsystem.com/instruction/epoxy-basics/final-epoxy-surface/), [archive](https://web.archive.org/web/2024/https://eu.westsystem.com/instruction/epoxy-basics/final-epoxy-surface/)). Sand as in step 8.
5. **Grip and cap.** Fit the sleeve as in step 9, then glue the butt cap on with a dab of thickened epoxy.

### Shopping list, PETG

For two paddles and the test pieces, prices from the same **2026-12-11** check. A † marks a price taken from a search result.

| Item | Qty | Source | Price |
|---|---|---|---|
| Bambu PETG HF, 1 kg | 1 | [Gigaparts](https://www.gigaparts.com/bambu-lab-petg-hf-black-3d-printer-filament-1-75mm-1kg-spool.html) or a reseller | $18.99 † |
| Bambu TPU 95A HF, 1 kg | 1 | [Ultimate 3D Printing Store](https://ultimate3dprintingstore.com/collections/bambu-lab/products/bambu-lab-tpu-95a-hf-filament-1-75mm-1kg-white) or a reseller | $41.99 † |
| West System 105-A resin with 206-A slow hardener, 1.2 qt kit | 1 | [Fiberglass Supply](https://fiberglasssupply.com/epoxy/west-system/west-system-105-epoxy-resin/west-system-kits-105-epoxy-with-206-slow-hardener/) | $94.12 |
| West System 300 mini pump set | 1 | [Rockler](https://www.rockler.com/west-system-mini-pump-set) | $31.99 |
| West System 406 colloidal silica, 1.7 oz | 1 | [Fiberglass Supply](https://fiberglasssupply.com/west-system-406-colloidal-silica-1-7-oz/) | $23.73 |
| 3M 6001 organic-vapour cartridges and 2091 P100 filters, a pair of each | 1 | hardware store | $27.98 † |
| **To buy** | | | **$238.80** |

The epoxy kit is far more than two paddles need. If you are building the maple paddles too, the epoxy, pumps, silica and cartridges are shared, and the PETG version adds only the two spools, **$60.98**. You also need mixing cups and sticks, a 4″ foam roller, polyethylene sheet and a Scotch-Brite pad.

## Open questions

- **Does a wall-to-wall weld hold?** 0.45 mm walls flared to 1.2 mm meet edge to edge at mid-thickness, which is where the core's shear crosses the joint. The coupon break test is the only evidence there will be. Everything else depends on it.
- **How long does the acetone take to leave**, and does what is trapped soften the walls? The vents are a design guess.
- **Is a 1.2 mm ASA face enough** over 10 mm cells? The stress estimate behind it is rough. The dent test decides.
- **Neck strength.** The neck is two welded halves with 50 % infill, not solid wood between skins. I would test one paddle to destruction, clamped by the head and loaded at the grip, before giving any away.
- **Weight.** 10.3 oz is heavy. The weight-budget levers come to about 8.5 oz, all of them traded against the dent and weld tests.
- **Ball feel, spin and sound.** The textured plate's grain on the faces is the only texture, and I have no measurement for any of these.
- **Flatness of a 241 mm ASA shell** on this printer, and how long each one takes: not measured.
- **The guard's ends** at the neck are held only by the chamfers. They may peel.
- **PETG version:** does epoxy hold on sanded PETG wall tops, and does 12.5 oz feel too heavy to play with? The coupon test answers the first; only a paddle answers the second.
- **Grip size.** 4.26″ assumes the sleeve stays 1.6 mm thick once stretched; fuzzy skin adds a little.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [rule, stated, derived, chosen, est.]
  generators:
    - tools/woodworking/printed_paddle_drawings.py
    - public/static/woodworking-3d/generate_printed_paddle_stls.py
  sources:
    - brief: a paddle like the curly maple one but using only 3D-printed materials (2026-12-11). Read as: every part of
      the finished paddle is printed ASA or TPU; joints are ASA dissolved in acetone and dowels cut from ASA filament
    - size rule (2.E.3, 2.E.4): https://playpickleball.com/2025-usa-pickleball-rules-section-2-court-and-equipment
    - Bambu ASA data sheet (density 1.05, HDT 100 C at 0.45 MPa): https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf
    - ASA glued and vapour-smoothed with acetone: https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30636/
    - Bambu TPU 95A data sheet (density 1.20, Shore 95A; the HF grade's sheet did not load): https://cdn.shopify.com/s/files/1/0645/5876/0155/files/Bambu_TPU_95A_Technical_Data_Sheet.pdf
    - commercial paddles 6.5-9.5 oz: retailer and maker guides (Dec 2026), as on the maple paddle page
    - revision 2026-12-11: plan cut from four paddles to two
    - revision 2026-12-11: PETG version added for fun/practice, same STLs, glued with West System 105/206 (PETG does not weld with acetone)
    - Bambu PETG HF (density 1.28, HDT 69 C at 0.45 MPa): https://eu.store.bambulab.com/en-ro/products/petg-hf
    - West System 206 pot life, working time, minimum temperature; amine blush; epoxy health effects: westsystem.com pages linked in the text
    - prices: search results, 2026-12-11; every row carries a dagger (ASA price from the maple paddle's check)
  notes: |
    (rule) = USA Pickleball equipment rule. (stated) = a published figure. (derived) = computed by the
    scripts. (chosen) = a design decision. (est.) = an estimate to replace with a measurement.
    The half-shell layup, wall-to-wall slurry weld, vent windows, slurry ratio, working time, skin
    thickness, handle infill and the TPU fits are design judgment, not taken from a published build.
    Tables are written by hand: re-run both scripts and update them after changing a constant. The
    shopping-list rows (both lists) sum to the printed totals; keep them summing.
-->
