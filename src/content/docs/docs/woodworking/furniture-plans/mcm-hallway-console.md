---
title: MCM Hallway Console (Study)
sidebar:
  order: 12
---

A **proposed** build for the entry hallway: a low, light cherry console in the mid-century modern idiom. Keys and mail go on top, baskets or boots on a slatted shelf, shoes on the floor under it. It is a **study, not a copy of a named piece**: the moves are the period's common ones (tapered legs, a thin-edged top floating on a shadow gap, set-back aprons, a slatted shelf, no visible joinery), and every number is mine. It is designed, not yet built.

Every number is tagged **(chosen)** (a design decision), **(derived)** (worked out so the rest closes) or **(est.)** (a guess to confirm).

It is the mid-century sibling of the [Cherry Hallway Console](/docs/woodworking/furniture-plans/cherry-hallway-console/) and shares the hallway with the [MCM entry stool](/docs/woodworking/furniture-plans/mcm-entry-stool/).

## Drawings

Click any drawing to open it full size. Regenerate with `python3 tools/woodworking/mcm_console_drawings.py`.

[![Front elevation of the MCM hallway console](/static/woodworking/mcm-console-front.svg)](/static/woodworking/mcm-console-front.svg)

[![Side elevation](/static/woodworking/mcm-console-side.svg)](/static/woodworking/mcm-console-side.svg)

[![Plan with the top removed](/static/woodworking/mcm-console-plan.svg)](/static/woodworking/mcm-console-plan.svg)

[![One leg, with the taper and the mortise positions](/static/woodworking/mcm-console-leg.svg)](/static/woodworking/mcm-console-leg.svg)

[![Details: the top's edge and shadow gap, and the two Domino mortises inside a leg](/static/woodworking/mcm-console-details.svg)](/static/woodworking/mcm-console-details.svg)

## What makes it read as mid-century

- **Long and low.** 30″ high instead of the cherry console's 34″, on the same 42″ × 14″ footprint.
- **Tapered legs.** Square at the top where the aprons join, then tapered on the two inside faces to a ⅞″ foot. The outer faces stay plumb, so the taper shows as the legs leaning in toward each other. Fine Woodworking's taper article gives the same two rules: taper the two inside faces, and start "where the bottom of the apron or rail intersects the leg" ([article](https://www.finewoodworking.com/2012/09/27/perfect-tapers-on-the-tablesaw), [archive](https://web.archive.org/web/2024/https://www.finewoodworking.com/2012/09/27/perfect-tapers-on-the-tablesaw)).
- **A top that looks thinner than it is.** ¾″ thick, underbevelled to a ⅜″ edge. Thos. Moser describes the Wing Hall Table the same way: "flared legs, a lower shelf, and a top that tapers gracefully at the edges" ([page](https://www.thosmoser.com/?p=923451), [archive](https://web.archive.org/web/2024/https://www.thosmoser.com/?p=923451)).
- **A floating top.** The aprons stop ¼″ short of the leg tops, so the top rests on the four legs with a shadow line above the aprons.
- **Legs set in.** 3″ in from each end, 1″ front and back.
- **Set-back aprons.** 3⁄16″ behind the leg faces, which also gives the joints a thicker wall.
- **A slatted shelf** between two end stretchers, in place of a box of four rails.

## Numbers

| Item | Value | Tag |
|---|---|---|
| Overall | 42″ long × 14″ deep × 30″ high | chosen |
| Top | ¾″ thick, underbevel ⅞″ wide rising ⅜″, ⅜″ edge | chosen |
| Top overhang past the legs | 3″ at the ends, 1″ front and back | chosen |
| Frame over the legs | 36″ × 12″ | derived |
| Legs | 1½″ square at the top, 29¼″ long | chosen / derived |
| Leg taper | starts 3¾″ below the leg top (½″ under the apron), two inside faces, ⅝″ in 25½″ (1.4° per face) | chosen / derived |
| Foot | ⅞″ square | chosen |
| Aprons | ¾″ × 3″, set back 3⁄16″, top edge ¼″ below the leg tops | chosen |
| Apron lengths (square ends, no tenons) | 33″ long aprons, 9″ end aprons | derived |
| Floor to apron underside | 26″ | derived |
| Shelf top | 9″ off the floor | chosen |
| Clear above the shelf | 17″ | derived |
| Clear below the shelf | 6¾″ under the stretchers, 7½″ under the batten | derived |
| Slats | 6 × ¾″ × 1¼″ × 35¾″, ⅜″ gaps, 9⅜″ field | chosen / derived |
| Slat field to each leg | 7⁄32″ | derived |
| End stretchers | ¾″ × 1½″, top edge 8¼″ off the floor, set ⅛″ behind the leg's end face | chosen |
| Stretcher, shoulder to shoulder | about 9.85″ at the top edge, 9.92″ at the bottom edge (shoulders 1.4° off square) | derived |
| Leg width at the stretcher | 1 1⁄16″ at its top edge, 1 1⁄32″ at its bottom edge | derived |
| Slat sag, 40 lb spread over the shelf | 0.05″ over a 34¼″ span | est. |
| Top's seasonal movement | about 0.14″ across 14″ (4% moisture swing) | est. |
| Weight | about 22 lb | est. |
| Pull at the top edge that tips it forward | about 4½ lbf, empty | est. |

## Does it work in the hallway?

- **Top.** 42″ × 14″ at 30″ is 4″ lower than the cherry console. That is still a comfortable drop height, but it is a reach down for a tall person. If waist height matters more than the look, set `H = 34` in the script: everything closes, and the taper lengthens to 29½″.
- **Baskets and boots.** 17″ clear above the shelf takes a storage basket (8–12″ tall **(est.)**) or tall boots.
- **Shoes.** 6¾″ clear under the stretchers takes low shoes (about 5″ tall **(est.)**) on the floor. The slats let grit fall through and wet soles dry.
- **Shelf depth.** The slat field is 9⅜″ deep because it sits between the legs. A 12″ shoe (**est.**) set straight in overhangs the front by about 1¼″, still inside the 14″ top.
- **The stool.** At 17½″ high it does **not** go under the shelf. It stands beside the console: the pair needs about 62½″ of wall with a 2″ gap, and the stool's feet (an 18⅜″ foot circle, from its page) stand about 4⅜″ further into the hall than the console. If the stool has to park underneath, leave out the shelf and stretchers: there is 26″ under the apron and 33″ between the legs.
- **Tipping.** A 22 lb table 30″ high on a 12″ base tips forward with about 4½ lbf of pull at the top edge. **Tether it to the wall** with a furniture strap into a stud, hidden behind the back apron. Pressing down on the front edge is not the risk: that takes about 130 lb.

## Materials

Solid cherry throughout, oil finish.

| Stock | Used for | Buy (approx.) |
|---|---|---|
| 8/4 | Legs | 4 bd ft |
| 4/4 | Everything else | 13 bd ft |

Board feet are **(est.)**: the parts plus ¼″ of width and 1″ of length each, then 40–50% for waste and grain matching. Pick rift-sawn stock for the legs (growth rings on the diagonal of the end) so all four faces match, and one wide board or two matched ones for the top.

Other: 26 Domino 8 × 40 tenons, nine #8 × 1″ screws for the top, eighteen #8 × 1¼″ screws for the shelf, one furniture anti-tip strap.

## Cut list

Finished sizes, thickness × width × length.

| Part | Qty | Size | Stock | Notes |
|---|---|---|---|---|
| Top | 1 | ¾″ × 14″ × 42″ | 4/4 | Underbevelled all round |
| Leg | 4 | 1½″ × 1½″ × 29¼″ | 8/4 | Two inside faces tapered to ⅞″ |
| Long apron | 2 | ¾″ × 3″ × 33″ | 4/4 | Square ends, two Dominos each end |
| End apron | 2 | ¾″ × 3″ × 9″ | 4/4 | Square ends, two Dominos each end |
| End stretcher | 2 | ¾″ × 1½″ × 10¼″ | 4/4 | Cut long, then scribe to the legs |
| Shelf slat | 6 | ¾″ × 1¼″ × 35¾″ | 4/4 | Lapped on the stretchers |
| Slat batten | 1 | ¾″ × 1¼″ × 9⅜″ | 4/4 | Under the slats at mid-span |
| Top cleat | 3 | ¾″ × 1½″ × 10⅛″ | 4/4 | One Domino each end, drilled and slotted for screws |

With the Domino there is no tenon allowance: cut length is shoulder to shoulder.

## Joinery

Nothing shows from outside. The Festool Domino is the primary method; a hand-cut alternative follows.

**Aprons to legs (Domino 8 × 40, two per joint).**

- Centre the mortise on the apron's ¾″ thickness. Because the apron sits 3⁄16″ back, the leg mortise is centred **9⁄16″ from the leg's outer face**, not ⅜″. Use a 3⁄16″ shim under the fence for the legs, or reset the fence height.
- Centres are **19 mm and 57 mm below the apron's top edge**. On the leg that is 1″ and 2½″ below the leg top, because the apron starts ¼″ down.
- Plunge **15 mm into the leg and 25 mm into the apron**. At 15 mm the two mortises that enter each leg from adjacent faces miss each other by 0.19″ **(derived)**, so they can sit at the same height. At 20 mm in the leg they would meet.
- The leg wall outside the mortise is 13⁄32″ **(derived)**.

**Stretchers to legs (Domino 8 × 40, one per joint).**

- The stretcher joins the front and back leg of each end, on the faces that will be tapered. **Cut these mortises before tapering**, with the leg still square: centre 7½″ above the floor and ½″ from the leg's end face.
- Plunge **28 mm**. The taper then planes away about 11 mm of that, leaving about 17 mm **(derived)**. Plunge 25 mm into the stretcher.
- The leg has 11⁄32″ of wood outside the mortise and ⅜″ inside it **(derived)**.
- The stretcher's shoulders are 1.4° off square. Scribe them from the dry-fitted legs instead of measuring.

**Shelf.** Each slat laps over both stretchers, ends flush with the stretchers' outer faces, with glue and one #8 × 1¼″ screw up through the stretcher in a ¾″-deep counterbore. The batten is screwed up into every slat at mid-span and touches nothing else. It makes the six slats share a load that lands on one of them.

**Top.** The top rests on the four leg tops. Three cleats run front to back between the long aprons, with their top edges level with the leg tops (¼″ above the aprons). Each is joined to the aprons with one Domino per end: 12 mm into the apron, 28 mm into the cleat. Each cleat takes three #8 × 1″ screws up into the top through 1″-deep counterbores: a round hole at the centre and a 3⁄16″ slot, front to back, 1″ in from each end. The top moves about 0.04″ at the slotted screws **(est.)**. **Do not glue the top down.**

**Hand-cut alternative.** Apron tenons 5⁄16″ thick × 2½″ wide × 1″ long, with ¼″ shoulders top and bottom and the tips mitred where two meet inside the leg; the mortise wall is the same 13⁄32″. Stretcher tenons ¼″ × 1″ × ⅝″, glued and clamped. Add 2″ to the apron lengths and 1¼″ to the stretchers for the tenons.

## Build sequence

1. **Mill.** Legs to 1½″ square and 29¼″ long; all 4/4 parts to ¾″. Let the top's boards rest, then glue up and flatten the top.
2. **Mark the legs** as two left-hand and two right-hand pairs, outer faces chosen for grain.
3. **Cut every mortise in the legs** while they are square: the two apron mortises on each inside face, and the stretcher mortise on the inside face that looks at the other leg of the same end.
4. **Mortise the aprons, stretchers and cleats.**
5. **Taper the legs.** Mark ⅞″ at the foot and the start line 3¾″ below the top on the two inside faces. Saw or bandsaw outside the line and plane to it, or use a taper jig on the table saw.
6. **Dry-fit the two end frames** (two legs, an end apron, a stretcher blank). Scribe the stretcher's shoulders, cut them, and fit.
7. **Underbevel the top.** Gauge a line ⅞″ in on the underside and ⅜″ down from the top face on the edges, and plane to both lines. Do the ends first, then the long edges.
8. **Ease every arris** about ⅛″ and sand or plane all parts to finish quality before glue-up.
9. **Glue the end frames**, then join them with the long aprons and the cleats on a flat surface. Check the diagonals.
10. **Fit the slats.** Set the outer two 7⁄32″ from the legs, space the rest with a ⅜″ spacer, then glue and screw. Screw on the batten.
11. **Finish**, then screw the top on and fix the wall strap.

## Finish

Oil: a hardwax oil or a Danish oil, three thin coats, rubbed back between coats. No film finish and no stain. Cherry darkens over the first months in light, so keep objects off the top for the first few weeks or move them often.

## Longer version

`LENGTH = 48` gives 1.6 : 1 at 30″ high, which is closer to the period's proportions. The long aprons become 39″ and the slats 41¾″. At that span ¾″ slats sag more than the script allows, so it stops until `SLAT_T` is raised to ⅞″ **(derived)**.

## Open questions

- **Height.** 30″ is the mid-century choice; 34″ is the more useful drop height. Decide against the wall and the people using it.
- **Shelf depth.** 9⅜″ between the legs is shallow for big shoes. A solid ¾″ shelf 11½″ deep, notched round the legs and underbevelled like the top, is the alternative; it needs ⅛″ of clearance at each notch for movement.
- **Lengthwise racking.** With no long lower rails, only the four apron joints resist a push along the wall. Two Dominos per joint in a 3″ apron should be enough for a hall table, but it is untested.
- **The ⅞″ foot.** It is slender for a piece that gets kicked. 1″ is safer and barely changes the look.
- **Domino tenon width.** 22 mm for an 8 × 40 is from memory **(est.)**; the 19 and 57 mm centres depend on it. Check against a real tenon.
- **Slat stiffness.** The 0.05″ sag is for a spread load. Someone standing on the shelf is not allowed for.
- **The stool beside it.** The 62½″ of wall assumes the stool's foot circle from its own page; re-check when that plan settles.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [chosen, derived, est.]
  generators:
    - tools/woodworking/mcm_console_drawings.py
  notes: |
    A study in the mid-century modern idiom, not a copy of any maker's piece. **(chosen)** = a design decision, taken from the 2026-12-25 review of the Cherry Hallway Console against mid-century practice (tapered legs, floating underbevelled top, set-back aprons, end stretchers with a shelf, legs set in at the ends, 30″ height). **(derived)** = worked out from those by `tools/woodworking/mcm_console_drawings.py`. **(est.)** = a guess: cherry at 35 lb/ft³ and E = 1.49 × 10⁶ psi, movement 0.00248 per inch per 1% moisture over a 4% swing, basket and shoe heights, the Domino 8 × 40 tenon width (22 mm), and the companion stool's foot circle (18⅜″, from its page on 2026-12-25). The two outside sources were fetched on 2026-12-25 and are quoted only for the taper rule and the tapered-edge top; no dimension on this page comes from them. The script asserts: the underbevel clears the leg tops; the apron joint stays in the square part of the leg; the leg walls beside the apron and stretcher mortises; that the two apron mortises in a leg do not meet; the stretcher mortise depth left after tapering; that the slat field fits between the legs; slat sag under 40 lb; cleat slot length against the top's movement; room for a basket above and shoes below the shelf; and that a hand on the front edge cannot tip it. It prints the cut list, board feet, weight and tipping pull. The tables on this page are written by hand, so update them after re-running.
-->
