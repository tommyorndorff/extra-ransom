---
title: 'Greenhouse Research and Build Data'
sidebar:
  order: 36
---

The working notes behind the [Hydroponic Greenhouse](/docs/hydroponics/greenhouse/) plan: sources, calculations, cut list, itemized budget and detailed build steps. Start with the main page; come here to check a number, build from it or change the design.

> **How the numbers are tagged.** **(stated)** = from a linked source. **(derived)** = worked out from stated figures or the drawings. **(chosen)** = my decision. **(est.)** = a guess. **(unverified)** = seen only in a search snippet. Dimensions, fit checks, heat loss and budget come from `tools/woodworking/greenhouse_drawings.py`. **This is not an engineered design**: have the county or an engineer check the framing, above all the bracing, before you build.

## Numbers

| Item | Value | Source |
|---|---|---|
| Outside of framing | 18′ × 12′, 216 ft² | chosen |
| Inside the block | 200¾″ × 128¾″ | derived |
| Growing bay / potting bay | 134¾″ × 128¾″ (120 ft²) / 66″ × 128¾″ | derived / chosen |
| Wall plates above the floor | 7′ south, 10′-10-3/16″ north | chosen / derived |
| Roof | 4 in 12; high edge 11′-7⅜″ | chosen / derived |
| Volume | about 1,930 ft³ | derived |
| Stem wall | 8″ block, 24″ above the floor and 16″ below it | chosen |
| Footing | 16″ × 8″; bottom 24″ below the floor, 18″ below outside ground | chosen; the code minimum is 12″, check the county's figure |
| Rafters | 2×8 No. 2 southern pine, 14′, 24″ on centre, 11′-1″ clear span | allowed 13′-4″ at 20 psf snow, 11′-7″ at 30 psf ([SFPA span tables](https://www.southernpine.com/wp-content/uploads/2023/09/202_SP_MAXspans_0917L.pdf) ([archive](https://web.archive.org/web/2024/https://www.southernpine.com/wp-content/uploads/2023/09/202_SP_MAXspans_0917L.pdf)), stated) |
| North wall | 2×6 studs at 16″, 101-11/16″ long | derived; under the 10′ stud-table limit because of the block |
| Glazing | 16 mm triple-wall, 6′ sheets, about 412 ft² of openings | derived |
| Design snow and wind | 20 psf, checked at 30 for the rafters; 115 mph | est.; ask the county |

**Three findings that changed the design**

1. **2×6 rafters are too small.** At 24″ spacing they reach only 10′-7″ at 20 psf.
2. **8 mm twin-wall is too thin for 24″ rafters.** Palram allows a maximum of 16″ between clamped edges at 20 psf. Its 16 mm triple-wall is allowed 32″ at 20 psf and 28″ at 25 psf ([Palram Sunlite guide](https://www.specifiedby.com/palram/sunlite-multiwall-polycarbonate-sheet-roof-cladding/sunlite-technical-guide_c618bf0d.pdf) ([archive](https://web.archive.org/web/2024/https://www.specifiedby.com/palram/sunlite-multiwall-polycarbonate-sheet-roof-cladding/sunlite-technical-guide_c618bf0d.pdf)), stated). I found no figure for it at 30 psf, so **25 psf is the glazing's limit here** unless you add purlins. With 8 mm, add purlins every 24″.
3. **Polycarbonate doesn't brace a wall.** The plan uses a fully sheathed north wall, a 48″ sheathed panel in each end wall and steel X-braces behind the south glazing. The sizes are my judgment, and the roof plane needs bracing too. This is the part to get checked.

## Why 18 × 12

The same heat model at other sizes, with the 66″ potting bay kept the same (derived):

| Size | Growing area | Share of floor | Winter heat at 50 °F | Heat per ft² of growing area |
|---|---|---|---|---|
| 12 × 12 | 56 ft² | 39% | $273 | $4.86 |
| **18 × 12 (chosen)** | **120 ft²** | **56%** | **$367** | **$3.05** |
| 20 × 12 | 142 ft² | 59% | $399 | $2.81 |
| 24 × 12 | 185 ft² | 64% | $462 | $2.50 |
| 18 × 16 | 165 ft² | 57% | $485 | $2.93 |

- **12′ deep** is about the limit for 2×8 rafters at 30 psf, takes one 14′ roof sheet, and lets winter sun reach the foot of the north wall.
- **Length works in 6′ steps**, the sheet width. 24′ is better value per square foot, but 18′ is enough for a household (decided 2026-12-23).

## Site and orientation

- **Long glazed side to true south**, not magnetic south. Look for a spot with no shade from **9 am to 3 pm in December**, when the noon sun is only about 30° up.
- **Why east–west?** Extension advice below 40° N usually favors a north–south ridge, because crops shade each other less ([Tennessee W 935-B](https://uthort.tennessee.edu/wp-content/uploads/sites/228/2023/11/W935-B.pdf) ([archive](https://web.archive.org/web/2024/https://uthort.tennessee.edu/wp-content/uploads/sites/228/2023/11/W935-B.pdf)), [Purdue HO-346](https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-346-w.html) ([archive](https://web.archive.org/web/2024/https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-346-w.html))). That advice is for houses glazed on all sides. This one has a solid north wall, so its long glass has to face south. A [2009 modeling study](https://search.isc.ac/inventory/10/940003.htm) ([archive](https://web.archive.org/web/2024/https://search.isc.ac/inventory/10/940003.htm)) also found that east–west collects more in winter and less in summer (abstract only read).
- **Winter sun comes in through the south wall.** At a 30° noon sun it lands from 42″ behind the glass to the foot of the north wall (derived). In summer the sun is nearly overhead and comes through the roof, so the roof is what gets shaded.
- **Keep the fan end downwind**, and leave a clear strip along the south wall: roof snow slides off there and piles against the glazing.
- Leave **4′ of path** to the door and a ramp for the 6″ step up. Have water and power within a reasonable trench.
- A valley floor collects cold air. **Log temperatures at the actual site for a winter** if you can.

## Permits

Rules below are North Carolina's; I read the state documents, but the county decides.

- **Expect a building permit.** The residential code applies to accessory buildings with **any dimension over 12′** ([NC residential code markup, R101.2.1](https://www.oah.nc.gov/residential-code-final-revised-rules-combined/open) ([archive](https://web.archive.org/web/2024/https://www.oah.nc.gov/residential-code-final-revised-rules-combined/open))).
- **The $40,000 permit exemption doesn't help.** It is lost if the work adds load-bearing structure, wiring, plumbing or heating ([G.S. 160D-1110](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_160D/GS_160D-1110.html) ([archive](https://web.archive.org/web/2024/https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_160D/GS_160D-1110.html))).
- **Nor does the farm greenhouse exemption.** It needs a bona fide farm and more than 95% of the area growing plants ([G.S. 143-138](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_143/GS_143-138.html) ([archive](https://web.archive.org/web/2024/https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_143/GS_143-138.html))).
- **Ask the county for:** the design snow load, wind speed and exposure, frost depth, setbacks, how to brace a glazed wall, and where sink water and spent nutrient solution may go. I found no state rule on the last one.

## Drawings not on the main page

The section, both plans, and the south and east elevations are on the [main page](/docs/hydroponics/greenhouse/#how-it-works).

**West end (air intake)**

[![West end: two 20 inch motorized shutters low in the glazing and a 48 inch sheathed brace panel at the north corner](/static/hydroponics/greenhouse-west.svg)](/static/hydroponics/greenhouse-west.svg)

**Long-wall framing**

[![Framing of the north wall with 2×6 studs at 16 inches and three high vents, and of the south wall with 2×6 posts at 24 inches](/static/hydroponics/greenhouse-framing.svg)](/static/hydroponics/greenhouse-framing.svg)

**Eave and sill details**

[![Details of the south eave, with the rafter seat and glazing layers, and of the sill on the block stem wall with foam and flashing](/static/hydroponics/greenhouse-details.svg)](/static/hydroponics/greenhouse-details.svg)

## Heating

**Heat loss is about 260 Btu/h for each °F** between inside and outside (derived):

| Part | Btu/h·°F |
|---|---|
| Glazing, 412 ft² at U 0.41 | 169 |
| Air leaks, 1 air change an hour | 39 |
| Ground edge, insulated | 24 |
| North wall and brace panels | 14 |
| Block stem wall with 2″ foam | 10 |
| Door | 4 |

The method and the ground and leakage figures follow [Georgia B792](https://fieldreport.caes.uga.edu/publications/B792/greenhouses-heating-cooling-and-ventilation) ([archive](https://web.archive.org/web/2024/https://fieldreport.caes.uga.edu/publications/B792/greenhouses-heating-cooling-and-ventilation)); the wall values are estimates.

| Inside / outside | Heat needed |
|---|---|
| 50 °F / 17 °F (the regional 99% design temperature) | 2.5 kW |
| 50 °F / 10 °F | 3.0 kW |
| 50 °F / 0 °F | 3.8 kW |
| 60 °F / 10 °F | 3.8 kW |

- **Year one: a 5 kW, 240 V electric unit heater.** It holds 66 °F above outside: 50 °F inside at −16 °F. It draws about 21 A. Check its rating for damp locations.
- **Running cost:** about **$370 a winter at 50 °F**, $570 at 55 °F and $820 at 60 °F, at 15.4¢/kWh (derived from local degree days). Sunny days will cut that; wind and open doors will raise it.
- **Later: a 12,000 Btu cold-climate mini-split** would cut the bill to roughly $90–160 at 50 °F. One [Mitsubishi model](https://images.greenbuildingadvisor.com/app/uploads/2023/01/23140547/38291_1674500747_Mitsubishi_-_Submittal_-_MSZ-FS12NA_-_MUZ-FS12NA.pdf) ([archive](https://web.archive.org/web/2024/https://images.greenbuildingadvisor.com/app/uploads/2023/01/23140547/38291_1674500747_Mitsubishi_-_Submittal_-_MSZ-FS12NA_-_MUZ-FS12NA.pdf)) is rated for 14,690 Btu/h at 5 °F, against 11,700 needed. Humidity is the catch: [one maker](https://eg4electronics.com/wp-content/uploads/2025/06/EG4-Mini-Splits-Environmental-Considerations.pdf) ([archive](https://web.archive.org/web/2024/https://eg4electronics.com/wp-content/uploads/2025/06/EG4-Mini-Splits-Environmental-Considerations.pdf)) warns against damp rooms. Keep the electric heater as backup.
- **Propane isn't cheaper.** At December 2026 North Carolina prices, a vented heater costs about $51 per million Btu, against $45 for plain electric heat (derived). It earns its place only as outage backup.
- **Never use an unvented propane heater.** Lettuce and tomatoes are damaged by ethylene at 0.01–0.05 parts per million ([NC State archive](https://hortscans.ces.ncsu.edu/uploads/e/t/ethylene_51e424026a36b.pdf) ([archive](https://web.archive.org/web/2024/https://hortscans.ces.ncsu.edu/uploads/e/t/ethylene_51e424026a36b.pdf))), and people by carbon monoxide.
- **8 mm glazing** would raise heat loss to 330 Btu/h·°F, about $100 more a winter at 50 °F.
- **Skip the water barrels.** A 55-gallon drum swinging 20 °F stores about half an hour of the heater's output (derived).
- **A night curtain** can save 20–50% ([UMass](https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/energy-practical-ideas-to-cut-your-greenhouse-energy-bill-in-half) ([archive](https://web.archive.org/web/2024/https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/energy-practical-ideas-to-cut-your-greenhouse-energy-bill-in-half))). Expect the low end here, since the north wall is already insulated. Leave room for one.

## Cooling and air

Summer is harder than winter in this building.

| Need | Design |
|---|---|
| Summer exhaust: 8–10 cfm per ft² of floor, corrected for elevation = about **1,900–2,400 cfm** | 16″ fan rated 2,950 cfm, high in the east wall. The rating is probably free-air, so check the maker's figure at 0.10″ static pressure |
| Intake: about 3.3 ft² | Two 20″ motorized shutters (5.6 ft² gross), low in the west wall, wired to open with the fan |
| Insect screen for whitefly and aphids: about 9 ft² | A box frame inside the shutters. Skip thrips mesh at first; it needs about 22 ft² |
| Winter humidity: 2–3 air changes an **hour** | Short fan bursts on a humidistat or timer |
| Air movement: about 430 cfm | One 14″ circulation fan, running whenever the exhaust fan is off |
| Fan failure and mild days | Three north-wall vents on wax openers, 15.5 ft² |

Sources: [UMass natural ventilation](https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/natural-ventilation-in-greenhouses) ([archive](https://web.archive.org/web/2024/https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/natural-ventilation-in-greenhouses)), [Arizona ventilation and screening](https://ceac.arizona.edu/sites/default/files/ventilation_and_screening_of_ghs.pdf) ([archive](https://web.archive.org/web/2024/https://ceac.arizona.edu/sites/default/files/ventilation_and_screening_of_ghs.pdf)) and [Florida AE030](https://ask.ifas.ufl.edu/publication/AE030) ([archive](https://web.archive.org/web/2024/https://ask.ifas.ufl.edu/publication/AE030)).

- **The vents are a safety net, not the cooling system.** They are 7% of the floor area. Cooling without a fan takes 15–20% low *and* the same high ([ASABE standard](https://ceac.arizona.edu/sites/default/files/ASAE%20-.pdf) ([archive](https://web.archive.org/web/2024/https://ceac.arizona.edu/sites/default/files/ASAE%20-.pdf))).
- **Air runs from crops to soil, then out.** That is why the potting bay is at the fan end.
- **Shade:** 30–50% cloth outside, over the roof, from late May to mid-September.
- **What to expect:** on an 86 °F day the fan alone leaves it at about 94–98 °F inside. An evaporative pad could bring that to about 78–86 °F (derived), because the air here is less humid in the afternoon than people expect. Leave the west wall free for one, but don't buy it in year one.

## Light

| Month | Outdoor light, mol/m²/day | Indoors at 50% |
|---|---|---|
| November | 21 | 11 |
| **December** | **16** | **8** |
| January | 19 | 9 |
| February | 24 | 12 |
| March | 31 | 16 |
| June | 47 | 23 |

Outdoor figures are converted from [NASA POWER](https://power.larc.nasa.gov/) ([archive](https://web.archive.org/web/2024/https://power.larc.nasa.gov/)) averages for the region. The 50% covers glazing, framing and shade from the crop; measure yours.

- **Lettuce grows best at 12–17** and gets by, slowly, at 6.5–9.7 ([Kentucky CCD-CP-63](https://ccd.uky.edu/sites/default/files/2026-02/ccd-cp-63_hydrolettuce-updated_accessible.pdf) ([archive](https://web.archive.org/web/2024/https://ccd.uky.edu/sites/default/files/2026-02/ccd-cp-63_hydrolettuce-updated_accessible.pdf))). Without lights, winter heads take about twice as long.
- **About 200 W of LED bars** over the channels for 16 hours brings December up to about 14 (derived, assuming 70% of the light lands on the crop). That costs about **50¢ a day**.
- **Paint the north wall flat white.** It is the only light the back of the plants gets.

## Two growing layouts

| | Rows | Towers |
|---|---|---|
| Equipment | 5 channels × 10′; 6 Dutch buckets | 6 towers, 2 rows of 3 |
| Plants | **75 lettuce + 12 tomatoes** | **about 168**, at 28 per tower; count your own tower's sites |
| Light | Even | Poor at the bottom and on the north side |
| Working height | Waist | Floor to 6′ |
| Tanks | 2, because lettuce and tomatoes need different strengths | 6, one in each tower |
| If a pump stops | All the lettuce is at risk, fast | One tower is at risk |
| Tall summer crops | Yes, on a trellis | Awkward |

**Why rows first.** In a [controlled comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC5001193/) ([archive](https://web.archive.org/web/2024/https://pmc.ncbi.nlm.nih.gov/articles/PMC5001193/)), the bottom of a lettuce column got 27% of the light at the top and yielded 43% less. The well-known "13.8 times the yield" from the same paper counts only the column's own footprint, not the space between columns. The same sun falls on this floor either way. Towers hold more plants, but each one gets less light.

**The test:** stand the existing tower at the west end of the bucket row, in place of the last bucket or two. Weigh what comes off its top, middle and bottom. If it does well, swap the lettuce table for towers in year two.

### Rows

Channel and bucket figures are from [Alabama ANR-2903](https://www.aces.edu/wp-content/uploads/2022/08/ANR-2903_GreenhouseLettuceProduction_072822L-G.pdf) ([archive](https://web.archive.org/web/2024/https://www.aces.edu/wp-content/uploads/2022/08/ANR-2903_GreenhouseLettuceProduction_072822L-G.pdf)), [Alabama ANR-2955](https://www.aces.edu/wp-content/uploads/2023/02/ANR-2955_GreenhouseTomatoProduction_022223L-G.pdf) ([archive](https://web.archive.org/web/2024/https://www.aces.edu/wp-content/uploads/2023/02/ANR-2955_GreenhouseTomatoProduction_022223L-G.pdf)) and [Virginia Tech SPES-463](https://pubs.ext.vt.edu/SPES/spes-463/spes-463.html) ([archive](https://web.archive.org/web/2024/https://pubs.ext.vt.edu/SPES/spes-463/spes-463.html)).

- **South to north:** 10″ gap, 40″ channel table, 36″ aisle, 24″ bucket row, 18¾″ gap. Short crops go south and tall ones north.
- **Channels (NFT, a thin film of moving water):** 10′ long, 8″ apart, holes every 8″, falling 2⅜″ toward the tank. Put a valve on each. Sources disagree on flow, from 3 to 30 gallons an hour per channel; start around 10.
- **Reach:** 40″ is deep from one side. Put the table on locking casters, or lift the back channels out to harvest.
- **Buckets:** about 3 gallons, perlite, 2 tomatoes each, two ½-gallon-an-hour emitters. One cucumber per bucket.
- **Trellis:** a wire at 7′ that can hold **20 lb per foot**. Give it its own frame; don't hang it from the rafters.
- **Tanks:** one of 40–50 gallons for each system, opaque, lidded and no taller than 24″ so the channels drain into them. Lettuce runs at EC 1.2–1.8, tomatoes at about 2.0–3.5.

### Towers

- **42″ apart in the row, 54″ between rows, staggered**, leaving a 24″ working gap and a 35¾″ aisle along the north wall. I found no published center-to-center spacing; [Tower Farms](https://www.towerfarms.com/pages/faq) ([archive](https://web.archive.org/web/2024/https://www.towerfarms.com/pages/faq)) allows about 20 ft² each including aisles, which also gives six here.
- **Turn them.** Put each on a turntable or casters, with slack in the cord. I found no measurement of how much turning helps.
- Slow or shade-tolerant plants go at the bottom, fast lettuce at the top.

**What swaps and what doesn't:** water, power, floor and drain serve both layouts. The table, tanks and trellis belong to rows only.

## Potting and seed-starting bay

- **Door:** 36″, in the east wall, in line with the aisle, so a wheelbarrow runs straight through.
- **Seed bench (south side):** 64″ × 24″, 36″ high. **Five 1020 trays** sit in the sun on top. A **lit shelf** below holds four more, with a heat mat for tomatoes and peppers. Lettuce wants about 68 °F, so keep it off the mat.
- **How many seeds:** 13–23 plugs a week keep 75 channel sites full, more in bright months (derived). One flat is plenty. See [Seed Starting](/docs/hydroponics/seed-starting/).
- **Potting bench (north side):** 39″ × 24″, 36″ high, with a wipe-clean top and a back lip. Beside it, a 25″ sink for hand washing and mixing nutrients.
- **Keep soil away from the hydroponics.** Fungus gnats and potting soil can carry *Pythium* root rot ([Virginia Tech SPES-834](https://www.pubs.ext.vt.edu/SPES/spes-834-pythium-root-rot-in-hydroponic-lettuce-identification-prevention-and-management.html) ([archive](https://web.archive.org/web/2024/https://www.pubs.ext.vt.edu/SPES/spes-834-pythium-root-rot-in-hydroponic-lettuce-identification-prevention-and-management.html))). Hang a curtain between the bays, stopping short of the roof so the fan can pull. Keep soil in lidded bins, start hydroponic seedlings in rockwool, and do the soil work last. The strict option is to pot up outdoors.
- Keep new plants out of the growing bay for a few weeks, or start everything from seed.

## Water and power

**Water**
- About **14 gallons a day in July** for the row layout (derived); far less in winter.
- Bring it from a **frost-free hydrant**. Fill the tanks by hand, with the hose **above the rim, never in the water**. A float valve keeps the hose under constant pressure, which a simple hose-bib vacuum breaker isn't made for; ask the inspector first.
- Keep the solution at **66–70 °F**, with an alarm at 72 °F. Warm roots don't replace warm air: in a [Purdue trial](https://www.purdue.edu/hla/sites/cea/article/growing-hydroponic-lettuce-using-heated-nutrient-solution-under-cooler-air-temperature/) ([archive](https://web.archive.org/web/2024/https://www.purdue.edu/hla/sites/cea/article/growing-hydroponic-lettuce-using-heated-nutrient-solution-under-cooler-air-temperature/)), lettuce was much smaller at 60/55 °F air even with the solution heated.
- Spread spent solution on garden beds, away from streams, ditches and wells ([Minnesota Extension](https://extension.umn.edu/planting-and-growing-guides/hydroponics) ([archive](https://web.archive.org/web/2024/https://extension.umn.edu/planting-and-growing-guides/hydroponics)) also says the garden, not the drain). Don't send it to a septic system without asking.

**Power** (electrician and permit)
- A feeder to an outdoor subpanel, sized by the electrician; 60 A is the working guess.
- GFCI protection throughout. **Put the pumps, the heater and the fan on separate devices**, so one trip can't take out all three.
- Outlets 4′ up and never above a tank, with drip loops on every cord.

**When something fails.** This matters more than any gadget:
- An **alarm that works without house power or Wi-Fi**, for air under 45 °F, air over 95 °F, and loss of power.
- A **battery backup on the lettuce pump** and a spare pump on the shelf. Sources say channel lettuce wilts "immediately"; none gave a time.
- A way to heat in a winter outage: a generator inlet or a vented, non-electric propane heater.
- The wax-opened north vents, which need no power.

## Cut list

| Part | Qty | Size | Notes |
|---|---|---|---|
| Rafters | 10 | 2×8 × 168″ | treated or painted; 5½″ level seat at the south plate |
| Sills | about 60′ | 2×6, treated (UC4A) | on sill seal, ½″ anchor bolts |
| South posts | 10 | 2×6 × 55½″, treated | one under each rafter |
| South top plates | 2 | 2×6 × 18′, spliced | stagger the splices |
| North studs | 15 positions | 2×6 × 101-11/16″ | 16″ on centre; shorter under the vents |
| North vent framing | 3 sets | 2×6 | doubled studs each side, doubled header |
| North top plates | 2 | 2×6 × 18′, spliced | |
| End-wall studs | 5 per end, less the one at the door | 2×6: 61-11/16″, 69-11/16″, 77-11/16″, 85-11/16″, 93-11/16″ | at 24″, 48″, 72″, 96″ and 120″ from the south; long-point lengths need a check on site |
| End-wall sloped plates | 2 per end | 2×6 × about 12′ | |
| Door opening | 1 | 38″ × 82½″ | doubled header, treated jambs through the block |
| Roof sheets | 3 | 72″ × 168″ | flutes down the slope |
| South sheets | 3 | 72″ × about 60″ | flutes vertical |
| End sheets | from 144 ft² | cut to the slope | flutes vertical |
| Sheathing | 9 | ½″ CDX, 4×8 | north wall and both brace panels |

## Budget

Checked 2026-12-23. **✓** = read on a seller's page (some are a regional yard's prices). **†** = search snippet or generic cost guide. **est.** = my guess. Before tax and delivery, except where listed.

| Item | Qty | Each | Cost |
|---|---|---|---|
| **Foundation and floor** | | | **$3,056** |
| Ready-mix, footing and slab, two short loads | 3.5 | $180.00 | $630 † |
| Short-load fees | 2 | $150.00 | $300 † |
| 8″ block | 219 | $3.00 | $657 est. |
| Mortar, core grout, #4 rebar, mesh | 1 | $350.00 | $350 est. |
| 2″ XPS, 4×8, outside the block | 7 | $52.06 | $364 ✓ |
| Foam cover: cement board or stucco, flashing | 1 | $250.00 | $250 est. |
| #57 gravel, tons delivered | 5 | $65.00 | $325 † |
| Weed mat, floor drain, pipe | 1 | $180.00 | $180 est. |
| **Frame** | | | **$3,524** |
| 2×8×14 treated rafters | 10 | $20.29 | $203 ✓ |
| 2×6×12 treated: sills, south and end wall plates | 14 | $14.29 | $200 ✓ |
| 2×6×10 treated: south posts and end studs | 15 | $12.29 | $184 ✓ |
| 2×6×12 untreated: north studs, plates, headers, blocking | 34 | $14.29 | $486 ✓ |
| ½″ CDX, 4×8 | 9 | $27.49 | $247 ✓ |
| White wall panel, 4×8 | 8 | $52.99 | $424 ✓ |
| R-23 mineral wool, bags of 39.8 ft² | 6 | $90.99 | $546 ✓ |
| Housewrap, poly, sill seal, tape | 1 | $220.00 | $220 est. |
| Siding panel, 4×8 | 9 | $45.99 | $414 ✓ |
| Ties, anchor bolts, steel X-braces, stainless screws | 1 | $400.00 | $400 est. |
| Paint and trim | 1 | $200.00 | $200 est. |
| **Glazing and door** | | | **$3,550** |
| 16 mm triple-wall in 6′ widths, ft² | 486 | $3.75 | $1,822 ✓ |
| Crating and freight (get a quote) | 1 | $500.00 | $500 est. |
| H and U profiles, tapes, EPDM, screws | 1 | $550.00 | $550 est. |
| 36″ half-lite steel door | 1 | $407.99 | $408 ✓ |
| North vents: 3 homemade sashes with wax openers | 3 | $90.00 | $270 est. |
| **Climate** | | | **$1,901** |
| 16″ fan, 20″ motorized shutter, thermostat | 1 | $525.00 | $525 ✓ |
| Second 20″ motorized shutter | 1 | $225.00 | $225 ✓ |
| 5 kW 240 V unit heater | 1 | $620.00 | $620 ✓ |
| 14″ circulation fan | 1 | $129.00 | $129 ✓ |
| Shade cloth, 14′×20′ | 1 | $102.35 | $102 † |
| Insect screen box, sensors, power and temperature alarm | 1 | $300.00 | $300 est. |
| **Power and water** | | | **$3,658** |
| 12-space outdoor panel with breakers | 1 | $158.46 | $158 ✓ |
| Feeder, conduit, GFCI devices, boxes (100′ run) | 1 | $1,100.00 | $1,100 est. |
| Electrician | 1 | $1,500.00 | $1,500 est. |
| Frost-free hydrant, trench, pipe | 1 | $500.00 | $500 est. |
| Permits | 1 | $400.00 | $400 est. |
| **Growing: rows** | | | **$2,479** |
| 5 NFT channels, 75 sites | 75 | $16.00 | $1,200 † |
| Dutch buckets | 6 | $13.20 | $79 † |
| Table, bucket stand, trellis frame | 1 | $250.00 | $250 est. |
| 2 tanks, 2 pumps, a spare pump, tubing, emitters | 1 | $650.00 | $650 est. |
| LED bars over the channels, about 200 W | 1 | $300.00 | $300 est. |
| **Potting and seed bay** | | | **$662** |
| Utility sink | 1 | $54.99 | $55 ✓ |
| Benches, faucet, partition curtain | 1 | $350.00 | $350 est. |
| 4′ shelf light | 1 | $199.90 | $200 † |
| Heat mat and thermostat | 1 | $56.99 | $57 † |
| **Total** | | | **$18,832** |
| With 15% contingency | | | **$21,657** |

- **The estimates total $8,927, 47% of the budget.** Glazing freight, block, electrical and the hydrant are the ones to get quotes for first. No seller published a freight price. The sheet price is from [Cloudtops](https://cloudtops.com/product/triple-wall-polycarbonate-sheet-16mm-5-8/) ([archive](https://web.archive.org/web/2024/https://cloudtops.com/product/triple-wall-polycarbonate-sheet-16mm-5-8/)), which lists 6′ widths.
- **Labor isn't included**, apart from the electrician.
- **Where to save:** leaving out the growing gear, lights and seed bay takes off about $3,100. 8 mm glazing saves roughly $700–1,000 on sheets, but adds purlins and heating cost.

### Or buy a kit?

| Kit | Size | Glazing | Price | Stated snow / wind |
|---|---|---|---|---|
| [Home Hobby Cypress package](https://gothicarchgreenhouses.com/12-x-20-home-hobby-cypress-wooden-greenhouse-package) ([archive](https://web.archive.org/web/2024/https://gothicarchgreenhouses.com/12-x-20-home-hobby-cypress-wooden-greenhouse-package)) | 12′ × 20′ | 8 mm | $10,097 ✓, with fan, shutters and heaters | not stated |
| [Sun Garden](https://www.gothicarchgreenhouses.com/sun-garden-greenhouse) ([archive](https://web.archive.org/web/2024/https://www.gothicarchgreenhouses.com/sun-garden-greenhouse)) | 12′-4″ × 16′-6″ | 6 mm | $14,290 ✓ | 32 psf / 85 mph |
| [Grandio Summit](https://homesteadsupplier.com/products/grandio-summit-12x20-greenhouse) ([archive](https://web.archive.org/web/2024/https://homesteadsupplier.com/products/grandio-summit-12x20-greenhouse)) | 12′ × 20′ | 10 mm | $6,499 † | 25 psf / 76 mph |

None of the kit pages I checked mention a foundation, floor or power. This plan's foundation, frame, glazing and door come to about $10,100, so building **doesn't save much money**. What you get is the insulated north wall, thicker glazing and a layout that fits. If time matters more, the Grandio on this same foundation is the reasonable alternative, provided the county accepts its wind rating.

## Build steps in detail

1. **Permit and site.** Take the drawings to the county. Mark true south, check December shade, and call 811 before digging.
2. **Trenches.** Dig for the footing, water line and electrical conduit in one go.
3. **Footing and stem wall.** Pour the 16″ × 8″ footing with rebar. Lay five courses of block, leaving the door gap, and grout the anchor bolts into the cores. **Check the diagonals to ¼″**; long rigid sheets don't forgive a crooked frame.
4. **Foam and backfill.** Fix 2″ foam to the outside of the block, cover the exposed part, flash the top and backfill.
5. **Floor.** Compact the gravel, set the drain, then pour the potting bay and aisle with a fall of ⅛–¼″ per foot to the drain. Lay weed mat over the gravel.
6. **Walls.** Frame and raise the north wall, then the south, then the ends. Sheathe the north wall and brace panels and fit the steel X-braces **before** the rafters go on.
7. **Rafters.** Cut one, test it at both ends, then use it as the pattern. Put a metal tie at each end of every rafter; I suggest a rating of 400 lb or more.
8. **Paint.** Finish all painting and let it cure before glazing. Paint can attack polycarbonate.
9. **Glaze.** Tape the flutes, solid at the top and vented at the bottom. Lay EPDM tape on the wood, then the sheets, **UV side out**. Join them with H-profile over the rafters at 6′ and 12′. Drill the holes oversize as the maker says: a 14′ sheet moves about ⅝″ over 100 °F.
10. **North wall.** Outside: housewrap and siding. Inside: mineral wool, then a sealed 6-mil vapor barrier, then the white panel. Seal every edge; this wall lives in wet air.
11. **Openings.** Hang the door, fan, shutters, screen box and north vents.
12. **Power, water, heat.** Get the inspections done.
13. **Run it empty for two weeks.** Log temperatures, trip the alarms on purpose, and pull the plug once to see what happens.
14. **Benches and channels.** Leak-test with plain water before the first nutrients.

**Fasteners:** stainless screws in the wet areas, and hot-dip galvanized (G185) or stainless connectors. Don't mix stainless fasteners with galvanized connectors.

## Not found, and what would change the plan

- **No figure found for:** 16 mm triple-wall at 30 psf on 24″ supports; center-to-center tower spacing; light lost on a tower's north side; how much turning a tower helps; how fast channel lettuce wilts; a maker's outside size for the buckets; glazing freight; a state rule on spent nutrient solution; any maker's statement on treated wood touching polycarbonate (hence the EPDM tape).
- **Sources disagree on:** channel flow (3 to 30 gallons an hour), the top solution temperature (72 °F from Virginia Tech, 77 °F from Cornell), and gravel floors (cheap and well drained, but hard to disinfect).
- **A higher snow load** than 25 psf means purlins or a heavier sheet. **A higher wind load** changes the ties, braces and anchors.
- **Plants per tower** is 28, from [Oklahoma State](https://pods.okstate.edu/fact-sheets/HLA-6724pod2021.pdf) ([archive](https://web.archive.org/web/2024/https://pods.okstate.edu/fact-sheets/HLA-6724pod2021.pdf))'s tower. Count the sites on the real one.
- **Greens only?** A second channel table can replace the buckets.
- **Fuel prices** (15.4¢/kWh, $3.74 a gallon for propane) are federal figures read through republishers. Recheck them before choosing a heater.

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, derived, chosen, est., unverified]
  generators:
    - tools/woodworking/greenhouse_drawings.py
  checked: 2026-12-23
  notes: |
    Designed, not built, not engineered. Rafter spans, sheet spans and code sections were read in the linked documents. Bracing, tie ratings, wall U-values, footing depth, snow and wind loads are judgment and must be confirmed locally. Climate figures are regional airport normals and NASA POWER averages, not site data. Fuel prices are EIA figures read through republishers. Budget rows live in budget() in the script; keep the page's table equal to its output.
-->
