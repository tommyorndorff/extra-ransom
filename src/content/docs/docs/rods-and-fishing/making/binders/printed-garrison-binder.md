---
title: 3D-Printed Garrison Binder
weight: 45
sidebar:
  order: 45
---

A Garrison-style rod binder built almost entirely from 3D-printed parts. It is designed but not yet built. Everything hangs from a 1×4 screwed to the front edge of the workbench, with the rod running just below bench height, as on the binder in the article's photos. The architecture follows E. Garrison's original (vertical face board, cradle with a belt gap, guide wheels and drive wheel on the face, a weight riding the belt's slack loop, and a disc-drag cord tensioner) as documented in detail on the [Garrison Binder](/docs/rods-and-fishing/making/binders/garrison-binder/) page. Read that page first; all of its tuning guidance applies directly to this build.

Every wheel runs on two 608 skateboard bearings. All bolt holes, counterbores, captive-nut pockets, and adjustment slots are printed in place. The wood needs four through-holes in the face board; the rest is wood screws.

> **Revised 2026-12-28.** The first layout could not work: the belt and cord both ran into the cradle. The binder also stood on the bench on feet; it now mounts to the bench's front edge. If you printed the earlier set, see [What changed](#what-changed).

---

## The assembled binder

True isometric views, drawn from the same solids as the STLs. Blue and orange parts are printed.

From the front, on the crank side:

[![Isometric front view of the assembled binder: a 1x4 rail on the front edge of the bench carries the face board, feed brackets and cord deck](/static/garrison-binder-3d/views/assembly-front.png?v=20261228b)](/static/garrison-binder-3d/views/assembly-front.png?v=20261228b)

From behind, looking over the bench at the cord deck:

[![Isometric rear view of the assembled binder: spool, brass take-off loop, tensioner and cord eyes on the deck](/static/garrison-binder-3d/views/assembly-rear.png?v=20261228b)](/static/garrison-binder-3d/views/assembly-rear.png?v=20261228b)

The cradle, where the belt and cord meet the rod:

[![Isometric close-up of the cradle: the belt takes one turn round the rod in the gap and the cord comes over from behind](/static/garrison-binder-3d/views/assembly-cradle.png?v=20261228b)](/static/garrison-binder-3d/views/assembly-cradle.png?v=20261228b)

---

## How it works

[![Dimensioned layout of the rail, the face board with its belt path, and the cord deck](/static/garrison-binder-3d/views/layout.svg?v=20261228b)](/static/garrison-binder-3d/views/layout.svg?v=20261228b)

Turn the crank clockwise. The drive wheel pulls the belt down from the back of the rod, round guide A. The belt then returns over guide B, down round the weight pulley, up past guide C and onto the front of the rod. The full turn of belt in the cradle gap spins the rod and walks it from left to right. The binding cord comes over the top from behind and is laid on as the rod turns.

The weight sits in the slack side of the loop, so belt pressure stays the same however fast you crank. Guide C holds the front strand about 12.5° off plumb, which meets the article's "170° or less" rule and keeps that strand off the cradle.

---

## Printed parts

All STLs are exported **already in print orientation** — import, slice, print. No supports needed on any part.

| Part | Qty | STL | Preview |
|---|---|---|---|
| Drive wheel (Ø64) | 1 | [`drive_wheel.stl`](/static/garrison-binder-3d/drive_wheel.stl) | <img src="/static/garrison-binder-3d/previews/drive_wheel.png" width="110"> |
| Idler wheel (Ø40) | 4 | [`idler_wheel.stl`](/static/garrison-binder-3d/idler_wheel.stl) | <img src="/static/garrison-binder-3d/previews/idler_wheel.png" width="110"> |
| Bearing spacer | 5 | [`bearing_spacer.stl`](/static/garrison-binder-3d/bearing_spacer.stl) | <img src="/static/garrison-binder-3d/previews/bearing_spacer.png" width="110"> |
| Cradle block | 2 | [`cradle_block.stl`](/static/garrison-binder-3d/cradle_block.stl) | <img src="/static/garrison-binder-3d/previews/cradle_block.png?v=20261228b" width="110"> |
| Feed bracket | 4 | [`feed_bracket.stl`](/static/garrison-binder-3d/feed_bracket.stl) | <img src="/static/garrison-binder-3d/previews/feed_bracket.png?v=20261228b" width="110"> |
| Crank arm | 1 | [`crank_arm.stl`](/static/garrison-binder-3d/crank_arm.stl) | <img src="/static/garrison-binder-3d/previews/crank_arm.png" width="110"> |
| Crank grip | 1 | [`crank_grip.stl`](/static/garrison-binder-3d/crank_grip.stl) | <img src="/static/garrison-binder-3d/previews/crank_grip.png" width="110"> |
| Weight fork plate | 2 | [`weight_hanger.stl`](/static/garrison-binder-3d/weight_hanger.stl) | <img src="/static/garrison-binder-3d/previews/weight_hanger.png?v=20261228b" width="110"> |
| Weight fork spacer | 1 | [`hanger_spacer.stl`](/static/garrison-binder-3d/hanger_spacer.stl) | <img src="/static/garrison-binder-3d/previews/hanger_spacer.png?v=20261228b" width="110"> |
| Tensioner base | 1 | [`tensioner_base.stl`](/static/garrison-binder-3d/tensioner_base.stl) | <img src="/static/garrison-binder-3d/previews/tensioner_base.png" width="110"> |
| Tensioner disc | 2 | [`tensioner_disc.stl`](/static/garrison-binder-3d/tensioner_disc.stl) | <img src="/static/garrison-binder-3d/previews/tensioner_disc.png" width="110"> |
| Tensioner knob | 1 | [`tensioner_knob.stl`](/static/garrison-binder-3d/tensioner_knob.stl) | <img src="/static/garrison-binder-3d/previews/tensioner_knob.png" width="110"> |
| Cord eye | 2 | [`cord_eye.stl`](/static/garrison-binder-3d/cord_eye.stl) | <img src="/static/garrison-binder-3d/previews/cord_eye.png?v=20261228b" width="110"> |
| Spool base | 1 | [`spool_base.stl`](/static/garrison-binder-3d/spool_base.stl) | <img src="/static/garrison-binder-3d/previews/spool_base.png?v=20261228b" width="110"> |

**Parametric source:** [`generate_binder_stls.py`](/static/garrison-binder-3d/generate_binder_stls.py). All dimensions (bearing fit, trough size, belt diameter) are parameters at the top of the script — `pip install manifold3d trimesh numpy matplotlib` and re-run to regenerate every STL for your hardware. The script validates that every mesh is watertight before export. After any change, run [`generate_binder_assembly.py`](/static/garrison-binder-3d/generate_binder_assembly.py) too: it puts the parts together, stops if anything collides or the belt or cord rubs the cradle, and redraws the pictures on this page.

### Print settings

| Setting | Value |
|---|---|
| Material | PETG (PLA acceptable for non-wheel parts) |
| Layer height | 0.2 mm |
| Perimeters | 4 |
| Infill | 40% (wheels and cradle: 60%) |
| Supports | None |

The bearing pockets are sized at Ø22.15 for a light press fit. Print one idler first and test: if the bearing falls out, reduce `POCKET_D` to 22.05 and regenerate; if it won't seat with firm thumb pressure, raise it to 22.25.

---

## Hardware

| Item | Qty | Used for |
|---|---|---|
| 608-2RS bearings (8×22×7) | 10 | 2 per wheel |
| M8 × 60 bolts + nyloc nuts | 4 | drive + 3 guide wheel axles (through board) |
| M8 × 50 bolt + nyloc nut | 1 | weight-pulley axle (through both fork plates) |
| M8 × 80 bolt | 1 | spool peg (head captive under the spool base) |
| M8 washers | 14 | axle stacks |
| M5 × 45 bolt + hex nut | 1 | tensioner stack |
| M5 × 50 bolts + nyloc nuts | 2 | crank handle (grip spins on shank); weight-fork cross bolt |
| M4 × 25 screws | 2 | crank arm → drive wheel (self-tap into printed pilots) |
| #8 × 3/4" pan-head wood screws | 9 | cord eyes (4), tensioner (2), spool base (3) |
| #8 × 1" pan-head wood screws | 12 | feed brackets to rail |
| #8 × 1¼" pan-head wood screws | 11 | cradle blocks (4), face board to rail (4), deck to rail (3) |
| #10 × 2½" wood screws | 4 | rail to bench |
| Compression spring ~Ø10 × 15 | 1 | tensioner (smooth drag adjustment) |
| 1×4 rail, 1200 mm (4 ft) | 1 | really ¾" × 3½" (19 × 89 mm); straight and flat |
| Face board: 300 × 300 × 18 mm ply | 1 | hangs from the rail |
| Cord deck: 290 × 130 × 12 mm ply | 1 | carries the spool, tensioner and eyes |
| 1/8" brass rod, ~300 mm | 1 | springy take-off loop above the spool |
| 1/8" hollow-braid line | 2 m | drive belt, about 1.2 m round (braided, **not** twisted) |
| Rodmaker's binding cord | 1 spool | |
| Small jar + hardware | 1 | weight, 450–680 g (1–1.5 lb per the article) |

---

## Drilling plan

The [layout drawing](#how-it-works) shows all of these. Face board, 300 × 300, measured (from its left edge, **down** from its top edge) and seen from the front:

| Hole | Position | Size | For |
|---|---|---|---|
| Drive wheel | (240, 140) | Ø8.5 | M8 axle |
| Guide A | (127.5, 190) | Ø8.5 | M8 axle: brings the rear strand straight down out of the gap and turns it to the drive wheel |
| Guide B | (127.5, 255) | Ø8.5 | M8 axle: turns the belt down to the weight |
| Guide C | (86, 175) | Ø8.5 | M8 axle: sets the front strand's lean |
| Cradle screws | (89.5 and 130.5, 36 and 52) | pilot | #8 × 1¼" |
| Board to rail | (20 and 280, 20 and 70) | clearance | #8 × 1¼" |

Rail, measured from its left end: face board from 490 to 790; feed brackets centred at 40, 260, 910 and 1150; bench screws at 90, 440, 690 and 1050, 19 mm down from the top edge.

---

## Assembly

### 1. Rail

Screw the 1×4 to the bench's front edge with its **top edge flush with the bench top**. The bench needs a square, solid front edge at least 38 mm thick, with 1200 mm clear of vises. Drive all four screws now: the one at 690 mm ends up behind the face board. Taking them out later removes the whole binder from the bench.

Leave the face board off until its wheels are on, so you can reach the bolt heads behind it.

### 2. Wheels

Press two 608 bearings into each wheel with a vise or thumb pressure. Drop a printed spacer between them (it clamps between the inner races so the nyloc can be fully torqued without binding the wheel).

Axle stack, back to front: bolt head (behind the board) → washer → board → washer → bearing/wheel/bearing → washer → nyloc. Torque the nut fully — the spacer takes the clamp load and the wheel spins free.

Fasten the crank arm to the drive wheel face with two M4 × 25 screws — they self-tap into the printed pilot holes (any two opposite pilots) and stop inside the wheel, so nothing protrudes from the back face spinning next to the board. Then bolt the grip to the arm end with the M5 — nyloc snug but the grip must spin.

Screw the face board to the front of the rail, top edges level, left edge at 490 mm. The axle holes all fall below the rail, and the rail's thickness keeps the bolt heads clear of the bench.

### 3. Cradle

Screw the two cradle blocks flat to the face board, one each side of the gap, with two #8 × 1¼" screws each. The slots give ±4.5 mm of slide per block: start with an **11 mm gap**, and put the tops of the front lips 1 mm below the board's top edge. One full turn puts two strands side by side in the gap, and the front one leans, so the 1/8" belt needs about 10 mm. That is wider than the article's 3/16–1/4"; see [Open questions](#open-questions). The front of each block is cut back at 45° under the trough so the leaning strand clears it.

The trough axis sits 12 mm in front of the board face — the same plane as the wheel grooves. This is by design; don't shim it.

### 4. Drive belt

Make a knotless loop from the braided line (this is the same splice described in the [Garrison Binder](/docs/rods-and-fishing/making/binders/garrison-binder/) article):

1. Thread one end 50 mm into the eye of a large needle.
2. Push the needle into the hollow braided core of the other end, run it 40 mm inside, and out.
3. Pull the tail through until the free end disappears into the splice; stitch across it twice.

Route, starting at the **front** of the rod: up the front, over the top, down the back, under, and up over the top once more → down the back of the rod → left side of guide A → under it → over the top of the drive wheel and round → over guide B → down round the weight pulley → up the left side of guide C → back to the front of the rod. The turns step from left to right.

The strand to guide C must be the one in front of the rod: only the front of the cradle is cut back. Splice the loop to length *in place*, about 1210 mm round, so the weight pulley hangs about 90 mm below the board.

**Weight fork:** one plate each side of the pulley on the M8 × 50, with a washer between the wheel and each plate. The M5 × 50 goes through the bottom holes with the waisted spacer between the plates. Hang the jar's wire loop in the waist, directly under the belt.

### 5. Cord deck

Screw the deck to the rail's top edge, its front edge level with the **back** of the face board and its left end at 300 mm on the rail. The rest of it lies on the bench top. Pilot the rail's edge first so it doesn't split. Positions on the deck are (from its left end, back from its front edge):

- **Eyes 1 and 2**: centred at (145, 8) and (240, 8).
- **Tensioner**: laid flat, bolt at (195, 19), knob on top.
- **Spool base**: peg at (60, 80), brass-rod boss to the left. Push the M8 × 80 up through it before screwing it down.
- **Take-off loop**: stand the 1/8" brass rod in the boss, bend it over above the spool and turn a small loop in the end, about 235 mm above the bench top and centred over the peg.

Stand the spool on the peg. The cord lifts off the top of the spool → brass loop → eye 1 → between the discs, passing **behind** the tensioner bolt → eye 2 → over the edge of the face board to the rod. Passing behind the bolt keeps it from sliding out of the discs. It meets the rod at about 45°, from behind and from the in-feed side, as the article asks.

Tensioner stack on the M5 bolt: captive head in base → base → disc → **cord** → disc → spring → knob (captive nut, **pocket facing the spring**). The knob compresses the spring for fine, stable drag.

### 6. Feed brackets

Screw the four brackets to the front of the rail, two each side of the board, tops level with the rail's top edge. Leave the screws just loose, lay a straight dowel through all four and the cradle, and slide each bracket in its slots until the dowel touches every trough bottom. Then tighten. The troughs are 1¾" across, as in the article, and sit in line with the cradle.

---

## Tuning

All of the [Garrison Binder](/docs/rods-and-fishing/making/binders/garrison-binder/) tuning advice applies. The short version:

- **Weight**: start at ~450 g (1 lb). More is not better — if the rod drags in the cradle or the corners chip, remove weight.
- **Cord tension**: must be *less* than the belt weight. The weight hangs on two strands, so each carries only about half of it (derived); treat half the jar's weight as the target and the article's test as the upper limit. Test per the article — tie a loop in the cord and hang the weight on it; the weight should pull cord off the spool easily. Too much cord tension twists the rod on the first pass.
- **Spool take-off drag**: the spool stands still and the cord comes off its end, so there is no turning spool to add hidden tension. The springy brass loop takes up any snags, as in the article.
- **Belt clearance**: if the front strand rubs the left cradle block, widen the gap. The belt leaving the rod should angle away and never scrape.
- **Bind twice**, turning the section end for end for the second pass. Always crank clockwise: the cord has to come from the in-feed side. Both passes wrap the same way round; a second wrap that crosses the first needs the belt turn reversed, and this cradle isn't relieved for that.

---

## What changed

The first version (before 2026-12-28) had these faults, found by placing the parts at the page's own coordinates:

| Fault | Fix |
|---|---|
| The belt ran into the right cradle block on both strands. The old guide 3 could only bring its strand up 27 mm to the right of the gap | Wheels rearranged to the layout in the article's photos; cradle relief deepened; thinner belt and wider gap |
| Eye 2 overlapped the left cradle block, which also stood in the cord's way | Cord now comes from a deck behind the board |
| The crank grip hit the tensioner knob | Tensioner moved to the cord deck; 25 mm of knuckle room checked all round the crank |
| The spool brackets, screwed flat to the board, could not hold an axle between them | Spool stands on a peg under a brass take-off loop |
| The board stood on the bench on feet, its plank blocked the weight loop, and the feed stands stood on air | Everything screws to a 1×4 on the bench's front edge |
| The weight hung 17 mm off the belt line, which tipped the pulley | Two-plate fork with the jar hung in the belt plane |

**If you printed the earlier set**, reprint the cradle blocks (2) and weight fork plates (2), and add the fork spacer, spool base, cord eyes (2) and feed brackets (4). The wheels, bearing spacers, crank and tensioner are unchanged. The old feed heads and bases, board feet, cord guides and spool brackets are not used.

---

## Open questions

- **Gap and wrap spacing.** The article says the gap sets the spacing of the cord wraps and uses 3/16–1/4". This one starts at 11 mm because of the thick printed blocks and the full turn of belt. Try it on a scrap section, then close the gap until the belt just clears.
- **Belt grip.** The 1/8" belt has not been tried in these grooves. If it slips on the drive wheel, add a little weight before changing anything else.
- **Cord wear.** The cord may cut into the printed eyes in time. A ceramic or steel rod guide ring glued into the eye would stop it.
- **Jar clearance.** A 75 mm jar (estimated) hangs only about 11 mm in front of the bench's front edge line. A leg, apron or drawer front that stands proud of that edge will need a slimmer weight.
- **Spool size** (60 × 110 mm) is an estimate. A taller spool needs a higher brass loop.

---

## Related

- [Garrison Binder](/docs/rods-and-fishing/making/binders/garrison-binder/) — the reference article: theory, tuning, and troubleshooting
- [Rod Binder Notes](/docs/rods-and-fishing/making/binders/rod-binder-notes/) — Smithwick binder and a gallery of other designs
- ['New' Smithwick Binder](/docs/rods-and-fishing/making/binders/new-smithwick-binder/) — my first (wooden) binder build
