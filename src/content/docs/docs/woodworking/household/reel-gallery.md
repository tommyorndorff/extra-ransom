---
title: Fly Reel Gallery
sidebar:
  order: 50
---

A **proposed** wall gallery for fly reels: a shallow, open-fronted plywood case in which **each reel hangs by its foot** from a small printed fork, face-on, so you can see every reel at a glance and the only thing that touches a reel is the part of it that already rubs inside a reel seat. **Twelve reels hang now** (two rows of six) and the third row is built empty for **eighteen**. Under the reels is a bay for **spare spools** standing on edge on felt. It hangs on a French cleat into studs, so it works on any wall. **Designed, not built.** This page replaces the earlier reel-seat rack at the same address; old links redirect here.

It is a weekend of woodworking plus printing: a half sheet of ½″ plywood, a board for the cleats, a few screws and **eighteen printed forks and eighteen label holders** from two STLs.

Labels: **(stated)** from you, a maker's page or a measured sample, **(est.)** assumed or read from a search extract, **(chosen)** a design decision, **(derived)** worked out from those.

[![Front view: two rows of six reels hanging from forks, an empty third row, and a spare-spool bay](/static/woodworking/reel-gallery-front.svg)](/static/woodworking/reel-gallery-front.svg)

## What you told me

- **About a dozen reels now, maybe a few more in five years** **(stated)**, so twelve now and room for eighteen.
- **All aluminum** **(stated)**. Aluminum doesn't tarnish like nickel silver, so **the front is left open**: a front is only a dust question, and a clear one can go on later (see *The front*).
- **No cork grips or winding checks** **(stated)**: this case is for reels and their spare spools.
- **Any wall** **(stated)**. It hangs on a French cleat into studs, like your tube rack: see *Hanging it*.
- **Hardware you buy is inches and gauge numbers**: #6, #8 and #10 screws, no metric sizes.

## Measure your reels first

The cell size comes from the biggest reel the case has to take. These are catalog figures **(est.)**, not yours. Only the foot article was read on the page; the maker and shop pages were rate-limited, so each reel figure is from a search extract: **check them against your own reels.**

| Reel | Diameter | Frame width | Weight | Source |
|---|---|---|---|---|
| Hardy Marquis LWT 2/3 to 7 | 2.58–3.47″ | not found | 3.16–4.62 oz | [Yellow Dog](https://www.yellowdogflyfishing.com/products/hardy-marquis-lwt-fly-reel-6) |
| Ross Animas 4/5, 5/6, 7/8 | 3.25 / 3.50 / 3.88″ | 0.98–1.02″ | 4.1–4.74 oz | [Feather-Craft](https://feather-craft.com/products/ross-animas-fly-reels) |
| Galvan Torque 4, 5 | 3.25 / 3.50″ | 0.85 / 0.90″ | 4.5 / 4.8 oz | [The Fly Shop](https://catalog.theflyshop.com/galvan-torque-fly-reels/), [Fin & Fire](https://www.finandfire.com/products/galvan-torque-fly-reel) |
| Galvan Torque 8, 10 | 4.00 / 4.25″ | 1.25 / 1.35″ | 7.6 / 8.2 oz | [AvidMax](https://avidmax.com/galvan-torque-fly-reel) |
| Orvis Hydros I–V | 3.1–4.25″ | not found | about 4.7–7.7 oz | [Orvis](https://www.orvis.com/p/hydros-sl-fly-reels/2fbt) (another retailer lists different diameters) |
| Nautilus CCF-X2 6/8 | 4.00″ | 1.00″ | 7.6–7.8 oz | [Yellow Dog](https://www.yellowdogflyfishing.com/products/nautilus-ccf-x2) |
| **Sage Spectrum 9/10** | **4⅜″** | **1½″** | 7⅝ oz | [Far Bank](https://farbank.com/products/sage-spectrum-910-spool) |

- **The foot.** The AFFTA standard foot is **2.50″ × 0.525″**. Seventeen measured feet ran **2.26–2.56″ long and 0.47–0.60″ wide** **(stated)**: [Global FlyFisher](https://globalflyfisher.com/node/51538) ([archive](https://web.archive.org/web/2024/https://globalflyfisher.com/node/51538)).
- **Overall depth** (drag knob to handle tip) is **not published anywhere I found**. I assumed up to **2¾″** **(est.)**: the 1½″ frame, about ½″ of knob behind it and ¾″ of handle in front. Published widths usually leave the handle and knob out.
- **Not found:** most spool-release types and separate spare-spool sizes. A spare spool is assumed no bigger than its reel **(est.)**.
- **Your rods** (from the build pages): Rod 001 is a 4 wt, Rod 003 a 5 wt and Rod 004 a 2/3 wt; Rod 005 is called a 3-wt trout spey but takes a 220–240 grain head, which its page equates to a 6–7 wt. So most cells hold 3–3.9″ reels, with about 4″ for Rod 005 **(est.)**.

**The sizing rule.** Size every cell for **a reel 4⅜″ across, 1½″ wide and 2¾″ deep overall, on a foot 2.26–2.56″ long and up to 0.60″ wide.** If your largest reel is 3.9″ or smaller, the pitch drops from 5″ to 4½″ and the case to about 28″ wide: change `PITCH` in `reel_gallery_drawings.py` and re-run it.

## How a reel hangs

A fly reel's **foot** is a flat bar joined to the frame by a short **stem**. Hung face-on, the foot lies horizontal across the top of two printed **arms**, its two ends resting on them, and the stem hangs down between the arms. A step behind and a lip in front make a **1″ pocket** that keeps the foot centred. **To take a reel off, lift it ¼″ and pull it forward over the lip.**

[![Side section of the case and the fork's pocket enlarged](/static/woodworking/reel-gallery-section.svg)](/static/woodworking/reel-gallery-section.svg)

[![The printed fork: front, side and top views](/static/woodworking/reel-gallery-fork.svg)](/static/woodworking/reel-gallery-fork.svg)

Regenerate the drawings with `python3 tools/woodworking/reel_gallery_drawings.py`.

## Numbers

| Item | Value |
|---|---|
| Case, outside | **30.94″ wide × 24.66″ tall**, **4.72″ off the wall** (¾″ cleat + ½″ back + 3½″ clear depth) **(derived)** |
| Clear inside | 30″ wide × 23.72″ tall × 3½″ deep **(derived)** |
| Columns | 6 at a **5″ pitch** (reel diameter 4⅜″ + ⅝″ between reels) **(chosen)** |
| Rows | 3 at a **6″ pitch**: 0.45″ above the arms for the foot (0.15″), its ¼″ lift and a hair, then 0.5″ of stem, 4⅜″ of reel and 0.675″ for the label under it **(derived)** |
| Capacity | **12 now, 18 with the third row**, plus **15 spool slots** at a 2″ pitch **(derived)** |
| Clear depth | **3½″** = overall reel depth 2¾″ + ¾″: the handle front stands 0.4″ short of the front **(derived)** |
| Spare-spool bay | 5¼″ clear under a ½″ shelf, so a 4⅜″ spool lifts out with room to spare **(chosen)** |
| Reel loaded weight | about 6.4 oz, a typical trout reel with line **(est.)**; a spare spool about 3 oz **(est.)** |

### The fork

| Item | Value |
|---|---|
| Plate | ¼″ thick, 2¾″ across × 1⁷⁄₁₆″ tall, lying on the back panel, with two **#6 pan-head counterbores** **(chosen)** |
| Arms | ¾″ wide, ¼″ thick, a **1¼″ gap** between them, standing 2.30″ out from the back panel **(chosen)** |
| Pocket | **1″** long, from a step 3⁄16″ high behind it to a **3⁄16″ lip** in front; centred 1.6″ out from the back panel **(chosen)** |
| Foot overlap | the shortest foot (2.26″) rests **0.505″** on each arm; the longest (2.56″) still sits inside the arms' 2¾″ **(derived)** |
| Lift | the foot rises ¼″ to clear the 3⁄16″ lip **(derived)** |
| Frame position | 0.85–2.35″ out from the back panel, so **0.6″ clear of the plate** and the knob stands 0.35″ off the back panel **(derived)** |

The drawing script **asserts** that: the stem passes the gap (up to 1.15″ **(est.)**); the shortest foot spans it with at least ⅜″ on each arm; the longest foot doesn't overhang; the pocket holds the widest foot with 0.3″ spare; the lift clears the lip; the arms (¼″) stay above the rim (stem 0.5″); the plate stops above the drag knob; the reels clear each other, the row above and the lifted foot; the label holder clears the reel above and the fork below; and the screws stay inside the plywood (below).

## Printing

[`reel_gallery_fork.stl`](/static/woodworking-3d/reel_gallery_fork.stl) · print **18** (12 now, 6 when you add the third row). [`reel_gallery_label.stl`](/static/woodworking-3d/reel_gallery_label.stl) · print **18**. Both are generated by [`generate_reel_gallery_stls.py`](/static/woodworking-3d/generate_reel_gallery_stls.py), which imports the drawing script (so it needs the repo layout), checks each is **one watertight body**, and prints the volumes.

| Setting | Value |
|---|---|
| Material | **PETG or ASA**. Not PLA: it creeps and softens in a warm garage or shop. |
| Fork orientation | on its back, the **plate flat on the bed**, the arms standing up 2.3″; no supports. The lip's inner face is a 3⁄16″ bridge. |
| Label holder | flat, recess up |
| Walls, infill, layers | 3 walls, 20% infill, 0.2 mm layers |
| Fork size and mass | 2.75 × 1.44 × 2.30″ (70 × 37 × 58 mm); about **42 g solid, about 23 g at that infill** **(est.)** |
| Label holder | 3 × ½ × ¼″; about 3 g **(est.)** |
| Filament | 18 forks and 18 holders come to about 0.5 kg at that infill, so **one 1 kg spool** is plenty **(est.)** |

**Print one fork first** and try it on **every reel you own** before printing the rest: lift each onto it, check the stem passes the gap, the foot sits level in the pocket and the reel clears the plate. If a stem is wider than 1¼″ or a foot shorter than the pocket allows, change `GAP`, `POCKET_L` or `ARM_W` in the script and regenerate.

**The label holder** is a ¼″ plate with a shallow ¹⁄₁₆″ recess for a paper label (reel, line weight and type, the date the line went on, the rod number, the spare spool), screwed under each reel with the same #6 screws as the fork. Paper is fine; you can slip a clear tape strip over it.

## The case

Plywood is **½″ maple-veneer cabinet plywood**, which is usually 15⁄32″ (0.47″). Measure yours: the script's `PLY` sets everything else. **Glue and #6 screws; no Dominos at ½″** (a 4 × 20 mortise would leave about 2 mm).

| Part | Qty | Size (T × W × L) | Material |
|---|---|---|---|
| Back | 1 | 0.47″ × 30.94″ × 24.66″ | ½″ plywood; sits behind the sides, top, bottom and shelf |
| Side | 2 | 0.47″ × 3½″ × 24.66″ | ½″ plywood |
| Top, bottom, fixed shelf | 3 | 0.47″ × 3½″ × 30″ | ½″ plywood; the shelf's top is 6.19″ up from the bottom of the case |
| Spool divider | 14 | ¼″ × 3″ × 3¼″ | ¼″ plywood; each stands in a ³⁄₁₆″ groove in the floor |
| Wall cleat | 1 | ¾″ × 1¾″ (after a 45° rip) × 30″ | hardwood; the slope faces up and out |
| Case cleat | 1 | ¾″ × 1¾″ (after a 45° rip) × 28″ | hardwood; the slope faces down and in |
| Bottom spacer | 2 | ¾″ × 1¾″ × 3½″ | hardwood or plywood scrap; keeps the case plumb |

**Yield.** The back is 24⅝″ across, so it won't come from a 24″-wide panel: use **one 4′ × 4′ half sheet** of ½″ plywood (the parts are about 1,250 in² of its 2,304). Rip the 3½″ strips first, then cut the back. Rip a ¾″ × 3½″ × 48″ hardwood board down the middle at 45°: one half is the wall cleat, the other the case cleat and the spacers.

### Marking out the back panel

Mark and fit the forks **before** you glue the back on: it is easier lying flat. Heights are up from the back's bottom edge; across is from its left edge.

| Row | Arm top (the foot rests here) | Fork plate, top to bottom | Screw holes (centres) | Label holder |
|---|---|---|---|---|
| 1 (top) | 23.74″ | 23.93″ to 22.49″ | 22.94″ | 18.28″ to 18.78″ |
| 2 | 17.74″ | 17.93″ to 16.49″ | 16.94″ | 12.28″ to 12.78″ |
| 3 (empty at first) | 11.74″ | 11.93″ to 10.49″ | 10.94″ | 6.28″ to 6.78″ |

**Column centres** (across from the left edge): **2.97″, 7.97″, 12.97″, 17.97″, 22.97″, 27.97″.** A fork is centred on its column (1⅜″ each side); its two screws are 1″ either side of the centre, and a label holder's are 1.3″ either side. Check it with a dry fit of the largest reel before you drive a screw.

**The fork's screw: #6 × ½″ pan-head** into a **3/32″ pilot**. The plate leaves 0.13″ under the head, so the screw has 0.37″ in the 0.47″ back and stops 0.10″ short of the rear face. **The counterbore is deep enough that a pan head sits flush; the label holder uses the same screw.**

**The spare-spool bay.** Cut ³⁄₁₆″-deep, ¼″-wide grooves across the floor at a 2″ pitch (the first 2″ from the left inner edge) and stand the ¼″ dividers in them; the dividers need no glue so you can move them. Line the floor with self-adhesive felt.

### The front

It is **open**. If you later want it closed against dust, add **two ⅛″ acrylic sheets, each about 15⁷⁄₁₆″ × 24⅝″, laid over the case's front edges** and held by small hardwood **turn-buttons** (a tab on a #6 × 1″ screw, one at the top and one at the bottom of each sheet, plus two on the shelf's front edge). Take one sheet off to reach a reel. I did not build in a track: a groove under the top panel would block the lifted foot of a reel in the top row.

## Hanging it

Aluminum reels and a plywood case total about **30 lb with eighteen reels and the acrylic** **(est.)**; each of the four wall screws carries about **7½ lb** of that, and the overturning pull on the two top screws is under **2 lb** each, against roughly 100 lb a screw **(est.)**.

- **Find the studs first.** Stud centres are normally 16″ apart. The 30″ wall cleat reaches **two studs** if you slide it so two studs fall within it: choose the case's place along the wall to suit them.
- **Four #10 × 3″ structural screws**, two into each stud, through the wall cleat. Hang the **wall cleat** level with its sloped edge facing up and out and its top edge **2″ below** where the top of the case will be.
- **The case cleat** (28″) is glued and screwed to the back's rear face with its slope facing down and in, its top edge **1″ below the case's top**. Its five **#6 × 1″** screws go in from the front between the forks' plates, at 5.47″, 10.47″, 15.47″, 20.47″ and 25.47″ across.
- **Two bottom spacers** (¾″ thick, the same as the cleat) screwed to the back near its lower corners hold the case plumb.
- **The wall** is assumed to be drywall over wood studs, so a cleat on drywall alone would not carry this. If it is masonry, the fasteners change.

## Hardware and cost

Prices are **(est.)**, not checked.

| Item | Qty | Cost |
|---|---|---|
| ½″ maple-veneer plywood, one 4′ × 4′ half sheet (or two 24″ × 48″ panels) | 1 | $45.00 |
| ¼″ plywood, a 12″ × 24″ piece (spool dividers) | 1 | $6.00 |
| 1 × 4 hardwood, 4′, maple or oak (cleats, spacers) | 1 | $10.00 |
| #10 × 3″ structural wood screws (wall cleat into the studs) | 4 | $3.20 |
| #8 × 1¼″ flat-head wood screws (spacers to the case) | 4 | $0.48 |
| #6 × 1¼″ flat-head wood screws (sides to the top, bottom and shelf) | 12 | $1.20 |
| #6 × 1″ flat-head wood screws (back to the case: 30; case cleat to the back: 5) | 35 | $2.80 |
| #6 × ½″ pan-head wood screws (forks and label holders to the back) | 72 | $2.88 |
| Self-adhesive felt, a 12″ × 36″ roll (spool bay floor) | 1 | $6.00 |
| PETG or ASA filament, one 1 kg spool (18 forks, 18 label holders) | 1 | $22.00 |
| Glue and finish | 1 | $8.00 |
| **Total** | | **$107.56** |

Optional later: two ⅛″ acrylic sheets (15⁷⁄₁₆″ × 24⅝″) and eight hardwood turn-buttons on #6 × 1″ screws, about **$28**.

**Bits (inches):** a **3/32″** bit for #6 pilots, **9/64″** for clearance holes, a countersink for the flat heads, and a ¼″ straight bit or a ¼″ blade for the divider grooves.

## Steps

1. **Measure your reels**: largest diameter and overall depth from drag knob to handle tip, the shortest foot, the longest stem where it meets the foot, and the stem's height. Update the script if anything differs, and re-run both scripts.
2. **Print one fork**, hang each of your reels from it, and fix any problem before you print the rest.
3. **Cut the plywood** to the cut list. Cut the divider grooves in the bottom panel; line its top face with felt.
4. **Lay the back panel flat.** Mark the column centres and heights from the table, dry-fit a fork, then screw the **12 forks** (rows 1 and 2) and their label holders on with #6 × ½″ pan-heads. Leave row 3 for later.
5. **Build the carcass**: glue and screw the sides to the top, bottom and fixed shelf (two #6 × 1¼″ screws a joint, a 9/64″ clearance hole through the sides and a countersink), check it is square, then glue the back on and screw it from the rear with #6 × 1″ screws about every 6″.
6. **Glue and screw the case cleat** to the back's rear face, 1″ below the case's top. Rip the cleats first.
7. **Finish**, then stand the spool dividers in their grooves.
8. **Find the studs**, hang the wall cleat, hang the case, and screw the two bottom spacers behind the back so it stands plumb.
9. **Hang the reels.** Lift each onto its fork, foot on the arms, stem between them, and pull it back until the foot sits in the pocket. Write the label.
10. **Add the third row** whenever you need it: screw on six more forks and label holders at the row 3 heights.

## Safety

- **Weight:** the case carries about 30 lb at its fullest. The wall cleat must be in two studs with at least four #10 × 3″ screws.
- **Reach:** mount the case so the top row is within easy reach, and don't lift a reel one-handed from a stool.
- **Rinse and dry first:** a reel that has been in salt water goes in only after a fresh-water rinse, a full dry and the drag backed off.
- **Don't use the forks as hooks** for anything but a reel's foot, and don't hang a reel by its handle.

## Open questions

1. **Your largest reel's diameter and overall depth** (knob to handle). The design assumes 4⅜″ and 2¾″ **(est.)**.
2. **Your shortest foot and your longest stem** where it meets the foot: the fork needs a gap of at least the stem's length and at most the shortest foot less ¾″ (1¼″ now). Also the stem's **height**: the arms are ¼″ thick, so a stem lower than about ⅓″ would let the rim touch them.
3. **How many reels are 7 wt or bigger, or used in salt water?** Bigger reels may call for a 5½″ pitch.
4. **How many spare spools?** The bay has 15 slots.
5. **Fly reels only?** The spinning reels on the Rod 002 and surf-trip pages won't fit this case.
6. **Vintage reels** with odd or shorter feet would need a different fork.
7. **Open front, or acrylic from the start?**
8. **Is there clear wall space about 31″ × 25″ with two studs** where you want it?
9. **Plywood thickness**: 0.47″ is assumed. Measure yours before cutting.
10. **The printed fork has not been test-printed.** Strength is not the worry (the arms carry under a pound each), but the fit is.

<!--
provenance:
  status: designed, not built (2026-12)
  tags: "(stated) = from the owner, a maker's page or a measured sample; (est.) = assumed or read from a search extract; (chosen) = design decision; (derived) = worked out from those"
  drawings: tools/woodworking/reel_gallery_drawings.py -> public/static/woodworking/reel-gallery-{front,section,fork}.svg
  printed_parts: public/static/woodworking-3d/generate_reel_gallery_stls.py -> reel_gallery_fork.stl, reel_gallery_label.stl
  sources:
    - "https://globalflyfisher.com/node/51538 (page read: AFFTA foot 2.50 x 0.525 in; 17 measured feet 2.26-2.56 x 0.47-0.60 in)"
    - "Reel diameters, widths and weights: search extracts from the retailer and maker pages in the table (the pages themselves were rate-limited); re-check against your own reels"
    - "Overall reel depth 2.75 in, stem height 0.5 in, stem length 1.15 in, foot thickness 0.15 in, knob 0.5 in behind the frame: assumptions (est.)"
  history: replaces household/reel-seat-rack.md (PR 259), which stored reel SEATS by mistake; that URL redirects here via src/redirects.json
-->
