---
title: MCM Entry Stool (Study)
sidebar:
  order: 13
---

A **proposed** build for the entry hallway: a three-legged cherry stool to sit on while putting shoes on, drawn as a **study in the mid-century modern idiom**. It is not a copy of any named piece, and no maker's dimensions are used. It is the lighter sibling of the vernacular [stick stool](/docs/woodworking/vernacular-furniture/stick-stool/), and it is meant to stand beside the [MCM hallway console](/docs/woodworking/furniture-plans/mcm-hallway-console/). It is designed, not yet built.

What makes it read as mid-century: a seat that is thick at the joints but shows only a ¾″ edge, slim tapered legs with the feet just outside the seat, a stretcher that swells at mid-length, one wood, and a clear oil finish. The wedged through tenons stay visible on top.

Every number is tagged **(chosen)** (a design decision), **(derived)** (worked out so the rest closes) or **(est.)** (an estimate to confirm).

## Drawings

Click any drawing to open it full size. Regenerate with `python3 tools/woodworking/mcm_stool_drawings.py`.

[![Plan view of the MCM entry stool](/static/woodworking/mcm-stool-plan.svg)](/static/woodworking/mcm-stool-plan.svg)

[![Front elevation](/static/woodworking/mcm-stool-front.svg)](/static/woodworking/mcm-stool-front.svg)

[![Side elevation](/static/woodworking/mcm-stool-side.svg)](/static/woodworking/mcm-stool-side.svg)

[![One leg](/static/woodworking/mcm-stool-leg.svg)](/static/woodworking/mcm-stool-leg.svg)

[![Wedged tenon and stretcher joints](/static/woodworking/mcm-stool-joinery.svg)](/static/woodworking/mcm-stool-joinery.svg)

## Numbers

| Item | Value | Tag |
|---|---|---|
| Seat | 15″ round × 1½″ | chosen |
| Seat height (floor to top) | 17½″ | chosen |
| Floor to seat underside | 16″ | derived |
| Underbevel | 1⅛″ wide, rising ¾″ (about 34°), leaving a ¾″ edge | chosen |
| Flat left between the underbevel and the leg shoulder | ⅛″ | derived |
| Optional dish | 9″ across, ¼″ deep at the middle | chosen |
| Dish to the nearest tenon | ⅛″ | derived |
| Seat glue-up | three boards, glue lines 2½″ either side of the middle | chosen |
| Glue line to the nearest leg hole | 1 7/16″ | derived |
| Leg splay, radially out | 13° from vertical | chosen |
| Leg axis radius at the seat underside | 5½″ | chosen |
| Leg hole centres on the top face | 5 5/32″ from the middle | derived |
| Leg axis radius at the floor | 9 3/16″ (18⅜″ foot circle) | derived |
| Feet outside the seat rim | 1 11/16″ | derived |
| Tip-over distance, centre to foot triangle edge | 4⅝″ | derived |
| Leg octagon, across flats | 1⅜″ at the seat tapering to ⅞″ at the floor | chosen |
| Leg, shoulder to floor along the axis | 16 7/16″ | derived |
| Leg tenon | 1″ round, 1¾″ long on the axis | chosen / derived |
| Shoulder | sawn at 13°, so it climbs 5/16″ across the leg | derived |
| Wedge | 1″ wide, 3/16″ at the head, in a kerf 1″ deep | chosen |
| Stretcher height (axis) | 6″ above the floor, 6 3/16″ up the leg's axis | chosen / derived |
| Leg at the stretcher | 1 1/16″ across flats, each flat 7/16″ wide | derived |
| Stretcher section | 1″ at mid-length, ⅝″ at the leg shoulders | chosen |
| Stretcher tenons into the legs | ⅜″ round × ¾″, blind | chosen |
| Stem tenon into the A–B post | ½″ round × ⅝″, blind | chosen |
| Leg wood beside the stretcher mortise | 11/32″ each side, 5/16″ behind | derived |
| Post wood around the stem mortise | ¼″ each side, ⅜″ behind | derived |
| A–B post | 12 7/16″ between shoulders, 13 15/16″ with tenons | derived |
| T stem | 10 11/16″ between shoulders, 12 1/16″ with tenons | derived |
| Angle, A–B post to legs A and B | 101° (90° + 11°) | derived |
| Angle, stem to leg C | 103° (90° + the splay) | derived |
| Weight, all cherry | about 6½ lb | est. |

### How the numbers were adjusted

The starting point was 15″ × 1½″, a 13° splay and a 1¼″-wide underbevel. Three things moved so the stool closes:

- **Underbevel 1¼″ → 1⅛″ wide.** With legs A and B turned to face the stretcher, a corner of the octagon reaches 6¼″ from the middle, which is where a 1¼″ bevel would start. At 1⅛″ the shoulder sits on flat wood with ⅛″ to spare.
- **Dish 9″ across.** A wider dish would run into the tenons, which come through the top 5 5/32″ from the middle.
- **Tenon 1¾″, not seat thickness plus ¼″.** The leg leans, so the tenon needs 1 9/16″ to cross the seat, ⅛″ more because its square end is tilted to the seat, and ⅛″ proud.

## Load checks

These are rough checks, not engineering. All are **(est.)**.

| Check | Result |
|---|---|
| Bending at the leg tenon, 250 lb sitter, seated | about 3,100 psi |
| Same, someone dropping onto the seat (taken as twice the load) | about 6,300 psi |
| Cherry, breaking strength in bending | about 12,300 psi: a factor of 3.9 seated, 2.0 dropping |
| White ash | about 15,000 psi: a factor of 4.8 seated, 2.4 dropping |
| Push straight down on the rim, midway between two feet, that lifts the third foot | about 10 lb |

The bending figure takes a third of the load on each leg, a floor that pushes straight up and no help from the stretcher, so the real stress is lower. The wood strengths are from memory, not looked up. The margin for cherry legs is real but not large, which is why straight grain matters (see the cut list) and why ash is offered.

The rim figure is the usual three-leg weakness: the seat overhangs the line between two feet by 2⅞″. Sit toward the middle and put the stool with one leg pointing at you; do not stand on it.

## Cut list

| Part | Qty | Size | Wood |
|---|---|---|---|
| Seat, centre board | 1 | 1½ × 5 × 16″ | cherry, from 8/4 |
| Seat, outer boards | 2 | 1½ × 5½ × 16″ | cherry, from 8/4 |
| Leg | 3 | 1⅜ × 1⅜ × 19″ (octagon from a square) | cherry, or white ash |
| A–B post | 1 | 1 × 1 × 15″, finished 13 15/16″ | as the legs |
| T stem | 1 | 1 × 1 × 14″, finished 12 1/16″ | as the legs |
| Wedge | 3 | 3/16 × 1 × 1½″ | cherry, or walnut for contrast |

About 6 board feet of 8/4 with waste **(est.)**.

- **Legs and stretchers need dead-straight grain.** Saw the blanks parallel to the grain, not to the board's edge. A leg with grain running out of its side is the likeliest thing to break.
- **Seat grain runs front to back**, parallel to the stem. A single 15″ board is better still. Do not glue up two boards: the joint would run through leg C's hole.
- **All cherry** matches the console. **Cherry seat on ash legs** is the stronger alternative; ash stays pale while the cherry darkens.

## Joinery

- **Legs to seat:** 1″ round through tenons, bored at 13° and wedged. Every kerf runs left to right, across the seat grain, so the wedges push along the grain and cannot split the seat.
- **Shoulder:** sawn at 13° so it lies flat on the seat's underside. The side of the leg that faces the middle of the seat has the shorter tenon.
- **Leg rotation:** turn each leg until one flat squarely faces its stretcher. Leg C then has a flat facing the middle of the seat. Legs A and B end up turned 15° from that. Mark the stretcher mortise and the kerf direction on each leg at the dry fit; they are different on every leg.
- **Stretcher:** ⅜″ round tenons into the legs, ½″ into the swelled middle of the A–B post. All blind, glued.
- **Festool Domino:** it does not fit the round, angled joints. It can align the three seat boards (5 mm × 30 mm, kept 2″ clear of the rim so the underbevel does not expose one).

**Alternative joint, no shoulder:** ream the seat holes to a 6° taper and shave the tenons to match, as on a stick chair. The leg stops where the cone seats, so there is no angled shoulder to saw. It needs a tapered reamer and a matching tenon cutter.

**Alternative legs, round:** spokeshave the octagon round to the same sizes. Keep a small flat where each stretcher lands.

## Building

Power tools take the stock to size and bore the holes; hand tools do the shaping.

1. **Seat blank.** Glue the three boards with the 5″ board in the middle. Plane to 1½″ and mark the middle on both faces.
2. **Bore the seat.** On the top face, mark three centres 5 5/32″ from the middle, 120° apart, with leg C on the centre board's centreline. Bore 1″ through at 13°, leaning outward toward the floor, into a backing board. Check with a scrap tenon.
3. **Cut the circle** to 15″ on the bandsaw and clean the edge.
4. **Underbevel.** Draw a circle 1⅛″ in from the rim on the underside and a line ¾″ down the edge. Plane or spokeshave between the two lines. Ease the top arris to about ⅛″.
5. **Legs.** Mill 1⅜″ squares. Taper all four faces to ⅞″ at the floor, starting 1¾″ from the top, then plane the corners off to an octagon. Ease the arrises.
6. **Tenons.** Mark the 13° shoulder line around each leg, 1¾″ from the end on the axis. Saw it down to a 1″ circle, then rasp the tenon to fit a 1″ test hole.
7. **Dry fit.** Stand the legs in the seat, turn each one so a flat faces its stretcher, and mark the rotation, the kerf line and the foot. Check the shoulders sit flat; pare them if not.
8. **Feet.** Scribe the feet parallel to the bench and saw them. Check the seat is 17½″ high and level.
9. **Stretcher mortises.** With the stool dry-fitted again, mark 6″ above the bench on each leg. Bore ⅜″ × ¾″ deep, sighting along the line to the opposite leg.
10. **Stretchers.** Measure both lengths shoulder to shoulder off the dry fit and trust those over the table. Shape the two cigars with a spokeshave, leaving them 1/32″ long so they sit in slight compression. Bore the ½″ × ⅝″ stem mortise in the middle of the A–B post.
11. **Kerfs.** Saw each tenon's kerf 1″ deep on its mark.
12. **Glue-up.** Glue the stem into the post, both into the legs, and the legs into the seat in one go. Drive the wedges, let the glue set, then saw and pare the tenons flush.
13. **Dish (optional).** Scoop a 9″ dish ¼″ deep with a travisher or a curved scraper, staying inside the tenons.
14. **Finish.** Scrape and sand to 220.

## Finish

Oil, two or three coats, then wax. Cherry darkens a lot in its first months, so keep the stool and the console in the same light and leave nothing sitting on the seat while it colours.

## Open questions

- **Cherry legs.** The bending margin is about 2 when someone drops onto the seat. Decide between cherry and ash after looking at the boards; choose ash if the cherry's grain is not straight.
- **The angled shoulder.** Sawing a 13° shoulder on an octagon is fiddly. Try one on a scrap leg first. If it goes badly, use the tapered joint.
- **⅛″ of flat outside the shoulder.** It is tight. A bevel line that wanders will cut into the shoulder seat. If the legs go round, the margin grows to about 3/16″.
- **Stretcher at 6″.** It is structural, not a footrest. Raising it thickens the leg at the joint but shows more from the front.
- **The ⅝″ stretcher shoulder on a 7/16″ flat.** The shoulder overhangs the flat by 3/32″ a side. Undercut it, or pare a slightly wider flat at the joint.
- **Blind stretcher tenons.** They are hidden, which suits the style, but only glue holds them. ⅜″ through tenons with small wedges are the stronger choice.
- **Tipping.** About 10 lb on the rim between two feet lifts the third. Check it with a real person before trusting it in a hallway used by guests.
- **Dish or flat.** Flat is the plainer mid-century look and a simpler first build.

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
    - tools/woodworking/mcm_stool_drawings.py
  notes: |
    **(chosen)** = a design decision. **(derived)** = worked out from those so everything closes. **(est.)** = an estimate to confirm: weight, the load checks (250 lb sitter, drop taken as twice the load, cherry 12,300 psi and white ash 15,000 psi modulus of rupture and cherry at 35 lb per cubic foot, all from memory) and board feet. This is a study in the mid-century modern idiom, not a copy of a named piece; no maker's dimensions or external sources are used. The starting proportions came from an in-session design review of the vernacular stick stool (2026-12-25), whose style norms were mostly from memory. The drawings come from `tools/woodworking/mcm_stool_drawings.py`, which imports only `Drawing` and `frac` from `modern_craftsman_drawings.py`; change a constant and re-run, then update this page's tables by hand. The script refuses: a tip-over distance under 4½″; feet less than 1½″ or more than 2″ outside the rim; a leg shoulder that runs onto the underbevel; a dish that reaches the tenons; a glue line within ¾″ of a leg hole; under 0.3″ of leg wood beside or behind the stretcher mortise; under ¼″ beside or ⅜″ behind the stem mortise in the post; a cherry leg tenon stressed past MOR/1.8 at twice the load. The companion console is /docs/woodworking/furniture-plans/mcm-hallway-console/ (cherry, 42 × 14 × 30″).
-->
