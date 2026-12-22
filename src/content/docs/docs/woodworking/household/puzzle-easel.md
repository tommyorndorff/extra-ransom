---
title: Tilting Jigsaw Puzzle Easel (Cherry)
sidebar:
  order: 38
---

A **proposed** gift: a tilting, felt-faced easel for jigsaw puzzles up to **21″ × 29″** (about 54 × 74 cm), after the retail "puzzle easel" with a wooden frame and a felt board. A cherry frame holds a plywood panel covered in felt. The board hinges at its low edge on a shallow cherry base and a prop holds it at **15°, 22½° or 30°**. Folded, it lies flat for storage, and the base doubles as a **tray box**: a felted plywood floor under the board holds shallow trays of sorted pieces.

Labels: **(stated)** from the brief or the retail box, **(chosen)** a design decision, **(derived)** worked out so the numbers close, **(est.)** a guess to confirm on a dry fit. The mechanism is my own design, read from the box photo and not from a teardown, so the first build is a prototype: check the prop geometry with cardboard before cutting cherry.

**Printable bench sheet:** [puzzle-easel-bench.pdf](/static/woodworking/puzzle-easel-bench.pdf) (cut list, numbers, drawings, build steps as a checklist, felt, tray storage, printed cheeks, stability and open questions).

## Drawings

[![Side elevation at three tilt stops](/static/woodworking/puzzle-easel-side.svg?v=20261225)](/static/woodworking/puzzle-easel-side.svg?v=20261225)

[![Plan of the board, with the puzzle outlined](/static/woodworking/puzzle-easel-plan.svg?v=20261223)](/static/woodworking/puzzle-easel-plan.svg?v=20261223)

[![Section through a frame rail: rabbet, panel, felt, lip](/static/woodworking/puzzle-easel-rail-section.svg)](/static/woodworking/puzzle-easel-rail-section.svg)

[![Mitred corner with a spline](/static/woodworking/puzzle-easel-corner.svg)](/static/woodworking/puzzle-easel-corner.svg)

[![Base side rail with a printed rack block screwed to its inside face, carrying the three rod notches](/static/woodworking/puzzle-easel-rack.svg?v=20261224)](/static/woodworking/puzzle-easel-rack.svg?v=20261224)

[![Section across the base: rabbeted plywood bottom, felt, trays and folded prop arms](/static/woodworking/puzzle-easel-base-section.svg?v=20261224)](/static/woodworking/puzzle-easel-base-section.svg?v=20261224)

[![Side section of the easel open at 30°: prop arm, oak dowel in its printed notch, felted bottom and trays](/static/woodworking/puzzle-easel-open-section.svg?v=20261224)](/static/woodworking/puzzle-easel-open-section.svg?v=20261224)

[![Perspective: in use at 30°, and opened with the board up to show the trays](/static/woodworking/puzzle-easel-open-perspective.svg?v=20261224)](/static/woodworking/puzzle-easel-open-perspective.svg?v=20261224)

[![Pivot knuckle: brass pin through two cheeks and the arm's tongue](/static/woodworking/puzzle-easel-pivot.svg?v=20261223)](/static/woodworking/puzzle-easel-pivot.svg?v=20261223)

Where the pins go, measured from the board's outside edges: **1 15/16″** in from each side edge and **22¾″** up from the low edge's outside face (**1¼″** down from the high edge), with the cheeks, screws and folded arm to scale. Regenerate with `python3 tools/woodworking/puzzle_easel_pin_plan.py`.

[![Underside plan of the board: the pivot pins 1 15/16″ in from each side edge and 22¾″ up from the low edge, with a to-scale corner detail of the cheeks, screws and folded arm](/static/woodworking/puzzle-easel-pin-plan.svg?v=20261221)](/static/woodworking/puzzle-easel-pin-plan.svg?v=20261221)

[![Lid stay: a brass chain each side stops the board at 100°](/static/woodworking/puzzle-easel-stay.svg?v=20261223)](/static/woodworking/puzzle-easel-stay.svg?v=20261223)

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
| Base | 32″ wide × 24″ deep × 2″ tall, all ¾″ rails **(chosen)** |
| Base rabbet (underside, inner edge) | ⅜″ wide × ¼″ deep, routed after glue-up, leaving ⅜″ of full-thickness rail outside it **(chosen)** |
| Base bottom | ¼″ Baltic birch, 31³⁄₁₆″ × 23³⁄₁₆″ (1/16″ play), flush with the rail bottoms, ¹⁄₁₆″ felt on top **(derived)** |
| Tray floor | 30½″ × 22½″ between the rails; 1¹¹⁄₁₆″ from the felt to the closed board **(derived)** |
| Clear under a folded arm | ¹⁵⁄₁₆″ (2″ − ⁵⁄₁₆″ floor − ¾″ arm), so ¾″ trays leave ³⁄₁₆″; a rack block's bottom is 1⅛″ above the table, 1/16″ over a ¾″ tray **(est.)** |
| Tilt stops | 15°, 22½°, 30° **(chosen)** |
| Far edge height (base included) | 8³⁄₁₆″, 11³⁄₁₆″, 14″ **(derived)** |
| Prop | pivot pin 22¾″ up the board and ⅜″ below its underside, pin-to-rod 11¾″; the arm turns about 40° from folded at the top stop **(chosen)** |
| Pivot | 3/16″ brass pin through two ⅜″ cherry cheeks, glued and screwed (two #6 each) to the underside, and the arm's ⅜″ tongue (1/32″ clear each side) **(chosen)** |
| Lid stay | a chain each side stops the board at 100°, 12¼″ eye to eye with the eyes 8″ from the hinge line **(chosen)** |
| Folded rod | lies 11″ from the front; its ends rest in pockets in the printed rack blocks, so the arms fold inboard of the blocks **(derived)** |
| Foot rod | store-bought ⅜″ oak dowel, 30⅜″ (1/16″ short of each rail), epoxied through both arms; its ends rest ⁵⁄₁₆″ on the blocks **(chosen)** |
| Rack blocks | one printed block (PETG) on the **inside** face of each base side rail, flush with its top, 10⅛″ to 16¾″ from the front, 6⅝″ × ⅞″ × ⅜″ (168 × 22 × 9.5 mm), carrying the three notches and the folded-rod pocket; two #6 × 1″ screws driven sideways through it into the rail **(chosen)** |
| Rod notches from the front | 11¹¹⁄₁₆″, 12⅞″, 15⅞″ **(derived)** |

The prop leans toward the hinge, so the board's weight pushes the rod forward into the **front wall** of its notch. A half-round notch as deep as the rod's radius holds at any lean up to horizontal. The drawing script asserts that the notches clear the rod, the prop reaches the top stop, the mitre spline stays clear of the rabbet, the pivot block sits inside the arm's width, and the board does not overhang the base.

## The felt

The face is what stops the puzzle sliding, so test it before you commit.

**Recommended: wool-blend felt, 1.5–3 mm (about ¹⁄₁₆″–⅛″), light-to-mid gray.** Buy by the yard from a fabric store (it usually comes 60–72″ wide, so 1½ yd covers the 22½″ × 30½″ face and the 22½″ × 30½″ base floor with room to trim). Wool fibre grips the paper back of puzzle pieces and does not build static. Gray or sage reads well behind most puzzle colours; the retail easel uses a pale gray.

| Option | Grip | Notes |
|---|---|---|
| Wool-blend felt (≥ 20% wool), 1.5–3 mm | Best | Sheds a little at first; vacuum once. Recommended. |
| 100% polyester / acrylic craft felt | Good | Cheapest and easiest to find in big sheets, but it can pill and hold static. Fine for a first try. |
| Suede-effect microfibre fabric | Good | Thin, so the lip stays tall; slightly slick when new. |
| Cork sheet, ¹⁄₃₂″–¹⁄₁₆″ | Fair | Grippy but pieces ride on its texture, and dark cork hides dark puzzle edges. |
| Rubber or "grip" shelf liner | Very high | Too grippy to slide a piece into place; skip. |

My ranking is general experience, not a measurement. **Test:** glue a scrap of each candidate to a piece of ½″ ply, prop it at 30°, and lay a few pieces from a puzzle you have on it. If pieces creep at 30° keep the stops at 15° and 22½° and drop the 30° notch. The lip only has to stop a piece that was going to slide anyway.

**Gluing.** Finish the cherry and the panel's underside first. Bond the felt after the frame is assembled so oil never touches it. Use an aerosol contact adhesive (3M Super 77 or Spray 90 class), spraying both the panel and the back of the felt, smoothing from the centre out. Cut the felt about ⅛″ oversize, stick it down, then trim flush against the lip with a fresh razor blade. Keep the glue off the cherry. A felt that bubbles can be lifted and re-stuck; PVA glue is slow and wrinkles it.

## Tray storage

With the board closed, the folded prop uses only the top ¾″ of the base: two arms 1½″ × ¾″ just inboard of the rack blocks and the oak foot rod across between them. Below that the 2″ base is empty, so it gets a floor. A ¼″ plywood bottom sits in a rabbet around the inside bottom edge of the four rails and carries a ¹⁄₁₆″ felt, so trays stay put.

- **Trays:** about ¾″ tall. Four across by three deep fit the floor as twelve 7½″ × 7⅜″ printed trays (30″ × 22⅛″ of the 30½″ × 22½″ floor; see Printed trays), or any mix of shallow sorting trays. Each is 190 mm, so it prints on a 256 mm Bambu P1S bed; the earlier 10″ trays were 254 mm, too tight to print. The folded arms leave ¹⁵⁄₁₆″ above the felt, so trays up to ¹³⁄₁₆″ fit with a hair to spare, but the rack blocks hang only ¹³⁄₁₆″ above it along each rail, so a ¾″ tray clears them by 1/16″ and a deeper one will not slide under; anything deeper needs a deeper base: 1″ trays want 2¼″ rails, which lifts every far-edge height by ¼″.
- **Loading:** lift the board well past the top stop (past vertical the folded prop stays against it, and a chain each side stops it at 100°) and set the trays in from above, sliding the two outer trays in under the rack blocks (each block hangs ⅜″ in from its rail, over the outer ⅛″ of the end trays; the 7½″ trays leave ¼″ to each rail). Clear the puzzle first. With the board down, the closed base hides them.
- **Weight:** the bottom is about 4 lb of plywood low in the base **(est.)**, which is the cure proposed under Stability.

## Printed trays

Twelve identical open trays, **7½″ × 7⅜″ × ¾″** (190.5 × 187.3 × 19.1 mm), each with 2.4 mm walls fluted on the outside (vertical half-round grooves 0.9 mm deep at 5½ mm pitch, starting 2½ mm above the bed so the base stays plain), a 1.2 mm floor, 8 mm outside corners and a thumb scoop in one wall so a fingertip can sweep pieces out. They print flat, open side up, with no supports, and the generator asserts that one fits a **Bambu P1S** bed (256 × 256 mm) with 6 mm free on every side, which leaves 54 mm to spare. A tray is about 70 cm³, so all twelve are about 1.1 kg of PETG **(est.)**, and PLA is fine too. [puzzle_easel_tray.stl](/static/woodworking-3d/puzzle_easel_tray.stl)

- **Plain version:** [puzzle_easel_tray_plain.stl](/static/woodworking-3d/puzzle_easel_tray_plain.stl) is the same tray with no flutes and 1.6 mm walls (four perimeters), so it prints faster and uses about 10% less plastic (63 cm³, about 965 g for twelve **(est.)**). Same size, scoop and fit, so the two can be mixed in one base.
- **Size:** `TRAY_W`, `TRAY_D`, `TRAY_H` and the 4 × 3 grid live in `tools/woodworking/puzzle_easel_drawings.py`; `public/static/woodworking-3d/generate_puzzle_easel_stls.py` imports them. Change them there and re-run both scripts. The depth is ⅛″ under the width so three rows leave a little slack in the 22½″ floor.
- **Print:** 0.2 mm layers, six perimeters, 10% infill (the floor is solid anyway), no brim needed. Print one first and check it against the felt and under a rack block before running the rest.
- **Fit:** the ¾″ height is set by the rack blocks (a tray clears them by 1/16″) and the folded arms (¹⁄₈″ to spare), so do not make a tray taller without deepening the base.

## Printed pivot cheeks (optional)

<img src="/static/woodworking-3d/previews/puzzle_easel_cheek.png" width="200" align="right">

The four pivot cheeks can be printed instead of cut from cherry, and a printed spacer makes setting them easy. The rack blocks that the foot rod seats in are always printed (see Printed rack blocks below).

| Part | Qty | File |
|---|---|---|
| Cheek, 1 9/16″ × ¾″ × ⅜″ (39.7 × 19.05 × 9.5 mm): 5.0 mm pin hole, flat tail with two teardrop 3.8 mm #6 clearance holes | 4 | [`puzzle_easel_cheek.stl`](/static/woodworking-3d/puzzle_easel_cheek.stl) |
| Setting spacer, same outline, 7⁄16″ (11.1 mm) thick; a jig, not part of the easel | 1 | [`puzzle_easel_pivot_spacer.stl`](/static/woodworking-3d/puzzle_easel_pivot_spacer.stl) |

Source [`generate_puzzle_easel_stls.py`](/static/woodworking-3d/generate_puzzle_easel_stls.py); it imports the pivot dimensions from the drawing script (so it needs the repo layout) and checks the meshes are watertight. Print each part flat with the pin hole vertical: no overhangs, no supports. **PETG** (or ASA), 0.2 mm layers, **100 % infill** and at least 5 walls, so the part is solid. Four cheeks weigh about 22 g (**est.**). The load on a cheek runs along the underside, in the plane of the layers, which is the strong direction. The screw holes run sideways in the print, so they are teardrops and need no supports; leave them as printed and drive the screws into pilot holes in the board.

**Bonding is the weak point (est.).** Sand each cheek's flat top with 120 grit, wipe it with alcohol and use epoxy, not PVA or CA. PETG takes epoxy less well than PLA or ABS, but PLA creeps under a steady load and softens in a hot car, so I would still print PETG or ASA with a roughened face. The screws back the epoxy up, so a printed cheek is held twice. Nothing here is tested: shear-test a printed cheek on scrap plywood before gluing any to the board, and print one cheek first to check the pin fits its hole.

**Setting with the spacer.** Wax the 3/16″ pin. Thread a cheek, the spacer and a cheek onto it, flat faces up, and spread epoxy on the two flat tops. Press the stack on the underside with the pin 22¾″ up the board, clamp lightly and let it cure. Slide the pin and spacer out. The cheeks end up 7⁄16″ apart with their holes in line, ready for the arm's tongue.

## Printed rack blocks

<img src="/static/woodworking-3d/previews/puzzle_easel_rack_block_right.png" width="260" align="right">

The foot rod is a store-bought ⅜″ oak dowel, so the notches it seats in are printed rather than cut in cherry. One thin block is screwed to the **inside** face of each base side rail, flush with the rail's top, like a cleat; it carries the three half-round notches (15°, 22½°, 30°) and the pocket where the rod's end rests when the board is down. The cherry rail stays a plain ¾″ × 2″ stick with no rebate, and the prop arms fold inboard of the blocks.

| Part | Qty | File |
|---|---|---|
| Rack block, right-hand rail: 6⅝″ × ⅞″ × ⅜″ (168 × 22 × 9.5 mm), three ⅜″ half-round notches and a folded-rod pocket, all cut right through its thickness, two countersunk #6 holes through its thickness | 1 | [`puzzle_easel_rack_block_right.stl`](/static/woodworking-3d/puzzle_easel_rack_block_right.stl) |
| The same, mirrored for the left-hand rail | 1 | [`puzzle_easel_rack_block_left.stl`](/static/woodworking-3d/puzzle_easel_rack_block_left.stl) |

Size is set by three things: ⅞″ tall is the folded-rod pocket (⅝″) plus ¼″ of plastic under it; ⅜″ thick leaves the rod ⁵⁄₁₆″ to rest on and a countersink with a wall behind it; and the ends are ⅝″ past the pocket and the 30° notch, enough for a screw and its head. That is 6⅝″ × ⅞″ × ⅜″ against the earlier rebated block's 7¼″ × 1¼″ × ¾″, about a third of the plastic.

The preview shows the block as installed (inside face toward you); the inside-face edges at the ends and top are rounded to 2 mm and the notch rims chamfered 1 mm, so it is easy on the hand. The back face and the top stay square so the block seats flush against the rail and lines up with its top. **Print each block lying on its back face** (as exported, 168 × 22 mm on the bed, ⅜″ high): the notches, the pocket and the screw holes then stand vertical, so no overhangs and no supports. **PETG** (or ASA), 0.2 mm layers, **100 % infill**, at least 5 walls; about 41 g each (**est.**). The notches and pocket are cut 0.3 mm over the dowel's diameter so a real dowel (often a few thousandths under or over ⅜″) turns freely; check the fit with a scrap of your dowel before screwing anything down. The dowel presses down and along the rail, in the plane of the layers when printed this way, which is the strong direction. Same generator as the cheeks.

**Fitting.** Clamp both rails together, face to face, and mark the block's ends 10⅛″ and 16¾″ from the front so the two blocks match. Hold each block against its rail's inside face with its top flush, and drill 3/32″ pilots 5/8″ deep through the two holes at mid-height (⁷⁄₁₆″ below the top), then drive the two #6 × 1″ flat-head screws: ⅜″ through the block and ⁵⁄₈″ into the ¾″ rail, which leaves ⅛″ before the outer face. The screws only locate the block, so no epoxy is needed (a dab of CA on the back face keeps it from creeping while you drill). The rails' Domino joints sit at their ends, well clear. Screw the blocks on after the finish. **Nothing here is tested:** print one block first, set the dowel in all three notches and the pocket, and check the stops and the arms' clearance (1/16″ each side of the arms) before fitting the second.

## Cut list

Cherry, 4/4 planed to ¾″ unless noted.

| Part | Qty | T × W × L | Notes |
|---|---|---|---|
| Board long rail | 2 | ¾ × 1 × 32 | long point of the mitre; rabbet the inside lower edge before mitring |
| Board short rail | 2 | ¾ × 1 × 24 | same |
| Base side rail | 2 | ¾ × 2 × 24 | plain; the printed rack block screws to the top of its inside face (10⅛″ to 16¾″ from the front) |
| Base back cross rail | 1 | ¾ × 2 × 30½ | one 5×30 Domino per end, centred in the 2″ height (a second would reach the bottom rabbet) |
| Base front cross rail | 1 | ¾ × 2 × 30½ | same; its ¾″ top takes a narrow hinge leaf |
| Prop arm | 2 | ¾ × 1½ × 12⅞ | cut 13¼″, trim at the dry fit; the top end is thinned to a ⅜″ tongue and rounded (build step 8) |
| Pivot cheek | 4 | ⅜ × ¾ × 1 9/16 | cherry, flat on top, rounded about the pin hole with a flat tail, two #6 clearance holes (0.15″) through the tail, resawn from an offcut; or print them (see Printed pivot cheeks) |
| Pivot pin | 2 | 3/16 dia × 1¼ | brass rod |
| Cheek screw | 8 | #6 × ⅝ | pan head, brass or stainless; 3/32″ pilots in the panel |
| Lid stay chain | 2 | 12¼ long | brass chain, each with two #6 screw eyes (4) on the outside faces of the side rails, 8″ from the hinge line |
| Panel | 1 | ½ × 30¹¹⁄₁₆ × 22¹¹⁄₁₆ | Baltic birch; buy a 24″ × 48″ cut |
| Base bottom | 1 | ¼ × 31³⁄₁₆ × 23³⁄₁₆ | Baltic birch; the same 24″ × 48″ cut as the panel will do |
| Foot rod | 1 | ⅜ dia × 30⅜ | store-bought oak dowel (a 36″ length); saw to length, sand the ends smooth |
| Rack block | 2 | ⅜ × ⅞ × 6⅝ | printed, one left and one right (see Printed rack blocks); each screws to the inside face of a base side rail, flush with its top |
| Rack block screw | 4 | #6 × 1 | flat head, countersunk into the block; 3/32″ pilots, 5/8″ deep, in the rail |

Hardware: four **1″ broad** (square, about 1″ × 1″ open) butt hinges for the board, brass or stainless (a 4-pack of the Reliabilt 1″ broad interior hinge is the size I checked); the prop uses no hinges, only the 3/16″ brass pins above. Each leaf is about ½″ wide **(est.)**, inside the **5⁄8″** that fits the ¾″ base rail and the ⅝″ of full-thickness rail beside the rabbet. Use **#4 × ½″ steel or stainless screws** (the soft plated ones in the pack can snap in cherry) and drill pilots; run each screw in once and back it out before the final fit. Four hinges give the same 4″ of knuckle as two 2″ hinges, and there is no single hinge to take a knock. Also a spline key (scrap cherry or walnut); ½″ brads; four ⅜″ self-adhesive rubber bumpers. Felt, 1½ yd of 60″ stock (the board face and the base floor), and spray adhesive as above.

Lumber: all 4/4 now, about 3 board feet net (buy 6 for waste and mitres).

## Build sequence

1. **Mill and rabbet.** Joint and plane the rails to ¾″. Rip the frame rails to 1″ and the base rails to 2″. Cut the ⅜″ × ½″ rabbet in the inside lower edge of each frame rail on the table saw (two passes) or router table.
2. **Mitre and spline.** Cut the four 45° mitres to length (32″ and 24″ at the long point). Dry-fit, glue the four corners on a flat table with a band clamp and check the diagonals are equal. When dry, saw a ⅛″ spline slot across each mitre ⁷⁄₁₆″ from the outside corner (a simple mitre-spline jig on the table saw) and glue in a cherry key. A 5×30 Domino does not fit a 1″ rail without breaking into the rabbet, so the spline replaces it. The glued-in panel stiffens the corners further.
3. **Panel.** Cut the plywood to 30¹¹⁄₁₆″ × 22¹¹⁄₁₆″ and test it in the rabbet from below: it should drop in with 1/32″ each side. Finish the underside only.
4. **Fit the panel.** Glue it in with Titebond III (rabbet shoulder and edge), then add a few brads through the rabbet wall into the panel edge. Do not fill the gap with glue; the 1/32″ play is for the panel.
5. **Base.** Join the cross rails between the side rails with one 5×30 Domino per end, centred in the 2″ height and flush at the top. A second Domino would not fit above the bottom rabbet, and the glued-in plywood bottom takes over the racking strength. The front rail stands at the front end, flush with the rail ends. The rack blocks go on after the finish (step 9): print the two blocks (see Printed rack blocks) now so you can test the dowel in them.
6. **Base bottom.** With the base glued up, rout a ⅜″ × ¼″ rabbet around the inside of the bottom edge with a bearing rabbeting bit (the router rides the rail faces and stops inside the corners, so nothing shows at the rail ends). Square the corners with a chisel, or round the panel's corners to the bit. Cut the ¼″ plywood to 31³⁄₁₆″ × 23³⁄₁₆″ and test it from below: it should drop in flush with 1/32″ each side. Leave it out until the finish is on.
7. **Hinge the board.** Lay the board face down, set the base on it, and screw the four 1″ hinges between the front rail's top and the board's low rail underside (the ⅝″ of solid rail beside the rabbet), knuckle at the front edge. Centre two of them 3″ in from each end and the other two evenly between (about 11⅔″ and 20⅓″ from either end of the 32″ edge), and mark all four from one straightedge so the knuckles line up. The board should lift to 30° and fold flat.
8. **Prop.** Drill the ⅜″ rod holes ¾″ from the foot end of each arm. At the top end, cut a ⅜″ tongue 1½″ long (rabbet both faces, two passes), round it to a ⅜″ radius about the pin hole, and drill the 3/16″ pin hole ⅜″ from the end, reamed 1/64″ oversize. Cut the ⅜″ oak dowel to 30⅜″, sand its ends smooth and epoxy it through the arms (no need to rough it). Stack the four cheeks and drill their pin holes together, then round them about the hole. Drill each cheek's two #6 clearance holes (0.15″) through the tail, 0.55″ and 0.95″ behind the pin. Set each arm on the underside of the panel with its outer face 1³⁄₁₆″ in from the board's outside edge (⅜″ rack block, ¹⁄₁₆″ clear, ¾″ rail) and its pin centre 22¾″ up the board and a paper shim either side of the tongue; spread epoxy on a cheek's flat face, set it, mark through its holes, lift it, drill 3/32″ pilots ¼″ deep into the panel, then glue and screw it down (#6 × ⅝″), tail toward the low edge. Do the second cheek the same way. Epoxy a pin into the two cheeks and leave it free in the tongue. With printed cheeks, set each pair with the spacer instead of paper shims, as above, then slide the arm in. Fit the lid stays: screw an eye into the outside face of each board side rail and each base side rail, 8″ from the hinge line, and hang a 12¼″ chain between them, trimming it so the board stops at 100°. Check each stop: lift, drop the rod into the notch, board stable. Adjust the arm length if the stops fall off the notches.
9. **Finish.** Sand to 220 and apply hardwax oil or wiping varnish to the cherry and to the underside of both plywood panels, keeping it off their felt faces. Let it cure for a few days. Glue the base bottom into its rabbet (Titebond III on the shoulder and edge, weights on top, no brads), then glue on both felts. Screw the two rack blocks to the inside faces of the base side rails (see Printed rack blocks) and drop the rod into each notch to check the three stops.
10. **Feet.** Stick a ⅜″ rubber bumper on the rail ledge at each corner of the base underside, so the plywood hangs clear of the table and the easel does not creep.

## Stability

The base is as wide as the board and as deep (24″), and the board hinges at the base's front edge, so the whole easel's centre of mass stays 11½–12″ from the front at every stop and the table load splits about evenly front and back (about 10 lb each, 21 lb with a puzzle) **(est.)**. Rough numbers, with the board at 10 lb, the prop 1.6 lb and the base 8 lb:

| Case, puzzle on | 15° | 22½° | 30° |
|---|---|---|---|
| Push into the face at the high edge to lift the front | 249 lb | 114 lb | 68 lb |
| Horizontal shove at the top corner to tip it backward | 28 lb | 22 lb | 18 lb |
| Pull forward that lifts the board off the prop | 20 lb | 13 lb | 9 lb |

Pushing on the face presses the back down, so it does not tip in use. A horizontal shove of about 13 lb slides it on rubber bumpers before it tips; bare plywood would slide at about 5 lb of face pressure at 30°. The unstable case is the board past vertical: with the arms folded against it, the board's weight swings forward from about 130° and the empty easel can tip. The lid stay chains stop it at 100°, 10° past vertical, where the margin against tipping forward is about 3× **(est.)**; without them the board can swing on.

## Open questions

- **(est.)** Real ½″ Baltic birch is 12 mm (about 0.47″), so the rabbet may need to be a hair shallower; measure the panel first.
- **(est.)** Felt thickness after it is compressed by the spray adhesive, which sets the lip height.
- **(chosen)** The prop pivots on the board and rests in notches; a ratchet or ladder strut like the retail one could replace it if you want infinite tilt.
- Whether a 1″ rail looks too light for you; ¾″ would leave no rail beside a rabbet, so the next step up is 1½″ (rabbet ⅜″). Confirm the largest puzzle you plan to use; the 30″ × 22″ opening leaves ½″ per side around a 29″ × 21″ puzzle.
- Whether to add a small tray along the low edge for loose pieces; not drawn.
- **(est.)** Tray size and height: the limit comes from the folded arms (¾″ thick); trays up to ¹³⁄₁₆″ fit; the arm's square foot end dips to about 1.16″ above the table at the 30° stop, so a ⅞″ tray would touch it. Measure the real arms and your trays at the dry fit.
- **(est.)** The arms push on their cheeks mostly in shear along the underside toward the high edge, plus compression into the panel; it is never a pull-off load. With about 11½ lb of board and puzzle the worst stop is 15°: about 13 lb per arm (6 lb of shear per cheek), and about 35 lb per arm (17 lb per cheek) if someone also pushes 10 lb on the high edge. At 30° it is 4 lb per arm. Epoxy and two #6 screws per cheek should be ample, but shear-test a cheek (cherry or printed) on scrap plywood before gluing any to the board.
- **(est.)** The folded rod's ends rest in the pockets of the rack blocks 11″ from the front, which leaves only about 0.3″ of plastic between a pocket and the 15° notch (a printed wall, not a cherry one, so it is the stronger case). Check the pocket position and the arms' clearance with the cardboard prototype.
- **(est.)** The rod rests only ⁵⁄₁₆″ on each block, so a rod that slides sideways by more than ⁵⁄₁₆″ would drop off one side; the arms, 1/16″ clear of the blocks, hold it to well under that. Measure the real arm gap at the dry fit.
- **(est.)** The sideways screws carry the rod's push as shear on the screw and as bearing on the ⅜″ block, along the rail. About 13 lb per arm at the 15° stop is far below what two #6 screws in cherry take, but the block is printed: print one first and load it.

<!--
provenance:
  stated: puzzle size 21 x 29 in (retail box), cherry, felt face
  chosen: 1 in rail, mitre spline, rail section, rabbet, tilt stops, base size, prop geometry, pivot knuckle, base bottom and its rabbet, tray size
  est.: panel thickness, felt thickness
  chosen2: oak dowel foot rod, 3/16 brass pivot pin, printed rack blocks screwed to the rails' inside faces (after the user's photo of a printed block against a rail)
  generator: tools/woodworking/puzzle_easel_drawings.py, public/static/woodworking-3d/generate_puzzle_easel_stls.py
  source: user photo of a "Professor Puzzle" felt-backed tilting wooden puzzle easel (not reproduced)
-->
