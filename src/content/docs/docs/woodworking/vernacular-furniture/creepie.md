---
title: 'Creepie (First Build)'
sidebar:
  order: 25
---

A second first build, smaller and faster than the [stick stool](/docs/woodworking/vernacular-furniture/stick-stool/): a **creepie**, the low stool of Scotland and the northern isles. The name comes from "to stoop" in Old Scots. It was used for milking, stirring porridge, as a child's seat and as a footrest or step. It is designed, not yet built. Every number is tagged **(chosen)**, **(derived)** or **(est.)**.

Where the stick stool has three legs that splay in plain radial planes, the creepie has four, and each bore is a **compound angle**. That makes it the better rehearsal for the chair's drilling.

## Drawings

Click any drawing to open it full size. Regenerate with `python3 tools/woodworking/creepie_drawings.py`.

[![Plan view of the creepie](/static/woodworking/creepie-plan.svg)](/static/woodworking/creepie-plan.svg)

[![Side elevation](/static/woodworking/creepie-side.svg)](/static/woodworking/creepie-side.svg)

[![End elevation](/static/woodworking/creepie-end.svg)](/static/woodworking/creepie-end.svg)

[![One leg](/static/woodworking/creepie-leg.svg)](/static/woodworking/creepie-leg.svg)

## Numbers

| Item | Value | Tag |
|---|---|---|
| Seat | 13 × 8 × 1¼″, 1½″ corner radius | chosen |
| Height (floor to seat top) | 10″ | chosen |
| Floor to seat underside | 8¾″ | derived |
| Leg holes at the underside | 4¾″ along the length and 2¾″ across, from the center | chosen |
| Splay, along each leg's diagonal | 12° from vertical | chosen |
| Diagonal angle in plan | 30.1° from the long side | derived |
| Foot reach beyond the hole | 1⅞″ | derived |
| Feet | 12¾″ × 7⅜″ apart | derived |
| Lean seen from the side | 10.4° | derived |
| Lean seen from the end | 6.1° | derived |
| Leg octagon, across flats | 1¼″ at the seat tapering to ¾″ at the foot | chosen |
| Leg, shoulder to floor along the axis | 8 15/16″ | derived |
| Leg tenon | ¾″ round, 1½″ long along the axis (about ¼″ proud to trim) | chosen / derived |
| Seat wood outside the underside holes | 1⅜″ at the ends, ⅞″ at the sides | derived |
| Finger hole | 1¼″, in the middle of the seat | chosen |
| Weight | about 3 lb in ash | est. |

For comparison, the [Paparwark creepie](https://www.bard-scotland.com/products/paparwark-creepies/) ([archive](https://web.archive.org/web/2024/https://www.bard-scotland.com/products/paparwark-creepies/)) is 32 × 18 × 25 cm (about 12½ × 7 × 10″), made in Shetland by Cecil Tait in elm, oak or ash, with finger holes for carrying. It gives no joinery details, so the joinery here is my own, borrowed from the stick stool.

**Boring the legs.** Each leg leans 12° along the diagonal from the middle of the seat to its hole. A jig that holds the seat on a 12° slope, with the diagonal's plan angle (30.1°) lined up with the drill, drills one hole at a time. Without a compound jig, set a sliding bevel to the leans seen from the side (10.4°) and from the end (6.1°) and sight the bit against both.

## Cut list

| Part | Qty | Size | Wood |
|---|---|---|---|
| Seat | 1 | 13 × 8 × 1¼″ | ash, elm, oak or cherry |
| Leg | 4 | 1¼ × 1¼ × 10¾″ (octagon from a square) | ash or white oak |
| Wedge | 4 | ¼ × 1¼ × about 1¼″, contrasting | hard maple or walnut |

## Joinery

¾″ round through tenons, wedged across the seat grain, then trimmed flush. There is no stretcher. For a first creepie the splayed, wedged legs carry the whole stool.

## Building

1. **Seat.** Plane the board to 1¼″, cut it to 13 × 8″, and round the corners with the bandsaw or a router. Bore the 1¼″ finger hole in the middle and ease its edges.
2. **Mark and drill.** Mark the four hole centers on the underside. Bore ¾″ holes at 12° with the compound jig, from the top, testing each with a scrap tenon.
3. **Legs.** Mill 1¼″ square stock. Taper to ¾″ at the foot on the bandsaw, shape the octagon with a plane or spokeshave, and round the tenon on a ¾″ tenon cutter.
4. **Dry fit.** Stand the legs in the seat, check the splay and level, then scribe and cut the feet parallel to the floor.
5. **Glue up.** Cut the kerfs, glue and drive the wedges, and trim flush.
6. **Finish.** Scrape and sand to 220, then oil and wax, or milk paint.

## Open questions

- **The 12° splay and the seat size.** Both are starting points (**chosen**). A real creepie may stand more upright; check the tip-over feel with a person on it.
- **Narrow side.** The feet are only 7⅜″ apart across the short direction. Widen the seat or the splay if it feels tippy.
- **Wood.** Ash is the easiest; elm is traditional and harder to find.
- **Footrest or seat.** At 10″ it works as either; lower it to 8″ for a footrest.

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
    - tools/woodworking/creepie_drawings.py
    - tools/woodworking/stick_stool_drawings.py
  notes: |
    **(chosen)** = a design decision: the user asked for a milking stool or creepie as a second first build; the seat size, height, splay, hole positions and joint sizes are mine, loosely sized after the Paparwark creepie's overall dimensions (32 x 18 x 25 cm). **(derived)** = worked out from those so everything closes. **(est.)** = a guess to confirm (weight). Nothing is copied from a maker's piece. The drawings come from `tools/woodworking/creepie_drawings.py`, which reuses helpers from `tools/woodworking/stick_stool_drawings.py`; change a constant and re-run, and the SVGs and the printed numbers move together. The tables on this page are written by hand, so update them afterwards. The script refuses a seat with under ¾″ of wood outside a hole or feet less than 6½″ apart across the short direction.
-->
