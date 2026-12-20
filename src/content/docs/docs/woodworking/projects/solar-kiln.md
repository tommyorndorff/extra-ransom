---
title: Solar Kiln for Pre-Drying Yellow Pine (Proposed)
sidebar:
  order: 46
---

A **proposed** small solar lumber kiln, sized to hold the 2×12 southern yellow pine (SYP) for the [Roubo workbench](/docs/woodworking/furniture-plans/roubo-workbench/): a **96″ × 72″** insulated box in the yard with a **45° double-glazed roof** facing south, **two fans** on a timer, and a stack of **about 260 board feet** of 2× stock in one load. The plan is to bring the pine down toward the garage's moisture level in days or weeks instead of the 2–3 months it takes sitting stickered in the garage, then move it into the shop for a short stay before milling.

It follows the **Virginia Tech solar kiln** ([Publication 420-030](https://www.pubs.ext.vt.edu/content/dam/pubs_ext_vt_edu/420/420-030/CNRE-218.pdf), [archive](https://web.archive.org/web/2024/https://www.pubs.ext.vt.edu/content/dam/pubs_ext_vt_edu/420/420-030/CNRE-218.pdf)), scaled down from its 750–1,000 board-foot size, and checks the airflow against the [Oklahoma State fact sheet FAPC-161](https://extension.okstate.edu/fact-sheets/basics-of-solar-lumber-drying) ([archive](https://web.archive.org/web/2024/https://extension.okstate.edu/fact-sheets/basics-of-solar-lumber-drying)); I read both in full (the Oklahoma State copy from a PDF you supplied).

> **How the numbers are tagged.** **(stated)** = from Virginia Tech 420-030 or Oklahoma State FAPC-161. **(derived)** = worked out from stated figures. **(chosen)** = my decision. **(est.)** = a guess: all drying times and costs are, since neither source gives a schedule for 2× yellow pine. Drawings come from `tools/woodworking/solar_kiln_drawings.py`, which asserts the pile fits, the clearances hold and the load fits.

## Do you need one?

Probably not for kiln-dried stock, and yes for green stock.

- **Kiln-dried (KD, S-DRY) 2×12s** already start at 19% or less. Stickered in the garage they reach equilibrium in about **2–3 months** (Roubo page); the kiln can do it in **days to a few weeks (est.)**, which matters if you are in a hurry.
- **Green (S-GRN) stock** needs a kiln or a year of air drying. This is where it pays.
- It is **not cheap**: I estimate **$1,200–1,900** to build (est., below). Oklahoma State quotes **$600–700** for small homemade kilns (no year given, so older dollars), and a lighter single-glazed version of this design would land between.

## What the sources say (and what I took)

| Item | Source figure | Used here |
|---|---|---|
| Roof angle | 45° facing south; **latitude + 10°** for winter use (their site is 37° N so 47°, built at 45°) (VT, stated); 40–45° (OSU, stated) | 45° (chosen); steeper is slightly better in winter at your latitude, 45° is easy to frame |
| Collector size | **1 ft² of clear roof per 10 bf of 1″ oak**; "too little heat for pine", so load less or add collector (VT, stated); 1 ft² per 8–10 bf (OSU, external collector) | **3.5 bf per ft²** (derived): about **2.8× VT's heat per board foot**, which is the point for pine; you can cover part of the roof to throttle it |
| Capacity | VT: 750–1,000 bf of 1″ lumber, about a month in "moderately sunny weather"; OSU: 150–250 bf on 90–100 ft² | 258 bf nominal (derived) on 48 ft² |
| Walls and floor | 2×4 walls and 2×6 floor, insulated, **⅜″ exterior ply both sides**, vapor barrier on the floor insulation, interior painted black (VT, stated) | same, R-11 walls, R-19 floor (chosen) |
| Glazing | greenhouse corrugated polycarbonate; **two layers** separated by 2×4 for winter or cooler climates (VT, stated) | two layers (chosen) |
| Fans | VT: three three-speed window fans in a **baffle** ending 3 ft below the roof, **18″ in front of the north wall**; **fans off at night** | 2 fans in a baffle at the pile's north face (chosen, see below) |
| Air through the pile | **about 150 ft/min** (OSU, stated) | **403 cfm** by OSU's formula (derived, 7⅙ ft × 6 layers × ¾″ stickers ÷ 12 × 150) |
| Clearance | **1 ft of clear space** between the pile and the north and south walls (VT, stated) | 13¾″ each side (derived) |
| Stickers | ¾″ × 1¼″, **every 12–18″**, each directly above the one below, every board end supported (VT, stated) | every 16″ |
| Vents | on the **north wall**, closable (VT, stated) | 4 vents 16″ × 8″ (est.) |
| Temperature | operating range about **120–130°F** (OSU, stated); an **empty kiln can exceed 200°F** and melt plastic fan blades (VT, stated) | never leave it empty and closed |
| Final moisture | interior use **6–8%**, exterior **12–15%**, framing lumber **19%** (VT, stated) | **the garage's reading**, not 6–8% (chosen) |
| Monitoring | **sample boards** weighed and oven-dried (oven 215–218°F); meters are **not accurate above 30%** (VT, stated) | same |
| Pine drying rate | "softwoods are typically able to dry at a much faster rate, and losses above **10% per day are quite common**" (VT); their daily-loss tables list **hardwoods only** (VT and OSU) | no published limit for 2× SYP; see the schedule |

## Drawings (true scale)

**Section, looking east (south at the left)**

[![Section of the kiln: low south wall at the left, a 45 degree double-glazed roof rising to a tall north wall, the lumber pile on bearers with a black cover, a baffle with fans at the pile's north face, a vent in the north wall and arrows showing the air loop up the roof, through the fans, down the north gap and through the pile](/static/woodworking/solar-kiln-section.svg)](/static/woodworking/solar-kiln-section.svg)

**Plan**

[![Plan: 96 by 72 inch box with the pile 36 inches wide on stickers every 16 inches, two fans in the baffle at the pile's north face, four vents in the north wall and the 48 inch east end door](/static/woodworking/solar-kiln-plan.svg)](/static/woodworking/solar-kiln-plan.svg)

**East end elevation (the loading door)**

[![East end: the trapezoid end wall from 24 inches at the south up to 96 inches at the north, with the 48 by 30 inch two-leaf door](/static/woodworking/solar-kiln-end.svg)](/static/woodworking/solar-kiln-end.svg)

**South elevation (the glazing)**

[![South elevation: four 26 inch panels per layer on the 72 inch rise of the roof above the 24 inch south wall](/static/woodworking/solar-kiln-south.svg)](/static/woodworking/solar-kiln-south.svg)

**The pile**

[![The pile: three 2×12s across and six layers on 4×4 bearers with stickers between layers and a black plywood cover, and a side view of the stickers every 16 inches](/static/woodworking/solar-kiln-pile.svg)](/static/woodworking/solar-kiln-pile.svg)

## How it works

Sun comes through the double glazing and heats the black interior and the black pile cover. The warm air rises along the roof to the baffle, where the **fans** push it down the **north gap**, **horizontally through the pile** (the stickers make the channels) and out the **south gap**, back up to the roof to be heated again. Moist air leaves through the **north-wall vents**. The kiln stays warm through the afternoon and cools at night; **the fans are off at night** so the humidity rises and relieves the stress built up in the day (VT).

## Numbers

| Item | Value | Source |
|---|---|---|
| Outside | 96″ × 72″, south wall 24″ tall, north wall 96″ tall | chosen (sheet-aligned) |
| Inside | 87½″ × 63½″ (4¼″ walls) | derived |
| Floor deck | 9¾″ above the ground (4×4 skids, 2×6 joists, ¾″ ply) | chosen |
| Roof | 45°, 101-13/16″ on the slope, glazing overhangs the south wall by 3″ | derived / chosen |
| Glazing | 4 panels of 26″ × 10′ per layer, 2 layers, 2″ laps; **about 68 ft² clear** (70 ft² gross) | derived |
| Load | 258 bf nominal capacity vs. the Roubo's 240 bf (derived) | derived |
| Pile | 3 boards across (36″) × 6 layers × up to 86″ long; 17½″ high on 4×4 bearers with a ½″ black cover | derived |
| Clear to the walls | 13¾″ south and north | derived (VT asks for 1 ft) |
| Air through the pile | 403 cfm by the OSU formula; open area 2.4 ft² × 150 fpm ≈ 360 cfm | derived |
| Fans | 2 × 20″ box or window fans on a timer; their free-air rating is far above 403 cfm, but a pile cuts the flow a lot, so **measure at the south face** with an anemometer | chosen / est. |
| Baffle | ½″ ply, 87½″ × 60½″, at the pile's north face; fans cut into its top | derived |
| Vents | 4 × 16″ × 8″ in the north wall, with covers | est. |
| Door | east end, 48″ × 30″, two 24″ leaves | chosen |

The kiln holds the Roubo's lumber **crosscut to 86″ or shorter**: the 16′ boards cut into two 86″ lengths, the 24′ board into 35″ legs, and the chop and rail pieces as on the Roubo page. Shorter pieces share a layer end to end.

## Cut list

| Part | Qty | Size | Notes |
|---|---|---|---|
| Rim joists (E–W) | 2 | 2×6 × 96″ PT | treated: near the ground |
| Floor joists (N–S) | 7 | 2×6 × 69″ PT | 2 ends and 5 at 16″ on centre |
| Skids | 3 | 4×4 × 96″ PT | on gravel or pavers |
| Floor deck | 1½ sheets | ¾″ exterior ply | R-19 batts and 6-mil poly under it |
| South wall | 2 plates, 7 studs | 2×4 × 96″; studs 21″ | ⅜″ ply both sides, R-11 |
| North wall | 2 plates, 7 studs | 2×4 × 96″; studs 93″ | vents cut in |
| End walls (2) | 2 bottom plates, 2 sloped top plates, 5 studs each | 65″; 91-15/16″ (45° ends); studs about 24½″ to 86″, cut to fit | the east end carries the door |
| Rafters | 5 | 2×4 × 104-13/16″, on edge, 24″ on centre | sit on the south and north plates |
| Purlins | 5 | 2×4 × 96″, flat, across the rafters about 24″ apart up the slope | carry the lower panels |
| Spacers | 5 | 2×4 × 96″, flat, over each purlin line | carry the upper panels |
| Baffle | 1 | ½″ ply 87½″ × 60½″ | two 20″ fan openings, edge weatherstripped |
| Pile cover | 1 | ½″ ply 36″ × 86″ | painted black |
| Door leaves | 2 | ½″ ply on 2×2 frames, 24″ × 30″ | strap hinges, weatherstrip, hasp |

## Bill of materials

| Item | Qty | Notes | Cost (est., unchecked) |
|---|---|---|---|
| 2×6 PT × 8′ / × 12′ | 2 / 4 | rims and joists | $60–90 |
| 4×4 PT × 8′ | 3 | skids | $45–75 |
| 2×4 × 8′ / × 10′ | about 33 / 15 | walls, plates, rafters, purlins, spacers, door frames, baffle supports | $200–300 |
| ⅜″ exterior ply, 4×8 | 11 | walls both sides, 280 ft² of faces (derived) | $330–460 |
| ¾″ exterior ply, 4×8 | 2 | floor deck | $110–150 |
| ½″ ply, 4×8 | 3 | baffle, cover, doors | $90–135 |
| R-11 3½″ batts | about 160 ft² | walls; paper-faced, not foil (VT) | $60–90 |
| R-19 batts | about 55 ft² | floor | $40–60 |
| 6-mil poly | 1 sheet | over the floor insulation | $15 |
| Corrugated greenhouse polycarbonate, 26″ × 10′ | 8 | 2 layers × 4 panels, cut to about 105″; closure strips and foam | $280–440 |
| Panel screws with neoprene washers; sealant; flashing tape | | | $60–90 |
| Box fans, 20″ | 2 | window fans have plastic blades like VT's; box fans work | $60–100 |
| Outdoor timer, GFCI outlet or cord, 50′ cord | 1 | humidistat optional | $50–80 |
| Foundation vents, 16″ × 8″ | 4 | | $30–50 |
| Strap hinges, hasp, weatherstrip | | | $50–80 |
| Black rubber-based sealer, 2 gal | | VT used it as vapor barrier and absorber | $90–150 |
| Exterior paint, 1 gal; end-grain sealer (Anchorseal), 1 qt | | | $60–90 |
| Moisture meter, scale, oven thermometer, max/min thermometer | | pin meter you may own; sample boards need a 0.1 lb scale and an oven to 215°F | $30–80 |
| **Total** | | | **about $1,200–1,900** |

Prices are an estimate and have not been checked against a seller.

## Drying schedule and moisture targets

**Targets.** Aim for **the garage's moisture level, not 6–8%**. A bench lives at the garage's equilibrium (commonly 10–14% in the humid Southeast, est.; measure a dry scrap that has sat there a month). Stop the kiln when the sample boards read **within 1–2 points of the garage level**. A kiln can dry pine to 6–10% easily (OSU), and boards that come out too dry will take the moisture back in the garage and swell.

**Expected time (est., not from either source):**

| Start | Sunny summer | Winter |
|---|---|---|
| Kiln-dried (15–19%) | 3–7 days | 1–3 weeks |
| Green (30% and up) | 2–4 weeks | 4–8 weeks, and it may stall on overcast spells |

Virginia Tech's figure of about a month is for 1″ oak in Blacksburg in "moderately sunny weather"; pine is faster, 1½″ stock is slower, and December is not June.

**Procedure.**
1. **Before loading.** Crosscut to 86″ or less (see the Roubo page); **rip after drying, not before**, since a wide board released by a rip moves. Seal the cut ends with end-grain sealer. Meter every board and note it.
2. **Sample boards.** Cut 2–3 from the **wettest, widest boards with the most heartwood** (VT's rule), 24–30″ long, 12″ from the end of a board and free of knots. Weigh the two 1″ sections right away, oven-dry them at 215–218°F (about 15–35 hours; OSU), then weigh the rest, end-seal them and put them in the pile. Weigh the sample board daily and compute its moisture content. Use the pin meter once the boards are below **30%**; it is not accurate above that.
3. **Stack.** 3 across, 6 layers, ¾″ × 1¼″ stickers every 16″ **directly above each other**, with every board end on a sticker; bearers under the sticker lines; a top row of stickers and the **black cover**, weighted with concrete blocks. Keep 1 ft of clear space each side.
4. **First days.** **Cover about a third of the roof** with plywood (VT's best way to throttle heat) and keep the **vents nearly closed**. Fans on the timer from **mid-morning to early evening**, off at night. Look at the boards' ends and faces every day for new checks.
5. **Watch the daily loss.** There is no published safe rate for 2× SYP; VT says softwoods dry fast, with losses above 10% per day common. **Treat that as a ceiling above 30% moisture content while the surface is wet (est.)**: if a sample loses more, or checks open, **cover more roof, cut the fan hours or both**.
6. **Open up.** As the samples fall under about 30%, uncover the roof and crack the vents to let the humid air out, and run the fans through the sunny part of the day.
7. **Stop** when the samples read within 1–2 points of the garage's level and **ten pin-meter readings across the pile are within 2 points of each other**.
8. **Cool.** Open the door and let the pile cool a day. **Never leave the kiln empty and closed in sun**: it can pass 200°F (VT) and melt fan blades.
9. **The short stay in the shop.** Carry the pile into the garage or shop **stickered and flat** for **1–2 weeks**, meter again, **then rough-mill and rest 1–2 weeks** before the final milling (the staged milling in the Roubo page). If it is still moving, give it another week.

## Build steps

1. **Site.** A level pad of gravel or pavers in the yard, **open to the south from about 9 am to 3 pm**, clear of trees and the house wall, and a GFCI outlet for the fans. Check your local accessory-structure and HOA rules.
2. **Floor.** Frame the 2×6 PT rim and joists on the three skids, fit the R-19 batts, lay the poly over them (VT's vapor barrier), and screw on the ¾″ ply deck.
3. **Walls.** Frame the four walls flat on the deck: 2×4 studs at 16″, the south and north walls full width and the end walls between them, with the 45° top plates. Sheathe the **inside** faces first and paint them with **two coats of black rubber-based sealer**, fit the paper-faced batts, then sheathe the outside. Leave the east door opening.
4. **Roof frame.** Cut a seat for each of the five rafters over the south and north top plates, then fix the five purlins across them. Add closure strips at the top and bottom of the corrugations.
5. **Baffle and fans.** Hang a 2×4 frame from the rafters at the pile's north face, 54″ from the south face, and fix the ½″ ply to it. Cut two 20″ openings for the fans near the top, weatherstrip all the baffle's edges, and mount the fans on the timer.
6. **Vents and doors.** Cut the four vent openings in the north wall (with covers). Build the two door leaves, hang them with strap hinges, and fit weatherstrip and a hasp.
7. **Glazing.** Set the lower panels on the purlins, lap them one corrugation, put the 2×4 spacers over the purlin lines, and fix the upper panels through the spacers. **Face the UV-protected side out** (check the maker's label), use neoprene-washer screws and seal the ends.
8. **Exterior.** Paint the outside with exterior paint (not aluminum or another vapor barrier, VT says; moisture in the walls has to be able to get out). Anchor the kiln to the ground against wind and snow.
9. **Test, empty.** Run it for a sunny day **with the door and vents open**. Read the temperature and **check the airflow at the south face of an empty pile frame** (aim for about 150 ft/min).
10. **Load** and dry as above.

## Safety

- **Heat.** An empty, closed kiln can pass 200°F: keep the door and vents open when it is empty. Put the fans where the sun cannot cook them.
- **Electricity.** Use a GFCI outlet, an outdoor-rated timer and cord, and keep the cord off the wet ground.
- **Wind and snow.** A 45° roof on a lightweight box catches wind. Anchor it to the ground and clear heavy snow off the glazing.
- **Lifting.** A load is about 700–900 lb of wet pine (est.). Build the pile in place, board by board, through the door.

## Open questions

- **Roof angle.** Checked against the builder's latitude: Virginia Tech's rule (latitude plus 10° for winter use) gives about 45°, which is what the drawings use. Nothing to change.
- **Where in the yard.** The sketch needs a south exposure with no shade from 9 to 3. If the best spot is a roof or a deck, the floor and anchoring change.
- **Fans and power.** The fans need mains power; solar power for them would raise the cost by about half to two-thirds, per VT's experience.
- **Season.** Winter loads dry far slower than the summer ones: do you need this before spring?
- **Do you have a scale and an oven for sample boards?** The method needs a 0.1 lb scale for the board and a 1 g scale for the 1″ sections.
- **Panel width and length.** The VT parts list gives 26″ × 12′ panels; I used 26″ × 10′ cut to about 105″. Check what the yard stocks.
- **Temperature limits for pine.** I found no published schedule for 2× SYP. Treat the operating limit as OSU's 120–130°F (typical, not a cap) and watch the boards.

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, derived, chosen, est.]
  generators:
    - tools/woodworking/solar_kiln_drawings.py
  notes: |
    **(stated)** = from Virginia Tech Cooperative Extension Publication 420-030 (Bond, 2026 revision) or Oklahoma State FAPC-161 (Hiziroglu). **(derived)** = worked out from stated figures. **(chosen)** = my decision. **(est.)** = no published figure: all drying times, the 10%-per-day ceiling for 2x pine (VT only says "above 10% per day are quite common" for softwoods), the garage moisture level, vent size and all prices (unchecked as of 2026-12-20). The kiln is a scale-down of VT's 750-1,000 bf design; the baffle and fan layout is my adaptation of its Figure 6, not a copy. Drawings come from `tools/woodworking/solar_kiln_drawings.py`; change a constant and re-run.
-->
