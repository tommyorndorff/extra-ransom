---
title: Tilting Jigsaw Puzzle Easel (Cherry)
sidebar:
  order: 38
---

A **proposed** gift: a tilting, felt-faced easel for jigsaw puzzles up to **21″ × 29″** (about 54 × 74 cm), after the retail "puzzle easel" with a wooden frame and a felt board. A cherry frame holds a plywood panel covered in felt. The board hinges at its low edge on a shallow cherry base and a prop holds it at **15°, 22½° or 30°**. Folded, it lies flat for storage.

Labels: **(stated)** from the brief or the retail box, **(chosen)** a design decision, **(derived)** worked out so the numbers close, **(est.)** a guess to confirm on a dry fit. The mechanism is my own design, read from the box photo and not from a teardown, so the first build is a prototype: check the prop geometry with cardboard before cutting cherry.

## Drawings

[![Side elevation at three tilt stops](/static/woodworking/puzzle-easel-side.svg)](/static/woodworking/puzzle-easel-side.svg)

[![Plan of the board, with the puzzle outlined](/static/woodworking/puzzle-easel-plan.svg)](/static/woodworking/puzzle-easel-plan.svg)

[![Section through a frame rail: rabbet, panel, felt, lip](/static/woodworking/puzzle-easel-rail-section.svg)](/static/woodworking/puzzle-easel-rail-section.svg)

[![Mitred corner with a spline](/static/woodworking/puzzle-easel-corner.svg)](/static/woodworking/puzzle-easel-corner.svg)

[![Base side rail with the three rod notches](/static/woodworking/puzzle-easel-rack.svg)](/static/woodworking/puzzle-easel-rack.svg)

Regenerate with `python3 tools/woodworking/puzzle_easel_drawings.py` (edit the constants, not the SVGs).

## Numbers

| Item | Value |
|---|---|
| Largest puzzle | 29″ × 21″ landscape **(stated)** |
| Felt opening | 30″ × 22″ (½″ slack per side) **(chosen)** |
| Frame, outside | 32″ × 24″, rails ¾″ thick × 1″ wide **(derived)** |
| Rabbet (underside, inner edge) | ⅜″ wide × ½″ deep, leaving ⅝″ of full-thickness cherry outside it **(chosen)** |
| Panel | ½″ Baltic birch, 30¹¹⁄₁₆″ × 22¹¹⁄₁₆″ (1/16″ play) **(derived)** |
| Cherry over the panel edge | ¼″ **(derived)** |
| Lip above the felt | ³⁄₁₆″ with ¹⁄₁₆″ felt **(est.)** |
| Base | 32″ wide × 27″ deep × 2″ tall, all ¾″ rails **(chosen)** |
| Tilt stops | 15°, 22½°, 30° **(chosen)** |
| Far edge height (base included) | 8³⁄₁₆″, 11³⁄₁₆″, 14″ **(derived)** |
| Prop | hinge pin 23½″ up the board, pin-to-rod 13½″ **(chosen)** |
| Rod notches from the front | 10⅝″, 11⅝″, 13¹¹⁄₁₆″ **(derived)** |

The prop leans toward the hinge, so the board's weight pushes the rod forward into the **front wall** of its notch. A half-round notch as deep as the rod's radius holds at any lean up to horizontal. The drawing script asserts that the notches clear the rod, the prop reaches the top stop, the mitre spline stays clear of the rabbet, and the board does not overhang the base.

## The felt

The face is what stops the puzzle sliding, so test it before you commit.

**Recommended: wool-blend felt, 1.5–3 mm (about ¹⁄₁₆″–⅛″), light-to-mid gray.** Buy by the yard from a fabric store (it usually comes 60–72″ wide, so ½ yd covers the 22½″ × 30½″ face with room to trim). Wool fibre grips the paper back of puzzle pieces and does not build static. Gray or sage reads well behind most puzzle colours; the retail easel uses a pale gray.

| Option | Grip | Notes |
|---|---|---|
| Wool-blend felt (≥ 20% wool), 1.5–3 mm | Best | Sheds a little at first; vacuum once. Recommended. |
| 100% polyester / acrylic craft felt | Good | Cheapest and easiest to find in big sheets, but it can pill and hold static. Fine for a first try. |
| Suede-effect microfibre fabric | Good | Thin, so the lip stays tall; slightly slick when new. |
| Cork sheet, ¹⁄₃₂″–¹⁄₁₆″ | Fair | Grippy but pieces ride on its texture, and dark cork hides dark puzzle edges. |
| Rubber or "grip" shelf liner | Very high | Too grippy to slide a piece into place; skip. |

My ranking is general experience, not a measurement. **Test:** glue a scrap of each candidate to a piece of ½″ ply, prop it at 30°, and lay a few pieces from a puzzle you have on it. If pieces creep at 30° keep the stops at 15° and 22½° and drop the 30° notch. The lip only has to stop a piece that was going to slide anyway.

**Gluing.** Finish the cherry and the panel's underside first. Bond the felt after the frame is assembled so oil never touches it. Use an aerosol contact adhesive (3M Super 77 or Spray 90 class), spraying both the panel and the back of the felt, smoothing from the centre out. Cut the felt about ⅛″ oversize, stick it down, then trim flush against the lip with a fresh razor blade. Keep the glue off the cherry. A felt that bubbles can be lifted and re-stuck; PVA glue is slow and wrinkles it.

## Cut list

Cherry, 4/4 planed to ¾″ unless noted.

| Part | Qty | T × W × L | Notes |
|---|---|---|---|
| Board long rail | 2 | ¾ × 1 × 32 | long point of the mitre; rabbet the inside lower edge before mitring |
| Board short rail | 2 | ¾ × 1 × 24 | same |
| Base side rail | 2 | ¾ × 2 × 27 | three rod notches on the top edge |
| Base back cross rail | 1 | ¾ × 2 × 30½ | 5×30 Dominos, two per end |
| Base front cross rail | 1 | ¾ × 2 × 30½ | same; its ¾″ top takes a narrow hinge leaf |
| Prop arm | 2 | ¾ × 1½ × 14⅛ | cut 14½″, trim at the dry fit |
| Panel | 1 | ½ × 30¹¹⁄₁₆ × 22¹¹⁄₁₆ | Baltic birch; buy a 24″ × 48″ cut |
| Foot rod | 1 | ½ dia × 31⅞ | hardwood dowel (maple or oak) or steel rod |

Hardware: two 2″ **narrow-leaf** butt hinges for the board and two 1½″ ones for the prop, brass or stainless. The leaf must be **5⁄8″ or less** to sit on the ¾″ base rail and on the ⅝″ of full-thickness rail beside the rabbet; use #4 screws and drill pilots. Also a spline key (scrap cherry or walnut); ½″ brads; four self-adhesive cork or rubber feet. Felt, ½ yd, and spray adhesive as above.

Lumber: all 4/4 now, about 3 board feet net (buy 6 for waste and mitres).

## Build sequence

1. **Mill and rabbet.** Joint and plane the rails to ¾″. Rip the frame rails to 1″ and the base rails to 2″. Cut the ⅜″ × ½″ rabbet in the inside lower edge of each frame rail on the table saw (two passes) or router table.
2. **Mitre and spline.** Cut the four 45° mitres to length (32″ and 24″ at the long point). Dry-fit, glue the four corners on a flat table with a band clamp and check the diagonals are equal. When dry, saw a ⅛″ spline slot across each mitre ⁷⁄₁₆″ from the outside corner (a simple mitre-spline jig on the table saw) and glue in a cherry key. A 5×30 Domino does not fit a 1″ rail without breaking into the rabbet, so the spline replaces it. The glued-in panel stiffens the corners further.
3. **Panel.** Cut the plywood to 30¹¹⁄₁₆″ × 22¹¹⁄₁₆″ and test it in the rabbet from below: it should drop in with 1/32″ each side. Finish the underside only.
4. **Fit the panel.** Glue it in with Titebond III (rabbet shoulder and edge), then add a few brads through the rabbet wall into the panel edge. Do not fill the gap with glue; the 1/32″ play is for the panel.
5. **Base.** Cut the notches in both side rails together (see the rack drawing). Join the cross rails between the side rails with two 5×30 Dominos per end, flush at the top. The front rail stands at the front end, flush with the rail ends.
6. **Hinge the board.** Lay the board face down, set the base on it, and screw the two 2″ hinges between the front rail's top and the board's low rail underside (the ⅝″ of solid rail beside the rabbet), knuckle at the front edge. The board should lift to 30° and fold flat.
7. **Prop.** Drill the ½″ rod holes ¾″ from the foot end of each arm. Screw a 1½″ hinge to the top end of each arm and to the underside of the high rail (hinge pin 23½″ up the board, near the far edge). Glue the rod through the arms. Check each stop: lift, drop the rod into the notch, board stable. Adjust the arm length if the stops fall off the notches.
8. **Finish.** Sand to 220 and apply hardwax oil or wiping varnish to the cherry, keeping it off the plywood face. Let it cure for a few days, then glue on the felt.
9. **Feet.** Stick cork or rubber feet on the underside of the base so it does not creep on a table.

## Stability

The base is as wide as the board and 27″ deep, with the prop foot about 13¾″ from the front at the steepest stop. I have not run a tipping calculation (**est.**): the weight sits over the base at every stop, but leaning on the high edge could lift the front. If it feels tippy, add weight low in the base (a ¼″ ply bottom) or set it against a wall.

## Open questions

- **(est.)** Real ½″ Baltic birch is 12 mm (about 0.47″), so the rabbet may need to be a hair shallower; measure the panel first.
- **(est.)** Felt thickness after it is compressed by the spray adhesive, which sets the lip height.
- **(chosen)** The prop is hinged to the board and rests in notches; a ratchet or ladder strut like the retail one could replace it if you want infinite tilt.
- Whether a 1″ rail looks too light for you; ¾″ would leave no rail beside a rabbet, so the next step up is 1½″ (rabbet ⅜″). Confirm the largest puzzle you plan to use; the 30″ × 22″ opening leaves ½″ per side around a 29″ × 21″ puzzle.
- Whether to add a small tray along the low edge for loose pieces; not drawn.

<!--
provenance:
  stated: puzzle size 21 x 29 in (retail box), cherry, felt face
  chosen: 1 in rail, mitre spline, rail section, rabbet, tilt stops, base size, prop geometry
  est.: panel thickness, felt thickness
  generator: tools/woodworking/puzzle_easel_drawings.py
  source: user photo of a "Professor Puzzle" felt-backed tilting wooden puzzle easel (not reproduced)
-->
