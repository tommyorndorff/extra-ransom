---
title: Plywood Kitchen Banquette, 66″ × 22″ × 35″
sidebar:
  order: 17
---

A built-in kitchen bench in birch plywood, copied in spirit from a photo of a Scandinavian-style piece: two large side panels that are legs and arms in one, a backrest leaning back with the panels, and a 4″ cushion on a flat deck. The sides stand on the floor over their rear 10½″ and the bottom cuts away on a diagonal toward the front, so the bench looks light. It fits a **66″ run against a wall in 22″ of depth** (24″ is the hard limit; it is not needed).

Everything here is my own design from one photo, so there are no maker dimensions. Every number is tagged **(stated)** (from the brief), **(derived)** (worked out so the stated ones close), **(chosen)** (a design decision backed by the ergonomic sources below) or **(est.)** (read off the photo, so check it against your own taste before cutting). The geometry, span and sheet-nesting numbers were checked with a script; the drawings come from `tools/woodworking/banquette_drawings.py`.

## Numbers

| Item | Value |
|---|---|
| Length overall | 66″ **(stated)**; clear between the sides 64⁹⁄₁₆″ **(derived)** |
| Depth overall | 22″ **(stated)** |
| Height overall (top of the sides) | 35″ **(chosen)** |
| Deck top at the front edge | 15″ **(chosen)** |
| Cushion | 4″ nominal, about 3″ compressed **(stated)** |
| Seat height | 18″ compressed, 19″ to the uncompressed crown **(derived)**; sources give 18–19″ |
| Table | A 29–30″ table leaves 11–12″ above the seat, inside the 10–12″ rule |
| Seat pitch | 2°; the deck drops ⁹⁄₁₆″ toward the back **(chosen)** |
| Backrest lean | 10° from vertical **(chosen)** |
| Angle between seat and back | 98° **(derived)**; the dining figure in the Corn Upholstery guide |
| Backrest top | 33½″ from the floor, 15½″ above the compressed seat **(chosen)**; open-back range 12–20″ |
| Seat depth at seat height | 17.65″ **(derived)** |
| Deck depth | 16½″ **(derived)** |
| Cushion size | 64¼″ × 17″ × 4″ **(derived)** |

**How the 22″ is used,** measured at seat height from the wall forward: 3.00″ lean void behind the backrest, 0.63″ from the sides' back edge to the backrest, 0.73″ backrest panel, **17.65″ seat**. That is inside the typical 16–18″ range but just under the 18″ one guide recommends. Going to 24″ overall gives a 19.65″ seat; dropping the lean to 8° adds about ⅝″. Don't add a back cushion: a 2″ one cuts the seat to about 15½″.

The 2° pitch costs nothing (it is only where the cleats sit), reaches the 98° seat-to-back angle without leaning the back further (which would cost depth), and stops people sliding forward.

## Drawings

[![Banquette in perspective, from the front left](/static/woodworking/banquette-perspective.svg)](/static/woodworking/banquette-perspective.svg)

The perspective view is a schematic of the parts (cushion in blue); the two below are true scale.

[![Side panel profile](/static/woodworking/banquette-side.svg)](/static/woodworking/banquette-side.svg)

[![Section through the centre divider](/static/woodworking/banquette-section.svg)](/static/woodworking/banquette-section.svg)

### Side panel vertices

Inches; x from the wall, y up from the floor. Make two, mirror images. All edges are cut **square (0° blade)**; the lean and the diagonal are cut in the face of the panel, not as bevels.

| Point | Description | x | y |
|---|---|---|---|
| A | Back bottom corner | 3.628 (3⅝) | 0 |
| B | Foot, where the diagonal starts | 14.206 (14³⁄₁₆) | 0 |
| C | Front bottom corner | 22.000 | 4.500 **(est.)** |
| D | Front edge, start of the R2½ arc | 22.000 | 15.500 |
| E | Arm top, end of that arc | 19.500 | 18.000 **(est.)** |
| F | Arm top, start of the R2 inside fillet | 9.176 | 18.000 |
| G | Band front edge, end of the fillet | 7.206 | 19.653 |
| H | Band front edge, start of the R1 arc | 4.646 | 34.174 |
| I | Top edge, end of that arc | 3.661 | 35.000 |
| J | Back top corner, touches the wall (scribe here) | 0 | 35.000 |
| K | Kink in the back edge | 3.628 | 14.423 |

Arc centres: R2½ at (19.5, 15.5) **(est.)**, R2 fillet at (9.176, 20), R1 at (3.661, 34). Edge J–K leans 10° (length 20.894″) and is parallel to the backrest; K–A is plumb (14.423″) and stands 3⅝″ off the wall, so it clears a baseboard. B–C is 30° **(est.)**, 9.000″ long. The band is 4½″ wide at the top **(est.)** and leans 10°. The corner angles before rounding sum to 1080°, which closes the polygon.

## Joinery and structure

- **Backrest** sits in a **stopped dado** on the inside face of each side, not a bevel or miter. Width is the measured ply thickness, depth ¼″. Its back wall runs parallel to edge J–K, 0.625″ in horizontally (0.616″ measured square to the edge), so a router edge guide can ride on J–K. It runs from y 14.423 to 33.5 (19.371″ along the slope). Chisel the round end at the top flat and level, because the backrest top is level. Glue it in and pocket-screw from its back face. It is the main shear panel tying the sides together.
- **Rear rail** (5″, vertical) runs x 4.253–4.972, y 9.42–14.42: two 5×30 Dominos per end, centred on the side's inside face at (4.61, 13.17) and (4.61, 10.67). The backrest's level bottom edge sits on the rail, glued and pocket-screwed.
- **Front apron** (5½″, leaning 10° to match the backrest): outer top corner (21.5, 14.28), outer bottom corner (20.55, 8.86). Two 5×30 Dominos per end centred at (20.93, 13.11) and (20.41, 10.16), mortise axis tilted 10°. Pocket screws from the hidden back face serve as clamps.
- **Domino depth matters:** plunge only 12 mm into the side faces (about 18 mm thick); 20 mm into the part ends.
- **Centre divider** at the 32¼″ midpoint, under the deck. Corners (4.97, 0), (19.82, 0), (19.82, 8.86), (20.77, 14.26), (4.97, 13.70). Two 5×30 Dominos each into the apron and the rail. Its floor contact out to x = 19.8 also resists tipping when someone sits on the front edge. Cut it ¹⁄₁₆″ short at the floor and shim.
- **Deck** rests on cleats glued and screwed on the sides and on the rail's front face (cleat top at y 13.70), screwed down with #8 × 1¼″ screws into the cleats, apron and divider. The cushion hides them. It goes in last.
- **Wall ledger:** a 2×6 ripped to the measured gap (about 4³⁄₁₆″), laid flat at y 10.5–12 behind the rail, fixed with two 8″ structural screws per stud. Drive #10 × 2½″ screws through the rail into it every 8″. Without it the bench can tip forward: about 1700 in-lb from 250 lb on the front edge against about 300 in-lb holding it back **(est.)**.

**Span checks** (point load at midspan; E edgewise 1.0e6 psi, flat 0.6e6 psi **(est.)**):

| Member | Span | Load | Deflection | Stress |
|---|---|---|---|---|
| Apron, with divider | 32″ | 250 lb | 0.017″ | 550 psi |
| Apron, no divider | 64½″ | 250 lb | 0.14″ | 1110 psi |
| Rear rail, with divider | 32″ | 250 lb | 0.023″ | 670 psi |
| ¾″ deck, front to back | 16½″ | 250 lb on a 12″ strip | 0.105″ | 1000 psi |
| ½″ deck, same | 16½″ | 250 lb on a 12″ strip | 0.38″ | 2340 psi |

The divider keeps both rails stiff and the ½″ deck is too springy, so everything is ¾″.

**Optional storage:** split the deck at the divider, add cleats on both faces of the divider and a ½″ bottom panel on cleats (one more sheet). The backrest still resists racking if the deck lifts out.

## Cut list

Birch plywood, ¾″ nominal; **0.719″ actual assumed** for domestic ply (Baltic birch is 18 mm, 0.709″). Caliper each sheet at six points, average, set the dado width to that average plus 0.005″ and test-route scrap first. Cut rough sizes ⅛″ oversize and allow ⅛″ kerf.

| Part | Qty | W × L (in) | Grain | Notes |
|---|---|---|---|---|
| Side | 2 | 22 × 35 blank | Vertical | Profile from the vertex table; mirror pair. Dado and Domino mortises on the inside face |
| Backrest | 1 | 19⅜ (long point) × 65¹⁄₁₆ | Horizontal | 10° parallel bevels. Two ⅛ × ⅛″ V-grooves, 21.77″ from each end, give the three-panel look |
| Deck | 1 | 16½ × 64½ | Horizontal | Square edges. Edge-band the front |
| Apron | 1 | 5½ (long point) × clear width (≈64⁹⁄₁₆) | Horizontal | Top bevel 12°, bottom 10°. Dominos and pocket screws |
| Rear rail | 1 | 5 × clear width | Horizontal | Square edges. Dominos |
| Divider | 1 | 16 × 14½ blank | Vertical | Five-corner shape from above; front edge 10° in the face |
| Side cleat | 2 | 1½ × 15½ | | Mounted at 2° |
| Rail cleat | 2 | 1½ × 31⅞ | | One each side of the divider |
| Ledger (2×6 SPF) | 1 | 1½ × ≈4³⁄₁₆ × 60–64 | | Rip to the measured gap |
| Template (¼″ MDF) | 1 | 22 × 35 | | Pattern for the sides |

**Blade tilts:** backrest top and bottom edges 10° (parallel bevels: cut the first face up, the second face down); apron top edge 12°, bottom edge 10°; rear rail 0°.

**Edge banding:** about 26 ft of iron-on birch (buy a 50 ft roll). Band the visible side edges (about 57″ per side), the backrest top, the apron bottom and the deck front. With void-free Baltic birch you can leave the laminated edges showing instead; domestic birch has voids, so band it.

### Sheet layout (two 4×8 sheets of ¾″)

Net area is about 28.6 sq ft; with 10% waste, 31.5 sq ft against 64 sq ft bought. One sheet is not enough: the four 65″ parts use 47.4″ of the width and the sides will not fit in what is left.

| Sheet | Strip across the 48″ width | Parts along the 96″ length | Left over |
|---|---|---|---|
| 1 | 19½″ | Backrest 65³⁄₁₆ + divider blank | |
| 1 | 22⅛″ | Side + side, 35⅛ each | 25½″ |
| 1 | Two strips of 1½″ | Cleats | 2.9″ of width |
| 2 | 16⅝″ | Deck | |
| 2 | 5⅞″ | Apron | |
| 2 | 5⅛″ | Rail | |
| 2 | | | 20 × 96 and 28 × 31 offcuts |

The sheet-2 offcuts cover mistakes. They would also cover a vertical-grain three-panel backrest, but that needs re-nesting and battens behind the panels, since two gapped panels would have only one dado-held end each.

## Cut order

1. Let the ply acclimate 48 hours. Caliper it, record the thickness, test-route a dado in scrap.
2. Measure the site (list below).
3. Lay the template out on MDF from the vertex table, cut and fair it, then check it: diagonal 9.000″, lean edge 20.894″, a 10° bevel gauge on J–K.
4. Break down sheet 1 with the track saw: rip the strips, then crosscut the backrest, divider, side blanks and cleats.
5. Break down sheet 2: rip the deck, apron and rail strips. Leave them long.
6. On the square side blanks, using the bottom and front edges as datums, mark left and right inside faces. Rout the stopped dados and cut the 12 mm Domino mortises. Mortises go in before shaping so the Domino always registers on flat, square faces.
7. Shape the sides. Cut the straight lines with the track saw and rough the curves ¹⁄₁₆″ proud. Tape the template on (flipped for the second side) and flush-trim with a pattern bit.
8. Rip the bevels (backrest 10° face up then face down; apron 12° and 10°). Cut the V-grooves. Drill the pocket holes.
9. Edge-band, ease the edges to ¹⁄₁₆″, sand to 180. Pre-finish the inside faces, taping off glue areas.
10. Dry-assemble everything. Measure the actual clear width, then cut the apron, rail, deck and cleats to it.
11. Glue-up 1: apron, divider and rail as one assembly.
12. Glue-up 2: lay one side inside-face-up. Fit the backrest into its dado and the assembly onto its Dominos, add the other side, drive the pocket screws. Check the 66″ length and both diagonals.
13. Pocket-screw the backrest into the rail. Glue and screw the cleats, checking the 2° with the deck in place.
14. Finish with water-based poly (keeps birch pale, wipes clean) or hardwax oil.
15. Install: find the studs, snap a level line and screw the ledger. Set the bench, scribe corner J and the floor edges, shim the divider and screw the rail to the ledger. Screw the deck down and drop in the cushion.
16. Cushion: 64¼ × 17 × 4 high-resilience foam with a Dacron wrap and a zip cover.

### Shopping list (estimates, not price-checked)

| Item | Cost |
|---|---|
| Two sheets of ¾″ birch ply (Baltic 4×8 runs about $150–180 each) | $200–260 |
| 2×4 ft of ¼″ MDF | $10 |
| One 2×6×8 | $10 |
| Edge banding | $18 |
| Screws (8″ structural, pocket, #8, #10) | $45 |
| Glue, sandpaper, finish | $50 |
| About 20 Dominos, 5×30 | on hand |
| **Materials** | **about $340–400** |
| Cushion | $200–500 extra |

## Open questions

- **Photo estimates.** Arm height 18″, front radius 2½″, the 30° diagonal, 4½″ band width and 35″ overall height are read off the photo. Confirm them.
- **Wall.** Check plumb and flat at x = 0 over 35″. Corner J carries the scribe; the ledger is ripped to the measured gap.
- **Baseboard.** Fine up to 10½″ tall; taller trim conflicts with the ledger.
- **Outlet at the left (as in the photo).** Decide whether it lands inside or outside the left side panel. Behind the backrest it would be buried and need moving by an electrician; behind the left end it sits in the 3⅝″ void behind the side.
- **Floor.** The sides touch the floor over 10.6″ and the divider over 14.9″. Shim or scribe, and check for a floor vent.
- **Studs and table.** Locate the studs; check the table height and apron depth (10–12″ from seat to tabletop, with room for thighs under the apron).
- **Seating.** 64½″ seats three adults at 21½″ each, which is snug; one guide recommends 24″ per person.
- **Plywood.** Confirm actual thickness and whether it is Baltic or domestic.
- **Measure before cutting:** wall plumb, baseboard height and thickness, outlet centre, stud centres, floor level across 66″, table height and apron depth, ply thickness.

## Sources

- Corn Upholstery, [Specifying banquette and booth seating](https://giraffe-cornet-z47a.squarespace.com/furniture-blog/specifying-banquette-and-booth-seating) (98° dining back angle; seat 18–19″ to the crown)
- Corn Upholstery, [Banquette and seating dimensions](https://giraffe-cornet-z47a.squarespace.com/furniture-blog/banquette-and-seating-dimensions) (19″ seat; depth 18″ or more; cushion 3″ minimum; 24″ per person; 36″ overall)
- Fine Homebuilding, [Built-In Banquettes](https://www.finehomebuilding.com/2017/04/18/built-in-banquettes) (18″ seat height, 18″ depth, 7–9° back)
- Fine Woodworking forum, [booth back angle](https://finewoodworking.com/forum/question-for-a-friend-of-mine-on-seat-back-angle-for-a-booth) (100–105° for a breakfast nook)
- Dimensions.com, [banquette clearances](https://dimensions.com/element/banquette-seating-clearances) (clearances only)

The research agent saw three more sources (a Bowdoin chair guide, OHCOW chair ergonomics, a kitchprep banquette guide) only as search snippets, so their figures (back 90–110°, seat tilt 0–10°, knee clearance 10–15″) are unconfirmed and are not relied on above.

## Changelog

Changes to the plan itself, newest first. Add a line whenever a number, part or step changes.

| Date | Change |
|---|---|
| 2026-12-12 | Added the perspective drawing and this changelog. |
| 2026-12-12 | First version: 66″ × 22″ × 35″ plan with side profile, section, cut list, two-sheet layout and cut order, from a research pass on banquette ergonomics. Not yet built. |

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
    - tools/woodworking/banquette_drawings.py
  notes: |
    Length (66") and depth (22", 24" max) are stated by the owner. Seat, back and deck numbers are chosen from the cited banquette ergonomics guides and derived so they close. Arm height, front radius, bottom diagonal, band width and overall height are estimated from one photo. Span, tipping and sheet-nesting numbers came from a research agent's scripts (not committed); re-check them before relying on them.
-->
