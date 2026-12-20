---
title: 'Barrel Sauna Backrest, Headrest and Foot Pad (Proposed)'
sidebar:
  order: 40
---

A **proposed** set of three pieces for a 6′-diameter barrel sauna, an Almost Heaven 4-person in this case, though other 6′ barrels are close:

- a **cedar backrest** that stands on the bench and leans on the curved wall,
- a **headrest** that hooks over the backrest's top slat and slides sideways to where your head is,
- an **outdoor foot pad**: a slatted white-oak duckboard outside the door, so your feet stay out of the dirt between rounds.

**Why a barrel needs a shaped backrest.** The benches run along the barrel, so you lean back against the curved wall. Above the bench that wall first **bows away** from you, to the barrel's widest point about 14½″ up, and then **curves back in toward your head**. Leaning straight on it puts your lower back in a hollow and pushes your head forward. The backrest's two ribs are cut so their back edges follow the circle, and their front edges carry seven slats on an **8° recline with a ¾″ lumbar bulge**. That brings you **4½″ forward** off the wall at the seat, which gives the back of your head room to sit on the headrest instead of on the wall.

## Measure your sauna first

Everything follows from two numbers, the barrel's **inside radius** and **how far the barrel's axis is above the bench top**. The defaults are estimates:

| Measurement | Default | How to measure |
|---|---|---|
| Inside diameter | **69¼″** (72″ outside less 1⅜″ staves) **(maker / est.)** | Tape across the barrel at its widest, wall to wall, level. Halve it for `R_IN`. |
| Width at bench height | **62⅞″** **(derived)** | Tape across, wall to wall, just above the bench tops. |
| Axis above the bench top | **14½″** **(est.)** | `C = √(R² − (W/2)²)`, with R the inside radius and W the width at bench height. Or find the height where the wall-to-wall width is greatest. |
| Bench depth | **16″** **(maker lists 16–18″; est.)** | Front edge of the bench to the wall. |

Set `R_IN`, `C` and `BENCH_D` in `tools/woodworking/sauna_backrest_drawings.py`, re-run it, and print the rib template. **Cut the rib out of cardboard first** and stand it on the bench against the wall. It should touch the wall near the bench and near its top, with a gap between, and lean back about 8°. If it rocks or gaps, fix the numbers before you cut cedar.

## Concept view

Drawn from the plan dimensions (the barrel wall is left out); not a photograph. Click any drawing for full size.

[![Concept view of the cedar backrest standing on a bench with the headrest hooked over its top slat](/static/woodworking/sauna-backrest-render.svg)](/static/woodworking/sauna-backrest-render.svg)

## Backrest and headrest

### Drawings

[![Section across the barrel: the rib follows the wall, the slats recline 8 degrees with a lumbar bulge, the headrest hooks over the top slat, and a dashed sitter's back and head](/static/woodworking/sauna-backrest-section.svg)](/static/woodworking/sauna-backrest-section.svg)

[![Front view: seven backrest slats on two ribs and the headrest's three slats above](/static/woodworking/sauna-backrest-front.svg)](/static/woodworking/sauna-backrest-front.svg)

[![Backrest rib template, 1 inch grid, slats and screw positions dashed](/static/woodworking/sauna-backrest-rib.svg)](/static/woodworking/sauna-backrest-rib.svg)

[![Headrest rib template: tongue, ledge, plumb front carrying three slats, back edge on the wall](/static/woodworking/sauna-headrest-rib.svg)](/static/woodworking/sauna-headrest-rib.svg)

**1:1 templates** (print at 100%, check the scale bar): [backrest rib](/static/woodworking/sauna-backrest-rib-print.pdf) (6 letter sheets) and [headrest rib](/static/woodworking/sauna-headrest-rib-print.pdf) (4 sheets). Tape the sheets together, glue the template to ¼″ ply or hardboard, and band-saw and sand to the line. That gives you a pattern for routing all the ribs alike.

### Numbers

| Item | Value |
|---|---|
| Backrest | **20″** wide, **20½″** tall along the bench, seven **¾″ × 2½″** slats with **⅜″** gaps **(chosen)** |
| Slat face | **4½″** in front of the wall at the bench, reclined **8°**, with a **¾″** lumbar bulge between 3″ and 13″ up **(chosen)** |
| Seat left in front of the backrest | about **11½″** on a 16″ bench **(derived)** |
| Ribs | 2 per backrest, **1½″** cedar, **21 3/16″ × 4 15/16″** at their slimmest **(derived)**, so they come out of a 2×6. Set **1½″** in from the slat ends |
| Rib on the wall | the back edge **follows the wall's curve** and bears on it from the bench to **1 11/16″** up and from **17 15/16″** to the top **(derived)**. In between, where the wall bows away, the rib stops 4¼″ deep and stands off it |
| Headrest | **12″** wide, three **¾″ × 2″** slats, **23¾″ to 30½″** above the bench **(derived)**, with a **3¼″** open neck gap above the backrest **(chosen)** |
| Headrest face | plumb, **1½″** in front of the backrest's line **(chosen)**; where the wall curves in at the top the rib is still **1⅛″** deep behind the slats **(derived)** |
| Headrest ribs | 2, **¾″** cedar, **12¾″ × 4½″** **(derived)**. A **2″** tongue drops behind the backrest's top slat, and a ledge sits on top of it |
| Headrest slide | about **2½″** each way between the backrest's ribs **(derived)** |
| Weights | backrest about **7 lb**, headrest about **1½ lb** (cedar) **(est.)** |

### Wood, fasteners and finish (inside the sauna)

- **Western red cedar, clear or vertical grain**, to match the sauna. It is light and soft, so it stays touchable at 180°F. Thermally modified aspen or basswood work too if you'd rather have no scent. **Don't use cherry, oak or maple in here:** dense hardwoods hold heat and get uncomfortably hot against bare skin.
- **No glue in the joints, no finish.** PVA glue softens at sauna temperatures. Finishes get tacky and give off fumes. Leave the wood bare; a light sanding each season cleans it up.
- **Stainless screws, buried.** Use one **#8 × 1¼″ stainless flat-head** per slat per rib, through a **⅜″ counterbore ¼″ deep** in the slat face, then a **cedar plug**. Metal at the surface gets hot enough to burn. The screws carry the joint; a dab of glue on the plug is fine because the plug carries nothing.
- **One backrest per sitter.** A 63–64″ bench seats two **(maker)**, so a full set is four backrests. One headrest per backrest, or share.

### Cut list (one backrest and one headrest)

| Part | Qty | T × W × L | Notes |
|---|---|---|---|
| Backrest rib | 2 | 1½″ × 4 15/16″ × 21 3/16″ | From a cedar 2×6, cut to the template; grain along the rib (turn the template about 8° on the board). |
| Backrest slat | 7 | ¾″ × 2½″ × 20″ | Cedar 1×6 ripped in two. Round the face edges ¼″, the top slat's top edge ⅜″. |
| Headrest rib | 2 | ¾″ × 4½″ × 12¾″ | Cedar 1×, to the template. |
| Headrest slat | 3 | ¾″ × 2″ × 12″ | Round the face edges ¼″. |
| Plugs | 20 | ⅜″ cedar | Plug cutter, from offcuts; grain matched to the slat. |

**Lumber per set:** one cedar **2×6 × 6′** (ribs; two 21″ ribs from a 4′ board leaves no room for end checks), one **1×6 × 6′** (backrest slats) and one **1×6 × 4′** (headrest). **Hardware:** 20 × #8 × 1¼″ stainless flat-head screws.

### Build sequence

1. **Measure** (see above), set the constants, re-run, print the templates, and **test a cardboard rib** in the sauna.
2. **Make the rib patterns** from the printed templates on ¼″ ply. Cut and sand to the line, and mark the screw positions and the slat lines on the pattern.
3. **Cut the ribs.** Trace onto the 2×6 (backrest) or 1× (headrest), band-saw ⅛″ outside the line, then pattern-rout to it with a flush-trim bit. Ease all the rib edges ⅛″; the back edge rubs the wall.
4. **Mill and shape the slats.** Rip, cross-cut, and round the face edges. Sand to 150. Cedar fuzzes at finer grits.
5. **Assemble the backrest** face down on a flat bench. Use a ⅜″ spacer between slats and clamp a straightedge across the slat ends so they line up. Counterbore, drill pilots and drive one screw per slat per rib, starting with the top and bottom slats. Plug, then pare and sand the plugs flush.
6. **Assemble the headrest** the same way, then check the hook: the tongue should slip behind the backrest's top slat and the ledge sit on it without forcing.
7. **Try it in the sauna**, warm. If the headrest sits too low or high for your head, change `HEAD_GAP` for the next one (see *Open questions*).

## Outdoor foot pad

[![Outdoor foot pad concept: white-oak slats on three battens](/static/woodworking/sauna-foot-pad-render.svg)](/static/woodworking/sauna-foot-pad-render.svg)

[![Foot pad plan with slats, gaps, battens and screw positions, and a section along a batten](/static/woodworking/sauna-foot-pad.svg)](/static/woodworking/sauna-foot-pad.svg)

A duckboard for the door: **24″ × 31¼″**, **3¼″** tall, eleven **¾″ × 2½″** white-oak slats with **⅜″** drainage gaps, on three **1½″ × 2½″** battens set on edge, 9¼″ on centre **(chosen)**. Standing the battens on edge keeps the slats 2½″ up, so they dry between uses and don't wick water from the ground. It weighs about **23 lb** in white oak (it won't blow away), or **11 lb** in cedar **(est.)**.

| Part | Qty | T × W × L | Notes |
|---|---|---|---|
| Slat | 11 | ¾″ × 2½″ × 24″ | White oak **heartwood** (sapwood rots), from 4/4. Ease all edges ⅛″, chamfer the ends. |
| Batten | 3 | 1½″ × 2½″ × 31¼″ | From 8/4; chamfer the bottom edges so water sheds. |

**Lumber:** about 5 bd ft of 4/4 and 4 bd ft of 8/4 white oak, net. Buy about **6 bd ft 4/4 and 5 bd ft 8/4**. **Hardware:** 66 × **#8 × 1¾″ stainless (305) deck screws**: two per slat per batten, ¾″ in from the slat edges. **Pre-drill and countersink every hole**, because white oak splits and stainless screws snap in it. It's screwed rather than Domino'd and glued so a broken slat can be swapped out.

**Build:** mill the stock, cut it to length, and ease the edges. Lay the battens on a flat surface and screw the two end slats on square. Then fill in with ⅜″ spacers and screw each slat down. **Finish:** leave it bare to weather silver, or wipe on a penetrating exterior oil (Penofin, Osmo UV) once a year. **Set it on gravel or three pavers**, not on bare dirt, and flip it end for end each season.

## Safety

- **Keep the backrest clear of the heater** by at least the heater maker's stated clearance to combustibles, and never lean it against the heater guard.
- **Check for hot screws** the first time you use it: if you feel a warm spot over a plug, the screw is too close to the surface. Drill it out and set it deeper.
- **Wet cedar is slippery** on a wet bench. If the backrest slides forward when you lean back, stand it with its foot hard against the wall.

## Open questions

- **The barrel's geometry** (`R_IN`, `C`, `BENCH_D`): the 1⅜″ stave and 16″ bench come from retailer listings, and the 14½″ axis height is my estimate. Measure all three. The rib shape changes with them; the cardboard rib is the check.
- **Bench layout:** I assumed the benches run along the barrel, facing each other, as on the Pinnacle 4-person. If yours has a bench against the flat end wall, it needs a plain reclined backrest instead.
- **Your head height:** the head slats cover 23¾–30½″ above the bench, which suits an average seated adult. For a tall or short sitter, change `HEAD_GAP` (the open space above the backrest). The script stops you if the headrest would run into the wall at the top.
- **Recline:** 8° is about the most the wall allows with 4½″ of offset. More recline needs more offset (`S0`), which takes seat depth. The script stops you if a rib gets thinner than 1¼″.
- **Foot pad size:** 24″ × 31¼″ fits one person at the door. Make it wider (`FP_W`) or add slats if two of you come out at once.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [maker, derived, chosen, est.]
  generators:
    - tools/woodworking/sauna_backrest_drawings.py
    - tools/woodworking/print_tiles.py public/static/woodworking/sauna-backrest-rib.svg --ppi 48 --crop 0,60,520,1100
    - tools/woodworking/print_tiles.py public/static/woodworking/sauna-headrest-rib.svg --ppi 48 --crop 0,60,540,720
  sources:
    - brief: backrest, headrest and outdoor foot pad for a 6 ft barrel sauna, Almost Heaven 4-person (2026-12-10)
    - maker/retailer figures: Pinnacle 4-person bench 16-18" W x 63-64" L x 17" H; 1 3/8" staves (retailer listing); 6x6 designation (Dec 2026)
  notes: |
    (maker) = sauna maker's or retailer's figure. (derived) = computed by the script. (chosen) = a design decision.
    (est.) = replace with your own measurement. Tables are written by hand; re-run the script and update them after changing a constant.
-->
