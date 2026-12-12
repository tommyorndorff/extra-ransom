---
title: 'Curly Maple Pickleball Paddle (Proposed)'
sidebar:
  order: 43
---

A **proposed** gift paddle, not a tournament one: a **3D-printed ASA honeycomb core**, a **curly maple veneer** face on each side over a layer of glass cloth, a **wooden handle** built round a hardwood tongue that runs into the head, a **leather wrap**, and a **wiping urethane varnish** over everything. It is sized inside the USA Pickleball envelope but is not, and cannot be, on the approved list. The plan is for **two paddles** and a handful of practice coupons.

Nothing here has been built. Every number is tagged **(rule)**, **(stated)** for a published figure, **(chosen)**, **(derived)** by the scripts, or **(est.)**. I found no published build of a printed honeycomb core with veneer faces that gives measurements, so the bonding method below is carried over from how cored panels are made in general, and the [practice coupons](#practice-coupons) are a required step, not an optional one.

**What to expect.** The estimate is about **9.6 oz (271 g)**, at or just past the heavy end of commercial paddles (roughly 6.5 to 9.5 oz) and lighter than a solid plywood paddle. A wooden handle puts much of that weight in the hand, so the balance point is about 8.5″ from the butt. A wood face is smooth: it will not grip the ball the way a textured composite face does, and a printed core may sound different from a polypropylene one.

For a version made of nothing but printed ASA and TPU, see the [All-Printed Pickleball Paddle](/docs/woodworking/projects/printed-pickleball-paddle/).

## Face view

Drawn from the plan dimensions; not a photograph. Click any drawing for full size.

[![Face view of the finished paddle: curly maple faces with the curl running across, a wooden handle with a leather wrap, wood showing at the butt and the neck](/static/woodworking/pickleball-paddle-face.svg)](/static/woodworking/pickleball-paddle-face.svg)

## Drawings

[![Plan of the printed core and the wooden tongue: honeycomb head in two pieces joined on a zigzag splice, tongue pocket, lightening slot in the handle, main dimensions](/static/woodworking/pickleball-paddle-plan.svg)](/static/woodworking/pickleball-paddle-plan.svg)

[![Section through the head: varnish, veneer, glass cloth, bond film with fillets, and the honeycomb walls flared at both faces](/static/woodworking/pickleball-paddle-section.svg)](/static/woodworking/pickleball-paddle-section.svg)

[![Handle: side section showing the tongue, the skins running to the butt, the scales and the wrap, and a 3:1 cross-section of the octagon](/static/woodworking/pickleball-paddle-handle.svg)](/static/woodworking/pickleball-paddle-handle.svg)

**Full-size template:** [pickleball-paddle-template-print.pdf](/static/woodworking/pickleball-paddle-template-print.pdf) (six letter sheets, 1″ grid; print at 100 % and check the scale bar), from [pickleball-paddle-template.svg](/static/woodworking/pickleball-paddle-template.svg). It carries the outline, the tongue and the splice line.

The drawings come from `tools/woodworking/pickleball_paddle_drawings.py`. It refuses to draw if the outline breaks the size rule, if the splice comes too close to the tongue, if the upper core piece outgrows the printer, or if the handle section does not give the grip size.

## How it goes together

- **Core.** The head is an open-cell honeycomb printed flat in ASA. It is longer than a P1S plate, so it prints as two pieces that meet on a zigzag following the cell walls, 2¾″ above the head's bottom edge. The skins bridge the splice.
- **Tongue.** A piece of hardwood as thick as the core is the spine of the handle. It widens through the neck and runs 2¼″ into a pocket in the lower core piece, so the place where paddles usually break is solid wood between two skins. A slot milled through the handle part takes weight out; the scales cover it.
- **Skins.** Each face is one sheet of veneer with one layer of glass cloth behind it. It is laid up and cured flat on a plate first, show face down, and bonded to the core afterwards. A wet layup straight onto open cells lets resin run into them and lets the cell pattern print through thin veneer.
- **Handle.** The skins run all the way to the butt. Two ¼″ scales are glued over them and the stack is shaped to an octagon. Seen from the edge it is scale, a line of maple, tongue, a line of maple, scale.
- **Edge.** Two plies of the same veneer wrap the printed rim, with clear edge-guard tape over them: a bare veneer edge chips the first time it scrapes the court.

## Numbers

| Item | Value |
|---|---|
| Size rule | length + width, edge guard and butt cap included, **24″** or less; length **17″** or less; no limit on thickness or weight **(rule)** ([2025 rules, section 2.E](https://playpickleball.com/2025-usa-pickleball-rules-section-2-court-and-equipment), [archive](https://web.archive.org/web/2024/https://playpickleball.com/2025-usa-pickleball-rules-section-2-court-and-equipment)) |
| Overall | **16″ × 7¾″**, so length + width is 23¾″ **(chosen)**. The edge band adds about ⅛″ to each **(derived)**, which brings the sum to 24″; the optional butt cap adds 5/32″ more and takes it past |
| Head | **10¾″** long; corners **2½″** radius at the tip and **1¾″** at the handle end; **79.3 sq in** **(chosen, derived)** |
| Handle | **5¼″** long, **1¼″** wide, **1.08″** thick, with **5/16″** chamfers **(chosen)**. Bare wood is **3.93″** round; with a 1.5 mm leather wrap about **4.30″** **(derived, est.)** |
| Neck | **¾″** radius fillets, cut in the tongue **(chosen)** |
| Core | Bambu ASA, **½″ (12.7 mm)** thick, **10 mm** hex cells, **0.45 mm** walls (one extrusion line) flared to **0.9 mm** in the top and bottom 0.8 mm, **1.6 mm** solid rim **(chosen)** |
| Core pieces | lower **72 × 197 mm**, upper **204 × 197 mm**; each has its own wall on the splice with a 0.15 mm gap between them **(derived)** |
| Tongue | **½″** thick, **7½″** long: the 5¼″ handle plus **2¼″** in the head; **2¾″** wide at the head's bottom edge, tapering to a **1″** rounded tip. Lightening slot **¾″ × 3½″**, starting ½″ from the butt **(chosen)** |
| Scales | two, **¼″ × 1¼″ × 4½″**, the last ½″ ramped down to the face **(chosen)** |
| Skin, each face | 4 oz plain-weave glass in epoxy, then raw curly maple veneer **1/32″ (0.8 mm)**, grain along the paddle, so the curl runs across it; about **1.0 mm** together **(est.)** |
| Finished thickness | about **19/32″ (14.7 mm)** **(derived)** |
| Weight | about **271 g (9.6 oz)**; balance point about **8.5″** from the butt **(est.)** |

### Weight budget

Printed by `generate_paddle_stls.py`. The core weights come from the model's volume at ASA's 1.05 g/cm³ **(stated)**; the rest are estimates. Weigh each part as you go and write the real figure beside it.

| Part | Estimate | Measured |
|---|---|---|
| Printed core, lower piece | 21.5 g | |
| Printed core, upper piece | 60.4 g | |
| Two skins: glass, veneer, epoxy, bond film, varnish (941 g/m² over 86.1 sq in each) | 104.6 g | |
| Wooden tongue, at 0.60 g/cm³ (cherry or walnut; hard maple is about 0.70) | 38.6 g | |
| Two scales | 18.0 g | |
| Veneer edge band | 14.1 g | |
| Leather wrap, as cut | 10.0 g | |
| Glue at the tongue and under the scales | 4.0 g | |
| **Total** | **271.1 g (9.6 oz)** | |

Why the core is this light: a honeycomb's density, as a fraction of solid, is twice the wall thickness over the cell size **(derived)**. One-line walls on 10 mm cells give 9 %, and the open cells of this head weigh about 61 g. The 8 mm cells with 0.8 mm walls from my first notes would have been 20 %, about 135 g for the cells alone.

**Why 1/32″ veneer and not thinner or thicker.** The first version of this plan used 1/42″ (0.6 mm). At 1/32″ the two faces weigh about 12 g more, and in return there is wood to spare when the skins are trimmed and levelled, less resin reaches the show face, and the skin spans the cells more stiffly. 1/16″ would add about 70 g and make an 11 oz paddle.

To take weight out: use a lighter handle wood, widen the slot to ⅞″, thin the scales to 3/16″ (the grip gets ⅛″ thinner), or change `CELL` to 12 mm, which saves about 10 g and leaves the skin spanning wider cells.

## Printed parts

| Part | File | Qty for two paddles | Preview |
|---|---|---|---|
| Core, lower piece: honeycomb with the tongue pocket, 72 × 197 × 12.7 mm | [`paddle_core_lower.stl`](/static/woodworking-3d/paddle_core_lower.stl) | **2** | <img src="/static/woodworking-3d/previews/paddle_core_lower.png" width="120"> |
| Core, upper piece, 204 × 197 × 12.7 mm | [`paddle_core_upper.stl`](/static/woodworking-3d/paddle_core_upper.stl) | **2** | <img src="/static/woodworking-3d/previews/paddle_core_upper.png" width="120"> |
| Test coupon: 100 mm square of the same honeycomb | [`paddle_test_coupon.stl`](/static/woodworking-3d/paddle_test_coupon.stl) | **4 to 6** | <img src="/static/woodworking-3d/previews/paddle_test_coupon.png" width="120"> |
| Tongue template, 6 mm thick, slot included | [`paddle_tongue_template.stl`](/static/woodworking-3d/paddle_tongue_template.stl) | **1** | <img src="/static/woodworking-3d/previews/paddle_tongue_template.png" width="120"> |
| Handle gauge: a plate with the bare octagon cut out | [`paddle_handle_gauge.stl`](/static/woodworking-3d/paddle_handle_gauge.stl) | **1** | <img src="/static/woodworking-3d/previews/paddle_handle_gauge.png" width="120"> |
| Butt cap, optional | [`paddle_butt_cap.stl`](/static/woodworking-3d/paddle_butt_cap.stl) | **0 to 2** | <img src="/static/woodworking-3d/previews/paddle_butt_cap.png" width="120"> |

Two cores, six coupons and the jigs come to about **330 g** of ASA before brims **(derived)**, so one 1 kg spool covers them.

**Why ASA.** A paddle left in a car gets hot. Bambu's data sheet gives ASA a heat-deflection temperature of **100 °C** at 0.45 MPa **(stated)** ([data sheet](https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf), [archive](https://web.archive.org/web/2024/https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf)). PLA softens far below that, PETG is marginal, and polypropylene, which commercial cores use, bonds poorly with epoxy and has no Bambu profile.

**Print settings (est.; nothing printed yet).** 0.4 mm nozzle, 0.2 mm layers, the textured plate, a 5 mm brim, door and lid closed, and let the part cool in the chamber before lifting it. The model is nothing but walls, so infill and top and bottom layers do not matter, but the wall generator does: use **Arachne**, and check in the slice preview that every cell wall is one unbroken line from bottom to top and the flared layers are two. If walls go missing, raise `WALL` to your line width and regenerate. Put the long side of the upper piece along the plate's back edge: the front-left corner of a P1S plate is kept clear for the filament cutter.

**Flatness.** A 204 mm ASA part may lift at the corners. A core that rocks on a flat plate by more than about 0.5 mm should be reprinted, not pressed flat into the skins.

The jigs print in anything.

The source is [`generate_paddle_stls.py`](/static/woodworking-3d/generate_paddle_stls.py) (`pip install manifold3d trimesh numpy matplotlib`). It repeats the drawing script's numbers, imports that script to check they agree, checks that the pieces fit the plate, that the two core pieces do not overlap and that the tongue clears its pocket, and prints the weight budget. Change both scripts together and run both.

## Materials and shopping list

For **two paddles and the coupons**. Prices were checked on **2026-12-11**. A † marks a price taken from a search result because the product page would not load: confirm it before ordering. Shipping and tax are not included.

| Item | Qty | Source | Price |
|---|---|---|---|
| West System 105-A resin with 206-A slow hardener, 1.2 qt kit | 1 | [Fiberglass Supply](https://fiberglasssupply.com/epoxy/west-system/west-system-105-epoxy-resin/west-system-kits-105-epoxy-with-206-slow-hardener/) | $94.12 |
| West System 300 mini pump set | 1 | [Rockler](https://www.rockler.com/west-system-mini-pump-set) | $31.99 |
| West System 406 colloidal silica, 1.7 oz | 1 | [Fiberglass Supply](https://fiberglasssupply.com/west-system-406-colloidal-silica-1-7-oz/) | $23.73 |
| Glass cloth, style 1522 plain weave, 50″ wide (sold as 3.7 oz) | 1 yd | [Fiberglass Supply](https://fiberglasssupply.com/style-1522-x-50-in-3-7oz-plain-weave-e-glass/) | $12.37 |
| Nylon peel ply, 60″ wide | 1 yd | [Fibre Glast](https://www.fibreglast.com/product/Nylon_Released_Peel_Ply_582) or Aircraft Spruce | $13.50 † |
| Clear polyethylene sheeting, 4 mil (release film for the plates) | 1 roll | [Home Depot](https://www.homedepot.com/p/300300590) | $15.99 † |
| Curly maple veneer, raw, 1/32″, leaves at least 9″ wide | 8 sq ft | [Klingspor's](https://www.woodworkingshop.com/asheville/), Fletcher | to quote |
| Bambu ASA, 1 kg | 1 | Bambu Lab store or a reseller | $29.99 † |
| Tourna leather replacement grip, 1″ × 45″ | 1 | [Tennis Warehouse](https://www.tennis-warehouse.com/Tourna_Leather_Replacement_Grip_/descpageUNIQUE-UTLRG.html) | $14.95 |
| General Finishes Arm-R-Seal urethane topcoat, satin, pint | 1 | [Rockler](https://www.rockler.com/general-finishes-arm-r-seal-urethane-topcoat-satin) | $25.99 † |
| JOOLA clear edge-guard tape, 30 mm × 850 mm | 2 | [Pickleball Central](https://pickleballcentral.com/joola-pickleball-clear-edge-guard-tape/) | $19.90 |
| 3M 6001 organic-vapour cartridges and 2091 P100 filters, a pair of each | 1 | hardware store | $27.98 † |
| **To buy, veneer not included** | | | **$310.51** |
| *Optional:* TransTint dye, Honey Amber, 2 oz | 1 | [Klingspor's](https://www.woodworkingshop.com/product/HS6001) | $22.95 |
| *Optional:* Gamma lead tape, ¼″ × 72″ | 1 | [Tennis Warehouse](https://www.tennis-warehouse.com/Gamma_Lead_Weight_Tape_1_4_inch/descpageGAMMA-LEADQUAR.html) | $6.99 |
| **With the options** | | | **$340.45** |

Notes on the list:

- **Veneer.** Ask Klingspor's for raw curly maple at 1/32″ in leaves at least 9″ wide, and add their quote to the total. Four skins at 9″ × 18″ need 4½ sq ft; the rest is edge band, coupons and one spoiled skin. If they can only supply 1/42″ or 1/45″ it still works: change `SKIN_T` in both scripts and re-run them. [Certainly Wood](https://certainlywood.com/product/c-maple-25242-1a/) lists curly maple at $3.25 per sq ft by mail but does not state its thickness. Do not use paper-backed veneer: it puts a paper layer between wood and glass.
- **Epoxy.** Each paddle uses about 90 g mixed, waste included **(est.)**, so the 1.2 qt kit, the smallest, covers two with plenty over. Use the 206 slow hardener: it gives 20 to 25 minutes in the cup and 90 to 110 minutes as a thin film at 72 °F, and should not be used below 60 °F **(stated)** ([West System](https://www.westsystem.com/206-slow-hardener/), [archive](https://web.archive.org/web/2024/https://www.westsystem.com/206-slow-hardener/)). In December that means a heated shop.
- **Leather grips.** One 45″ grip should wrap both 3½″ handles, about 16″ each **(est.)**. Buy a second if you want a spare.
- **Varnish.** A wiping urethane varnish, not spar varnish. Spar varnish is made soft and flexible for wood that moves outdoors, and its UV filters protect epoxy that sits in the sun; here the epoxy is behind the veneer and the face takes ball impacts, so a harder film in thin wiped coats suits it better **(chosen)**. It also ambers the maple, which may bring out the curl enough to skip the dye. For a pale face use a waterborne polyurethane instead. A pint is far more than two paddles need.
- **Dye.** Optional. Decide on the coupon whether the varnish alone gives the colour you want.
- **Edge tape.** Widths on the labels are confusing: the tape sold "for 16 mm paddles" is 30 mm wide, and it suits this 14.7 mm paddle with a wider wrap onto the faces.
- **Local.** [Klingspor's Woodworking Shop](https://www.woodworkingshop.com/asheville/), 270 Rutledge Rd Unit A, Fletcher, NC, 828-687-3940, lists the dye. I did not find West System epoxy on its site, and I have not confirmed that it stocks Arm-R-Seal or the veneer; call before driving.

**Probably in the shop already:** hardwood offcuts for two tongues (½″ × 3″ × 8″) and four scales (¼″ × 1¼″ × 4½″); two flat melamine or MDF plates about 10″ × 19″; weights or clamps; mixing cups and sticks; a plastic squeegee and a 4″ foam roller; nitrile gloves; blue tape and packing tape; sandpaper from 80 to 320; denatured alcohol.

## Pressing: cauls, and the food vacuum sealer

The baseline is two flat plates and weight. Cover each plate with polyethylene sheet or packing tape, which epoxy does not stick to. For curing a skin, 25 to 50 lb spread over the plate is enough; for bonding a cured skin to the core, the same. Neither job needs high pressure, and the core must not be pressed out of flat.

A **food vacuum sealer** can press a skin onto its plate: an 11″ bag roll takes a 9″-wide plate, and once the bag is sealed it holds without the pump. It has three limits. It pulls full vacuum with no way to turn it down, and that much pressure can push resin through thin figured veneer to the show face. Wet epoxy must be kept well back from the seal and the pump. And a bag pulled tight over a plate's edge can bend an overhanging skin. So treat it as an experiment: press one coupon skin in the sealer and one under a caul, and use whichever gives the cleaner show face. I would not put the open core in it.

## Practice coupons

Do these before cutting good veneer. Each uses one printed coupon and an offcut of veneer and cloth.

1. **Bond strength.** Sand the coupon's faces on 80-grit stuck to a flat plate, wipe with alcohol, and bond a cured skin to it as in the build sequence. After three days, pry the skin off with a chisel. A good bond tears wood or glass, or breaks cell walls; a bad one lifts the epoxy cleanly off the plastic. One 2025 study of adhesives on printed parts found ASA gave the weakest joints of the filaments it tested, and that abrading helped ([Springer](https://link.springer.com/article/10.1007/s40194-025-02048-9), [archive](https://web.archive.org/web/2024/https://link.springer.com/article/10.1007/s40194-025-02048-9)), so this is the test that matters most. If the bond is poor, raise the flare width (`FLARE`) for more glue area and try again.
2. **Bleed-through.** Lay up one skin under a caul and one in the vacuum sealer. When cured, wipe the show faces with mineral spirits: resin that came through shows as dark blotches.
3. **Dye and varnish.** On a cured skin, try the varnish alone on one half of the bare show face, and dye followed by varnish on the other. If resin did come through, dye will take unevenly; the alternative is to dye the veneer before the layup and let it dry overnight. Try that on a coupon too. Keep oil-based stains and oils off the veneer: epoxy does not bond well over them.
4. **Drop a ball on it.** A finished coupon tells you how the face sounds and whether a hard hit dents it between cell walls.

## Build sequence

1. **Print** the cores and weigh them. Check each for flatness on a plate.
2. **Tongue.** Measure the printed core's thickness with calipers and plane the tongue stock to match it, not to a nominal ½″. Stick the printed template to the blank, bandsaw close and flush-trim with a pattern bit. Mill the slot. Check the fit in the pocket: about 0.25 mm of gap all round.
3. **Assemble the core.** On a film-covered plate, dry-fit the two core pieces and the tongue against the paper template. Butter the splice walls and the pocket with epoxy thickened with 406 to a mayonnaise consistency, push together, and weight the assembly flat while it cures. The tongue's faces must be flush with the core's faces.
4. **Flatten and key.** Sand both faces of the assembly on 80-grit over a flat plate until every cell wall shows a fresh, dull edge. Vacuum and wipe with alcohol. Weigh.
5. **Cut the veneer** into 9″ × 18″ leaves, grain along the length. Two consecutive leaves per paddle give matching faces. Tape each leaf show face down on a film-covered plate.
6. **Lay up the skins.** Mix about 30 g of 105/206 for each skin. Spread a thin coat on the veneer's back with the squeegee, lay the glass on, and work resin through until the cloth is clear with no white patches and no pools. Lay on peel ply, then film, then the second plate and the weights. Cure 24 hours at 65 °F or warmer.
7. **Weigh the skins** after peeling off the peel ply. A 9″ × 18″ skin should be about 84 g **(est.)**; much more means too much resin.
8. **Bond the first skin.** Roll a thin, even film of 406-thickened epoxy onto a sheet of film, and press the core onto it face down so every wall picks up a bead, or roll it straight onto the cell tops. Wet the tongue's face the same way. Set the core on the skin's glass side, **skin underneath**, so the epoxy sags down the walls into fillets, and weight it. Cure overnight.
9. **Bond the second skin** the same way, with the paddle turned over so the new skin is underneath.
10. **Trim.** Flush-trim the skins to the rim and the tongue with a bearing bit, or saw close and sand. Weigh.
11. **Edge band.** Rip veneer strips ⅝″ wide along the grain. Glue two plies round the rim from one side of the neck to the other with epoxy, pulled tight with tape. When cured, plane and sand them flush with the faces and ease the corners. The edge tape goes on last, after the finish.
12. **Scales.** Sand the veneer where the scales land. Glue the scales on with epoxy and clamp lightly. Shape the handle with a plane, rasp and file: first the 5/16″ chamfers, then ease the eight corners until the gauge slides from butt to neck. Blend each scale's ramp into the face at the neck.
13. **Finish.** At least three days after the last epoxy, wash the whole paddle with water and a Scotch-Brite pad to take off the amine blush, and only then sand ([West System](https://eu.westsystem.com/instruction/epoxy-basics/final-epoxy-surface/), [archive](https://web.archive.org/web/2024/https://eu.westsystem.com/instruction/epoxy-basics/final-epoxy-surface/)). Sand to 220, dye if the coupon said to, and wipe on four thin coats of the urethane varnish with a lint-free rag, rubbing lightly with 320 or a grey pad between coats once each is dry. Varnish the handle too, under the wrap.
14. **Wrap** the handle from ½″ above the butt to the scale's ramp, glue on the butt cap if you want one, apply the edge tape over the edge band, and weigh. Hang the paddle on a finger to find the balance point. If it feels too light in the head, lead tape on the edge at the tip moves it.

## Safety

- **Epoxy sensitizes.** Skin contact can cause an allergy that gets worse with each exposure ([West System](https://www.westsystem.com/safety/health-effects-from-overexposure-to-epoxy/), [archive](https://web.archive.org/web/2024/https://www.westsystem.com/safety/health-effects-from-overexposure-to-epoxy/)). Wear nitrile gloves and long sleeves, and clean up with soap and water or alcohol on the tool, never solvent on skin.
- **Do not sand epoxy that is not fully cured.** Wear the P100 filters for all sanding of cured epoxy and glass, and the organic-vapour cartridges while mixing and varnishing.
- **ASA gives off styrene** while printing. Run the printer in a ventilated room that nobody is sitting in, with the chamber closed, and let the chamber air out before opening it.
- **Glass cloth** sheds fibres that itch. Cut it with sharp scissors, and trim cured skins with dust collection running.
- **Varnish and dye rags** go flat outdoors to dry, or into water in a closed metal can.

## Open questions

- **Does epoxy hold on ASA cell walls?** Unknown until the peel coupon. Everything else depends on it.
- **Is one 0.45 mm line stiff enough?** The walls only have to keep the skins apart and carry shear, and aircraft honeycomb walls are far thinner, but a printed single line has layer seams. Twist a bare core gently before skinning it.
- **Ball feel and sound.** Wood faces on a stiff printed core will play differently from carbon on polypropylene. I have no measurement to offer.
- **Face wear.** Even a hard varnish over veneer will mark where the ball hits, because the maple under it compresses. The glass behind the veneer is there to stop splits along the grain, not dents.
- **Flatness of a 204 mm ASA print** on this printer, and how long each piece takes: not measured.
- **Veneer supply and bleed-through.** 1/32″ curly maple from Klingspor's is not confirmed. Curly figure is partly end grain, so some resin may still come through.
- **Grip size.** 4.30″ assumes a 1.5 mm wrap; leather grips vary. Wrap an offcut shaped with the gauge before shaping both handles.
- **The splice.** It sits 2¾″ up the head, below the middle of the face. Whether it can be felt or heard in play is unknown.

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
    - tools/woodworking/pickleball_paddle_drawings.py
    - public/static/woodworking-3d/generate_paddle_stls.py
    - tools/woodworking/print_tiles.py public/static/woodworking/pickleball-paddle-template.svg --ppi 40 --grid
  sources:
    - revision 2026-12-11: plan cut from four paddles to two (quantities, glass, veneer, grips, edge tape, totals)
    - revision 2026-12-11: veneer 1/42 in to 1/32 in, spar varnish to wiping urethane varnish, edge tape made standard
    - brief: four non-certified gift paddles; Bambu P1S honeycomb core, curly maple veneer, varnish, hand-built wooden handle from offcuts with a leather wrap (2026-12-11)
    - size rule (2.E.3, 2.E.4): https://playpickleball.com/2025-usa-pickleball-rules-section-2-court-and-equipment
    - Bambu ASA data sheet (density 1.05, HDT 100 C at 0.45 MPa): https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf
    - West System 206 pot life, working time, minimum temperature: https://www.westsystem.com/206-slow-hardener/
    - amine blush, wash before sanding: https://eu.westsystem.com/instruction/epoxy-basics/final-epoxy-surface/
    - adhesive joints on printed PLA, PETG, ABS, ASA: https://link.springer.com/article/10.1007/s40194-025-02048-9
    - commercial paddles 6.5-9.5 oz, 13-16 mm cores, about 8 mm polypropylene cells: retailer and maker guides (Dec 2026)
    - prices: product pages and search results, 2026-12-11; rows marked with a dagger were not confirmed on a product page
  notes: |
    (rule) = USA Pickleball equipment rule. (stated) = a published figure. (derived) = computed by the
    scripts. (chosen) = a design decision. (est.) = an estimate to replace with a measurement.
    Pre-cured skins, the bond-film method, pressing weights, skin areal weights and the handle
    construction are design judgment, not taken from a published paddle build. Tables are written by
    hand: re-run both scripts and update them after changing a constant. The shopping-list rows sum
    to the printed totals; keep them summing.
-->
