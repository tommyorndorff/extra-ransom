---
title: Western NC Birdhouses
---

A **proposed** pair of gift birdhouses for the mountains around **Brevard, NC (28712)**: a **bluebird house** and a smaller **chickadee and titmouse house**. They are one design at two sizes. Each is a square-plan box with a gabled front, an 8:12 roof with a mitered ridge, a floor set up out of the wet, vent slots under the eaves, and a **side door** that swings out on two pivots and shuts with a quarter-turn latch. The boxes, floors and roofs are cut from 4/4 stock. The parts that decide who moves in, and the parts that wear, are **3D printed**: the entrance portals, the latch and the pivot caps.

## Drawings

Click any drawing to open it full size. **Bluebird house:**

**Front elevation**

[![Bluebird house front elevation: a 6½-inch gable panel with a printed entrance portal, pivot caps and floor bungs under an 8:12 roof 10 inches across](/static/woodworking/birdhouse-bluebird-front.svg)](/static/woodworking/birdhouse-bluebird-front.svg)

**Door-side elevation**

[![Bluebird house side elevation: the door between the two panel edges, the printed latch shown closed, the roof overhanging the door top and the vent slot](/static/woodworking/birdhouse-bluebird-side.svg)](/static/woodworking/birdhouse-bluebird-side.svg)

**Cross-section, with the door opened**

[![Bluebird house cross-section: fixed wall, door, floor, vent slots and the mitered ridge, with the door opened 71 degrees before it meets the roof edge](/static/woodworking/birdhouse-bluebird-section.svg)](/static/woodworking/birdhouse-bluebird-section.svg)

**Centre section**

[![Bluebird house centre section: the entrance portal through the front panel, four climbing kerfs, the floor and the roof ridge](/static/woodworking/birdhouse-bluebird-long.svg)](/static/woodworking/birdhouse-bluebird-long.svg)

**Flat patterns**

[![Bluebird house flat patterns: gable panel with hole and Domino slots, fixed wall, door, clipped-corner floor and roof board](/static/woodworking/birdhouse-bluebird-parts.svg)](/static/woodworking/birdhouse-bluebird-parts.svg)

**Printed parts, in section**

[![Printed parts in section: flush and tunnel entrance portals, the turn latch and the pivot and fixed caps](/static/woodworking/birdhouse-details.svg)](/static/woodworking/birdhouse-details.svg)

**Chickadee and titmouse house.** The same set at the smaller size: [front](/static/woodworking/birdhouse-small-front.svg), [door side](/static/woodworking/birdhouse-small-side.svg), [cross-section](/static/woodworking/birdhouse-small-section.svg), [centre section](/static/woodworking/birdhouse-small-long.svg) and [flat patterns](/static/woodworking/birdhouse-small-parts.svg).

[![Chickadee and titmouse house front elevation: a 5½-inch gable panel with a smaller printed portal under an 8:12 roof 9 inches across](/static/woodworking/birdhouse-small-front.svg)](/static/woodworking/birdhouse-small-front.svg)

The drawings come from `tools/woodworking/birdhouse_drawings.py`. It asserts the geometry that has to close (the portal clears the roof, the hole is high enough above the floor, the door opens at least 60°, the latch overlaps the door) and prints the numbers on this page. The STLs come from [`generate_birdhouse_stls.py`](/static/woodworking-3d/generate_birdhouse_stls.py); keep the two in step.

## What 28712 asks of a birdhouse

28712 is Brevard, in Transylvania County, on the Blue Ridge side of the mountains at about **2,200 ft** (est.). That shapes the design in a few ways.

- **It is wet.** Brevard is known for waterfalls and gets roughly **70 inches of precipitation a year** (est.). So: a floor that sits **¼″ up inside the walls** and has its corners clipped to drain; a **1¾″ roof overhang** all round; the roof has **no gap at the ridge**; wood that resists rot; and **stainless fasteners**, because oak's tannins corrode plain steel.
- **Who can move in.** Species that use a box here include the **Eastern bluebird**, **Carolina chickadee**, **tufted titmouse**, **Carolina wren**, **white-breasted nuthatch** and **house wren** (est., from regional range maps). The entrance diameter picks the tenant, so the portal is the part that matters most, and it is a part you print.
- **Timing.** The NC Bluebird Society suggests putting boxes up in **February** (the nesting schedule varies with the weather). Bluebirds start in **March and April** and can raise up to three broods. A box given at Christmas has two months to be hung before the first pair looks.
- **Bears and squirrels.** Black bears are common around Brevard (est.), and the town is known for its **white squirrels**. No box is bear-proof. The *Mounting* section covers a baffle and a lock screw; squirrels will chew wood and plastic alike.
- **Facing.** Face the entrance **east or southeast**, away from the cold north-west winter wind and the afternoon sun (chosen; NestWatch gives general placement guidance).

## Two houses

| | **Bluebird house** | **Chickadee and titmouse house** |
|---|---|---|
| Who uses it | Eastern bluebird | Carolina chickadee (1⅛″), tufted titmouse (1¼″) |
| Entrance | **1½″** round (stated, NestWatch) | **1⅛″** for chickadees, **1¼″** for titmice (stated, NestWatch); both portals are printed |
| Clear floor | **5″ × 5″** (chosen; sources range from 4″ × 4″ to 5½″ × 5½″) | **4″ × 4″** (stated) |
| Floor to hole centre | **6¾″** (chosen), so **6″** to the hole's lower edge | **6¼″** (chosen), so **5 11/16″** (1⅛″ hole) or **5⅝″** (1¼″ hole) to the lower edge |
| Floor to the eave line | **8″** | **7½″** |
| Outside | **6½″** square plan | **5½″** square plan |
| Roof | **10″** across, 8:12 | **9″** across, 8:12 |
| Height, floor to the inside peak | **10 3/16″** | **9 5/16″** |
| Overall height to the ridge | **12 1/16″** (1.86 × the width) | **11¼″** (2.04 × the width) |
| Mount | 4 to 6 ft, open ground (chosen) | 5 to 15 ft in or at the edge of woods (stated, NestWatch) |

The small house is taller for its width, which is how chickadee boxes are usually proportioned. Sources give a depth of 8 to 10 inches for it, so the interior is near the bottom of that range.

## Design in one paragraph

A **square plan** (6½″ or 5½″ outside) built from four walls of ¾″ stock around a floor. The **front and back panels** are full width with a gabled top; the **side walls** fit between them, so every board's long grain runs up and down the box and the roof sheds water over the edge grain of the gables. One side wall is **fixed** (glued and Domino'd between the panels). The other is the **door**. The roof is **two boards on an 8:12 pitch** (33.7°), mitered at the ridge and screwed down through the edges of the gable panels. The wall tops stop **⅜″ short of the roof's underside**, which leaves a **vent slot** the full width of each side, hidden under the eave. Everything is plain, square and fastened with stainless steel, and nothing about the box needs a lathe.

**Proportions.** The look comes from a few ratios, all derived from the width.

- **The roof is as wide as the box, nearly.** A roof board is **6.51″** wide on the bluebird house, against a 6.5″ body. That follows from the overhang, the pitch and the thickness; it is a coincidence worth keeping, because it lets you rip the roof boards and the panels from the same width of board.
- **The overhang is just over a quarter of the width.** 1¾″ on a 6½″ body gives a roof 10″ across, which is **1.54 times the body**. That shadows the door and the portal without making the box look like a hat.
- **The pitch is 8:12.** At 10:12 the box looked like a witch's hat and rose to twice its width. At 8:12 the gable is **11 3/16″** against 6½″ wide, 1.72:1, and the ridge is 1.86:1.
- **The portal is centred on the gable.** A **2¾″** flange around a 1½″ hole leaves a ring about as wide as the hole's radius. The hole sits **7¾″** up the panel, about **70%** of its height, and the flange's top edge is level with the eave line (9 1/8″ against 9″), so the ring reads as part of the gable.
- **Small details repeat.** The **⅜″ vent slot**, the **¼″ floor recess** and the **1/16″ door gaps** are all small and all the same on both sizes, so the shadow lines look deliberate.

### Why a side door and printed caps

- **The front stays whole.** The entrance panel is the face of the gift, and nothing is cut out of it but the hole.
- **The pivot is at the top**, so the bottom of the door swings out and the top rises only a fraction of an inch; the roof edge stops it at **71°** on the bluebird house and **69°** on the small one (derived, from the drawing script; the red dashed outline on the cross-section). That is wide enough to clean from either side.
- **The caps are the whole hardware story.** A printed **pivot cap** sits over each pivot screw and holds the door **1/16″** off each panel; a matching **fixed cap** over the screw into the fixed wall makes the face symmetrical. Four matching round caps and one latch make the plain face look deliberate.
- **The latch is a quarter-turn arm** on the panel edge. Closed, it lies across the door face; opened, it points up the edge and clears it.

### What the bird gets

- **No perch.** A perch only helps predators and house sparrows.
- **Four saw kerfs** on the inside of the front panel, below the hole, so fledglings can climb out.
- **A clear floor** with corners clipped **⅝″** for drainage, which also leaves the 1/16″ gap around the rest of it.
- **A wall that is ¾″ thick**, which is thick enough for insulation and for a screw to bite.
- **Bare wood inside** and around the hole: no paint, stain or oil where a bird can touch it.

## Wood and fasteners

| Choice | Notes |
|---|---|
| **White oak, heartwood** (recommended) | Rot-resistant, local, takes a Domino well and is one of your usual species. Quartersawn faces show ray fleck on the front. Heavy: about 8 lb per bluebird house (est.). Needs **stainless** fasteners. |
| **Eastern red cedar** | Native, rot-resistant and easy to mill; widely used for nest boxes, about 5½ lb per bluebird house (est.). Soft, so the printed portal does more work. Knots are common, so choose clear boards for the panels. |
| Cherry, walnut | **Not for outdoors.** Cherry rots in a few years and walnut is too costly to leave in the weather. |
| Pressure-treated, plywood, painted wood | **No.** Chemicals and glue near the nest. |

**Fasteners and glue (per house).** All screws are **stainless**.

| Item | Qty | Use |
|---|---|---|
| #8 × 1½″ pan-head | 4 | Pivot (2) and fixed (2) screws, through the printed caps |
| #8 × 1¼″ pan-head | 5 | Floor (4, through the panels) and the latch pivot (1) |
| #8 × 1½″ flat-head | 8 | Roof, through the roof into the gable edges; bunged |
| #4 × ⅝″ pan-head | 4 | Flush portal |
| #6 × ½″ pan-head | 1 | Optional latch lock screw |
| Festool Domino 4 × 20 | 4 | Fixed wall to the panels (a 5 × 30 would leave only 0.16″ of the ¾″ panel) |
| ⅜″ bungs (face grain) | 12 | Over the floor and roof screws; cut with a plug cutter from the same board |
| Titebond III | 1 bottle | All glue joints |
| Epoxy, 5 to 30 minute | small | Tunnel portal only |

## Cut list

All ¾″ stock (4/4 surfaced). Sizes are finished; allow ¼″ extra on the panel and roof lengths for cutting.

| Part | Qty | **Bluebird** (T × W × L) | **Small** (T × W × L) | Notes |
|---|---|---|---|---|
| Front and back panels | 2 | ¾″ × 6½″ × 11 3/16″ | ¾″ × 5½″ × 10 5/16″ | Pentagon: eave edge **9″** (**8½″** small), 33.7° gable. Grain runs up |
| Fixed wall | 1 | ¾″ × 5″ × 8⅝″ | ¾″ × 4″ × 8⅛″ | Grain runs up; 2 Domino slots in each end |
| Door | 1 | ¾″ × 4⅞″ × 8⅝″ | ¾″ × 3⅞″ × 8⅛″ | Same height as the fixed wall; 1/16″ narrower each end |
| Floor | 1 | ¾″ × 4⅞″ × 4⅞″ | ¾″ × 3⅞″ × 3⅞″ | Grain left to right; **corners clipped ⅝″** |
| Roof boards | 2 | ¾″ × 6.51″ × 10″ | ¾″ × 5.91″ × 9″ | Ridge edge bevelled **33.7°**; the roof is 1¾″ proud of the box on all sides |

**Board feet:** the bluebird house is about **2.7 bd ft** net on a 4/4 basis, the small house about **2.1 bd ft** (derived). Buy about **1.5 times** that for waste and for grain matching: **4 bd ft** and **3 bd ft**. The boards need to be **7″ wide** for the panels and roof. One pair of houses takes about **7 bd ft** of white oak.

## Build order

1. **Print the caps, latch and portals first** (see *3D-printed parts*). Print one portal and test it in an offcut before you cut real wood; that settles `FIT` for your printer.
2. **Mill the stock** to ¾″. Cut the panels, wall, door, floor and roof boards to size. Keep the panel blanks a quarter inch long.
3. **Mark every part** with the same cabinetmaker's triangle and number its inside face. Match the grain so the front panel and roof have the best face out.
4. **Panels, while they are square:**
   - **Domino** the fixed-wall side (4 × 20, 2 per panel) at **2¾″** and **6⅝″** up (**6⅛″** small), centred **⅜″** in from the left edge. Cut the matching slots in the fixed wall's ends.
   - Drill the **entrance** on the front panel with a Forstner bit: **1⅞″** for a 1½″ entrance, **1½″** for 1⅛″ or **1⅝″** for 1¼″. The bit is the entrance plus ⅜″. Back the panel with scrap to avoid blowout.
   - Drill the **⅜″ pivot and fixed-cap holes** through both panels, **⅜″** in from each side edge and **8¼″** up from the bottom (**7¾″** small), and mark the **floor screw** holes **1¼″** either side of the centre line (**1″** small) and **⅝″** up.
   - Cut the **four kerfs** on the inside face of the front panel, ⅛″ wide and ⅛″ deep, starting **1.9″** up from the bottom and **½″** apart. Stop them **½″ short of each edge** with a router and stop blocks, or the ends show.
5. **Cut the gables.** Tape the two panels face to face and cut the **33.7°** slopes on both together, so they match.
6. **Door and wall.** Drill **⅛″ pilot holes, ¾″ deep,** in both ends of the door, centred in its thickness and **3/8″ below its top** (the pivot axis).
7. **Floor.** Clip the corners at 45°, **⅝″** back from each. Test the fit between the panels with a 1/16″ shim on each side.
8. **Roof boards.** Rip the **6.51″** width, crosscut to length, and bevel the ridge edge at **33.7°**, tilting the blade toward the waste. Check the miter by holding the two boards together on a flat panel; there must be no daylight. Put a **1/16″ chamfer** on the underside edges to make a drip.
9. **Ease edges** by 1/16″ on every outside arris with a block plane or sanding block, except the glue faces and the entrance. Sand to 180 grit.
10. **Finish before assembly** (see *Finishing*): the outside faces and the roof top only.
11. **Assemble the box:**
    - Lay the front panel inside face up. Glue the **fixed wall** to it with Dominos, square.
    - Set the **floor** on a ¼″ spacer between the walls and the **door** in its place, with 1/16″ shims at each end. Neither is glued.
    - Glue the **back panel** onto the other end of the fixed wall, and clamp across the box.
    - Screw the floor through both panels, with a **⅜″ counterbore** over each screw for a bung. Fit the **printed pivot caps** and their screws, and the **fixed caps** and theirs. Remove the shims.
    - Check the door swings. It should open past 60°, close with an even 1/16″ gap and clear the floor.
12. **Roof.** Dry-fit with the vent slot clear. Glue the **ridge miter** with Titebond III and screw each board down through its top into the **gable edges**: two screws per panel, centred **2⅛″** from the board's front and back edges and **3″** and **5″** up from its eave end (**3″** and **4½″** on the small house). **Pre-drill and countersink**, then plug with bungs.
13. **Latch.** Screw the latch to the **front panel's door-side edge**, centred in the edge's thickness and **2¼″** above the bottom, tight enough to hold but loose enough to turn by hand. Close the door and turn the arm across it.
14. **Portal.** Screw the flush portal on with four #4 screws, or set the tunnel portal in epoxy.
15. **Sign it.** Pencil or burn a date and a name on the underside of the roof, where the owner will find it. Check every screw; trim the ends of any that poke through.

## 3D-printed parts

**Print in ASA** (the best outdoor plastic of the common ones) **or PETG. Never PLA:** it is not UV-stable and a sunny box gets hot enough to soften it. Use **light grey, white or natural** rather than black, which soaks up heat. 0.2 mm layers, 4 perimeters, 40% infill. **Print one portal first**, check it in a scrap of the real wood, and adjust `FIT` (0.2 mm a side) in the script if it is tight or loose.

| Part | File | Qty (per house) | Preview |
|---|---|---|---|
| Portal, 1½″ entrance, flush | [`birdhouse_portal_1500_flush.stl`](/static/woodworking-3d/birdhouse_portal_1500_flush.stl) | **1** (bluebird) | <img src="/static/woodworking-3d/previews/birdhouse_portal_1500_flush.png" width="120"> |
| Portal, 1½″ entrance, tunnel | [`birdhouse_portal_1500_tunnel.stl`](/static/woodworking-3d/birdhouse_portal_1500_tunnel.stl) | **1** (bluebird), instead of flush | <img src="/static/woodworking-3d/previews/birdhouse_portal_1500_tunnel.png" width="120"> |
| Portal, 1⅛″ entrance, flush | [`birdhouse_portal_1125_flush.stl`](/static/woodworking-3d/birdhouse_portal_1125_flush.stl) | **1** (small, chickadee) | <img src="/static/woodworking-3d/previews/birdhouse_portal_1125_flush.png" width="120"> |
| Portal, 1⅛″ entrance, tunnel | [`birdhouse_portal_1125_tunnel.stl`](/static/woodworking-3d/birdhouse_portal_1125_tunnel.stl) | instead of flush | <img src="/static/woodworking-3d/previews/birdhouse_portal_1125_tunnel.png" width="120"> |
| Portal, 1¼″ entrance, flush | [`birdhouse_portal_1250_flush.stl`](/static/woodworking-3d/birdhouse_portal_1250_flush.stl) | **1** (small, titmouse) | <img src="/static/woodworking-3d/previews/birdhouse_portal_1250_flush.png" width="120"> |
| Portal, 1¼″ entrance, tunnel | [`birdhouse_portal_1250_tunnel.stl`](/static/woodworking-3d/birdhouse_portal_1250_tunnel.stl) | instead of flush | <img src="/static/woodworking-3d/previews/birdhouse_portal_1250_tunnel.png" width="120"> |
| Quarter-turn latch | [`birdhouse_latch.stl`](/static/woodworking-3d/birdhouse_latch.stl) | **1** | <img src="/static/woodworking-3d/previews/birdhouse_latch.png" width="120"> |
| Pivot cap (¹³⁄₁₆″ long) | [`birdhouse_cap_pivot.stl`](/static/woodworking-3d/birdhouse_cap_pivot.stl) | **2** | <img src="/static/woodworking-3d/previews/birdhouse_cap_pivot.png" width="120"> |
| Fixed cap (¾″ long) | [`birdhouse_cap_fixed.stl`](/static/woodworking-3d/birdhouse_cap_fixed.stl) | **2** | <img src="/static/woodworking-3d/previews/birdhouse_cap_fixed.png" width="120"> |

**The portal** is a barrel through the ¾″ panel and a 0.2″ flange with a stepped bead on the front. The barrel is the Forstner bit's diameter less 0.4 mm, so it presses in. The **flush** version is held by four #4 screws in counterbored holes (a screw ring that looks like rivets). The **tunnel** version carries the entrance about **1¼″** out in front of the panel, so a predator's reach has to go further to get to the nest (est.; no guarantee). It prints standing on its tunnel end, so it needs no supports, but it has no screw holes: set it in epoxy. Printed portals are sized so you can swap them: a gift pair can come with **both** small-house sizes, and the recipient changes the hole to suit the birds they get.

**The latch** is a 0.2″ stadium arm on a 0.75″ hub. The #8 screw is the pivot; a second #6 hole **1″** out takes a **lock screw** that goes through the arm into the door and needs a screwdriver, which stops a raccoon turning it. Use the lock screw wherever there are raccoons or bears, which is anywhere in Transylvania County.

**The caps** are flanged sleeves with a #8 pan head recessed in the flange. The **pivot cap** is **1/16″** longer than the panel is thick, which is what keeps the door off the panel. The **fixed cap** is exactly the panel thickness.

**Honest limits.** A printed ring cannot be gnawed to a bigger hole as easily as bare wood can, but a squirrel *will* chew it. If squirrels are a problem, a stainless entrance guard is the stronger choice. The caps and latch are a few grams of plastic and need replacing every few years (est.).

## Finishing

- **Outside:** two coats of a clear or lightly tinted **penetrating exterior oil** with UV inhibitors, with the roof's top face getting a third. Leave the **inside, the entrance and the underside of the roof** bare. A pale finish keeps the box cooler.
- **Pre-finish** the outside faces before assembly, with the glue joints and screw holes taped off.
- **Oily rags can self-heat and ignite.** Lay them flat to dry outdoors.
- **Sand the printed parts' faces lightly** only if you want a matte surface; leave the barrels alone, because they are a fit.

## Mounting and care

- **Pole mount.** Screw a **¾″ galvanized floor flange** to the underside of the floor with four #8 × ½″ stainless screws (they must not poke through the ¾″ floor), and thread it onto a ¾″ pipe pole. It sits in the ¼″ recess. Put a **6″ × 24″ stovepipe baffle** below the box. A pole is better than a tree or a fence post for bluebirds. Bears will still push poles over now and then, so set it deep (est.).
- **Spacing.** Bluebirds are territorial: keep boxes **about 300 ft** apart (stated, a New Jersey trail guide).
- **Clean it out** after each brood: turn the latch, swing the door and scrape the old nest out. Don't open it once the young are about 12 days old, because they can leave early (est.).
- **House sparrows and starlings** are not native, and their nests may be removed. Native birds' nests and eggs may not be disturbed.
- **Give the owner a card** with the dates (up by February), the facing, the names of the birds and how to open the door.

## Open questions

- **Spec figures.** Several figures came from search summaries of nest-box guides (see *Sources*), not from each page in full: the floor sizes, the 6″ to 8″ entrance height and the mounting heights. Check them against NestWatch's own plan pages before you commit.
- **Bluebird floor.** Sources range from 4″ × 4″ to 5½″ × 5½″. This design uses **5″ × 5″**. If you prefer 4″ × 4″, subtract an inch from the floor, the wall, the door and the roof, and the maths follows.
- **Small-house height.** At 2.04 times its width the small house is tall. Take ½″ off the eave line if you prefer it squat.
- **Door swing.** It is checked on the drawing for the roof edge only. Check it on the real box with the real caps.
- **Printed fit.** `FIT` is 0.2 mm a side, a guess for a generic printer. Print one and measure it.
- **Squirrels and bears.** No design advice here has been tested in Transylvania County. Ask the **Transylvania County Bird Club** or the **NC Bluebird Society** what is working on local trails.
- **Pole.** The floor flange and pipe mount is the common one; I haven't specified pole height, diameter or footing.
- **Door pivot.** A #8 stainless screw turning in the end grain of the door will wear. If it does, replace it with a brass bushing in the door end.

## Sources

- NestWatch, [Nest box placement](https://nestwatch.org/learn/all-about-birdhouses/nest-box-placement/) ([archive](https://web.archive.org/web/2024/https://nestwatch.org/learn/all-about-birdhouses/nest-box-placement/)): entrance diameters and mounting heights for each species.
- NC State Extension, [Building songbird boxes](https://content.ces.ncsu.edu/building-songbird-boxes) ([archive](https://web.archive.org/web/2024/https://content.ces.ncsu.edu/building-songbird-boxes)): bluebird box dimensions for North Carolina.
- Texas Parks and Wildlife, [Birdhouses](https://tpwd.texas.gov/huntwild/wild/birding/birdhouses/) ([archive](https://web.archive.org/web/2024/https://tpwd.texas.gov/huntwild/wild/birding/birdhouses/)): chickadee floor, depth and mounting height.
- Tennessee Wildlife Resources Agency, [Tufted titmouse nest box](https://www.tn.gov/twra/wildlife/woodworking-for-wildlife/tufted-titmouse-nest-box.html) ([archive](https://web.archive.org/web/2024/https://www.tn.gov/twra/wildlife/woodworking-for-wildlife/tufted-titmouse-nest-box.html)).
- Sialis, [Nestbox specifications](https://www.sialis.org/?p=2462) ([archive](https://web.archive.org/web/2024/https://www.sialis.org/?p=2462)): floor size, depth, height and entrance by species.
- NC Bluebird Society, [Nesting schedule](https://ncbluebird.org/bluebird-care/nesting-schedule) ([archive](https://web.archive.org/web/2024/https://ncbluebird.org/bluebird-care/nesting-schedule)): when to put boxes up and clean them.
- Clemson Home and Garden Information Center, [Providing for bluebirds](https://hgic.clemson.edu/factsheet/providing-for-bluebirds-guidance-for-bluebird-nest-box-establishment-in-south-carolina/) ([archive](https://web.archive.org/web/2024/https://hgic.clemson.edu/factsheet/providing-for-bluebirds-guidance-for-bluebird-nest-box-establishment-in-south-carolina/)): poles and baffles.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, chosen, derived, est.]
  generators:
    - tools/woodworking/birdhouse_drawings.py
  notes: |
    **(stated)** = from the brief or a published nest-box spec (see *Sources*). **(chosen)** = a size I picked. **(derived)** = worked out from those by `tools/woodworking/birdhouse_drawings.py`; change a constant there, re-run, and every drawing moves with it. **(est.)** = a guess that needs checking against the real wood, a real print or a real yard.
-->
