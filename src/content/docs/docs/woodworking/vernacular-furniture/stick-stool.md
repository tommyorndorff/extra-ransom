---
title: 'Stick Stool (First Build)'
sidebar:
  order: 20
---

A three-legged stool as the first step toward a [Welsh stick chair](/docs/woodworking/vernacular-furniture/next-up/): a plain round top, three splayed octagonal tapered legs with round tenons wedged through the seat, and a T-shaped cross post. It is designed, not yet built. Every number is tagged **(chosen)** (a design decision), **(derived)** (worked out so the rest closes) or **(est.)** (a guess to confirm against the John Brown book or a dry-fit).

## Drawings

Click any drawing to open it full size. Regenerate with `python3 tools/woodworking/stick_stool_drawings.py`.

[![Plan view of the stick stool](/static/woodworking/stick-stool-plan.svg)](/static/woodworking/stick-stool-plan.svg)

[![Front elevation](/static/woodworking/stick-stool-front.svg)](/static/woodworking/stick-stool-front.svg)

[![Side elevation](/static/woodworking/stick-stool-side.svg)](/static/woodworking/stick-stool-side.svg)

[![One leg](/static/woodworking/stick-stool-leg.svg)](/static/woodworking/stick-stool-leg.svg)

[![Wedged tenon and T post joint](/static/woodworking/stick-stool-joinery.svg)](/static/woodworking/stick-stool-joinery.svg)

## Numbers

| Item | Value | Tag |
|---|---|---|
| Seat | 14″ round × 1¾″ | chosen |
| Seat height (floor to top) | 18″ | chosen |
| Floor to seat underside | 16¼″ | derived |
| Leg splay, radially out | 15° from vertical | chosen |
| Leg axis radius at the seat underside | 5½″ | chosen |
| Leg axis radius at the floor | 9⅞″ (19 11/16″ foot circle) | derived |
| Tip-over distance, center to foot triangle edge | 4 15/16″ | derived |
| Leg octagon, across flats | 1½″ at the seat tapering to 1″ at the foot | chosen |
| Leg, shoulder to floor along the axis | 16 13/16″ | derived |
| Leg tenon | 1″ round, 2 1/16″ long along the axis (about ¼″ proud to trim) | chosen / derived |
| Cross post height (axis) | 7″ | chosen |
| Leg width at the cross post | 1 3/16″ | derived |
| Cross post | ¾″ round, ½″ tenons ¾″ long | chosen |
| A–B post, cut length including tenons | 14⅛″ (shoulders 12⅝″) | derived |
| T stem, cut length including tenons | 12½″ (shoulders 11″) | derived |
| Compound angle, A–B post to leg A | 103° (90° + 13°) | derived |
| Stem to leg C | 105° (90° + the splay) | derived |
| Seat wood outside the underside holes | 1″ | derived |
| Leg wood beside the cross post mortise | 5/16″ | derived |
| Weight | about 5 lb | est. |

The legs sit at 120° on the seat, so every leg splays straight out along its own radial plane: no rake, only splay, which keeps the stool to one hole angle. The A–B post meets legs A and B at 30° to their radial planes, which is where the 13° compound comes from. The stem runs from leg C through the center of the seat to the middle of the A–B post, square to it.

## Cut list

| Part | Qty | Size | Wood |
|---|---|---|---|
| Seat | 1 | 14½ × 14½ × 1¾″ blank, cut to a 14″ circle | poplar or cherry |
| Leg | 3 | 1½ × 1½ × 19⅛″ (octagon from a square) | ash or white oak |
| A–B post | 1 | ¾″ round × 14⅛″ | ash or oak |
| T stem | 1 | ¾″ round × 12½″ | ash or oak |
| Wedge | 3 | ⅜ × 1½ × about 1½″, contrasting | hard maple or walnut |

## Joinery

- **Legs to seat:** 1″ round through tenons, bored from the top at 15° and wedged across the seat grain, then trimmed flush. The tapered octagon stops at a shoulder just under the seat.
- **Cross post:** ½″ round tenons, ¾″ long, wedged or glued in blind mortises. The stem tenons into the middle of the A–B post.
- **Festool Domino:** not useful here. The joints are round and angled, and a Domino cuts a flat mortise. It would only suit a different top, such as one glued up from boards.

## Building

Power tools take the stock to size and drill the holes; hand tools do the shaping and finishing.

1. **Seat.** Glue up (if needed) and plane to 1¾″. Cut to a 14″ circle on the bandsaw, then clean the edge by hand. Mark the leg centers on the underside at 5½″ from the middle, 120° apart.
2. **Drill the seat.** Make a 15° wedge for the drill press table, or a drilling guide, and bore three 1″ holes through, leaning outward toward the floor, with the guide's slope facing each leg's radial line. Test with a scrap tenon.
3. **Legs.** Mill 1½″ square stock. Taper on the bandsaw or jointer to 1″ at the foot, then take the corners off to an octagon with a plane, a router jig or a spokeshave. Round the top 2 1/16″ into a 1″ tenon with a tenon cutter or a rasp and a gauge ring.
4. **Dry fit.** Stand the legs in the seat. Check the splay, then trace the foot level to the floor (the foot is cut parallel to the floor, so scribe it on the bench) and cut the feet.
5. **Cross post mortises.** Mark 7″ up from the floor on each leg, drill ½″ horizontally using the compound angle, and test with the post in place.
6. **Cross post.** Round both pieces, cut ½″ tenons, and make the stem mortise at the center of the A–B post.
7. **Glue-up.** Assemble legs, posts and seat together, check the splay and the height of the seat, wedge the leg tenons, then trim them flush and saw off the legs' extra length if needed.
8. **Finish.** Scrape and sand to 220. Oil and wax, or milk paint.

## Finish

Oil and wax keep the ash or oak legs looking like wood; milk paint suits a poplar top.

## Open questions

- **The 15° splay and the 5½″ radius.** These are my starting points (**chosen**). Compare them with the Brown book's stool and chair, and the tip-over distance of 4 15/16″ with a real person on the seat.
- **The leg wall at the cross post.** At 5/16″ it is thin. A 7″ post height, a ⅜″ tenon or a thicker leg all help.
- **Green or dry legs.** Dry is simpler and fine for a first build.
- **Top shape.** Flat or lightly dished, and whether to saddle it.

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
    - tools/woodworking/stick_stool_drawings.py
  notes: |
    **(chosen)** = a design decision: the user asked for a three-legged stool with octagonal tapered legs, a T-style cross post and a basic top; the seat size, height, splay, leg radius, post height and joint sizes are mine. **(derived)** = worked out from those so everything closes. **(est.)** = a guess to confirm (weight). Nothing here is copied from the John Brown book or from a maker's piece. The drawings come from `tools/woodworking/stick_stool_drawings.py`; change a constant and re-run, and the SVGs and the printed numbers move together. The tables on this page are written by hand, so update them afterwards. The script refuses a stool that tips (tip-over distance under 4½″), a seat with under ¾″ of wood outside a hole, or a leg with under 0.3″ of wood beside the cross post mortise.
-->
