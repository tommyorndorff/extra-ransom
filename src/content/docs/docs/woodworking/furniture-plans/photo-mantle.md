---
title: Cherry Photo Mantle (Proposed)
weight: 100
sidebar:
  order: 100
---

A **proposed** build: a shallow, fireplace-less "mantle" for the wall, **48″ long × 4″ deep × 4½″ tall**, for standing photo frames on. It is a hollow cherry box on a **French cleat**, with a **¼″-deep, 1¼″-wide groove** in the top. A frame leans back with its top against the wall and its bottom edge in the groove, so a bump or a slow creep can't walk it off the front. Joinery is a mitered top-to-front corner, glue, and **Festool Domino** into the end caps. All of it is table-saw and router work.

> **Provenance of the numbers.** **(stated)** = from you: shallow, about 3–4″ deep, at least as tall as deep, a groove in the top, cherry. **(chosen)** = a size I picked, so change it. **(derived)** = worked out from those and re-checked by `tools/woodworking/photo_ledge_drawings.py`. **(est.)** = a guess nobody has measured (frame sizes, weight). Change a constant in the script and re-run it, and the SVGs and the printed numbers move together. **The 48″ length is a placeholder: set `L` to your wall.**

## Drawings

Click any drawing to open it full size.

**Cross-section at mid-length**

[![Cross-section of the mantle: a ¾″ top with a ¼″ × 1¼″ groove, mitered to a ¾″ front, a ¾″ bottom, and a French cleat with a 45° bevel screwed to the wall](/static/woodworking/photo-ledge-section.svg)](/static/woodworking/photo-ledge-section.svg)

**Groove detail, with a 5 × 7 frame**

[![Detail of the top: a 5 × 7 frame leaning 7° with its top on the wall and its back-bottom corner in the groove, the front lip ¼″ high](/static/woodworking/photo-ledge-groove.svg)](/static/woodworking/photo-ledge-groove.svg)

**Front elevation, plan and wall cleat**

[![Front elevation with the two end caps, plan view showing the groove closed by the caps, and the wall cleat on the wall with an example stud layout](/static/woodworking/photo-ledge-front.svg)](/static/woodworking/photo-ledge-front.svg)

## Design in one paragraph

Three boards make a **hollow box open at the back**: a ¾″ **top** mitered to a ¾″ **front** (so the grain wraps over the corner), and a ¾″ **bottom** glued to the inside of the front. Two **1″ end caps** cover the ends, so no end grain of the top or front shows and the groove is closed at each end without any stop cuts. Every long board has its grain along the length. A **¾″ French cleat** inside the box hangs it from a matching cleat screwed to the studs. The box ends up **4″ deep and 4½″ tall**, which meets "at least as tall as it is deep," and weighs about **11 lb** (est.).

## The numbers

| Item | Value |
|---|---|
| Overall | **48″** long × **4″** deep × **4½″** tall (length chosen; depth and height from your 3–4″ and "at least that tall", 4″ and 4½″ chosen) |
| Boards | ¾″ (4/4 milled); end caps **1″** (5/4 milled) so a Domino leaves wood (chosen) |
| Between the caps | **46″** (derived) |
| Groove | **¾″** from the wall edge, **1¼″** wide, **¼″** deep, full length, closed by the caps (chosen) |
| Front lip | **2″** of top in front of the groove, the groove's front wall **¼″** high (derived) |
| Cavity | **3″** high (4½″ − 2 × ¾″) × **3¼″** deep, open at the back (derived) |
| Cleat | ¾″ stock, **45°** bevel; hanging cleat **1½″** at its long point, wall cleat **2″** at its tall edge, **44″** long (chosen) |
| Weight | about **11 lb** with a dry-cherry density of 35 lb/ft³ (est.) |
| Design load | **25 lb** of frames spread along the top (est.) |

**Why the groove is 1¼″ wide and ¼″ deep.** A leaning frame doesn't sit on its whole bottom edge. It tilts back about its **back-bottom corner**, so the **front-bottom corner lifts** by the frame's thickness × sin(lean). The groove's front wall only has to be taller than that lift to catch a frame that creeps forward. The script checks it for four frame sizes (the frame's back corner sits ⅛″ off the groove's back wall (chosen); the frame sizes and thicknesses are est.):

| Frame | Height / thickness | Lean | Front corner lifts | vs. ¼″ lip |
|---|---|---|---|---|
| 5 × 7 | 7″ / ⅞″ | **7.0°** | 0.11″ (about ⅛″) | holds |
| 8 × 10 | 10″ / 1″ | **4.9°** | 0.08″ | holds |
| 11 × 14 | 14″ / 1″ | **3.5°** | 0.06″ | holds |
| 16 × 20 | 20″ / 1⅛″ | **2.4°** | 0.05″ | holds |

The lean is asin(distance of the back corner from the wall ÷ frame height): ¾″ + ⅛″ = 0.875″ off the wall, and a taller frame stands more upright. A **frame thicker than about 1¼″** won't drop into the groove at all; it sits across it on the lip like a plain shelf. If you own chunky shadow-box frames, widen `GW`.

## Stock

**Cherry.** Plan about **6 bd ft** of 4/4 (5.1 net, 20% waste), 6″+ wide boards, plus a **5/4 offcut** (about 4½″ × 9″) for the two caps. The top, front and bottom come from one board, ripped, so the grain and colour match along the miter and the wrap. The cleat stock can be anything stable: cherry, maple, or Baltic birch plywood if you'd rather save the cherry.

## Cut list

Finished sizes.

| Part | Qty | T × W × L | Notes |
|---|---|---|---|
| Top | 1 | ¾″ × **4″** × **46″** | Front edge cut at **45°**, long point on the top face. Groove cut before glue-up |
| Front | 1 | ¾″ × **4½″** × **46″** | Top edge cut at **45°**, long point on the outside face |
| Bottom | 1 | ¾″ × **3¼″** × **46″** | Square edges. Flush with the wall edge of the top |
| End caps | 2 | 1″ × **4″** × **4½″** | Grain runs **vertically**. All edges square |
| Hanging cleat | 1 | ¾″ × **1½″** × **46″** | Long point at the wall edge, 45° bevel on the bottom edge |
| Wall cleat | 1 | ¾″ × **2″** × **44″** | Tall edge out, 45° bevel on the top edge |

**Hardware and consumables:**

| Item | Qty | Notes |
|---|---|---|
| Domino 5 × 30 | **10** | Five per cap: 2 into the top, 2 into the front, 1 into the bottom |
| Wall screws | 2 per stud | **#10 × 3″** washer-head or flat-head, into the studs |
| Hardwax oil or poly | | See *Finish* |
| Painter's tape | 1 roll | For the miter tape-and-fold glue-up |

## Joinery

- **Top to front: 45° miter, glued, taped and folded.** Long-grain to long-grain, so the glue holds as well as the wood does. Cut both pieces at the same saw setting, lay them outside-face-up edge to edge, run tape across the joint, flip, glue, and fold up. The tape pulls the corner closed. A wide board's cross-grain movement is the usual miter killer, but both parts are 4″ to 4½″ wide, so the corner moves about **1/32″** over a seasonal swing (cherry moves about 0.0025″ per inch of width per 1% change in moisture, est.): it won't open.
- **Bottom to front: plain glue.** The bottom's long edge meets the front's long face, edge grain to face grain, over **46″**: very strong, and nothing is cross-grain. Clamp with cauls. No Dominos here; a 5 × 30 Domino would leave only about 4 mm in a ¾″ board.
- **End caps: Domino 5 × 30.** Mortise the **ends** of the top (2), front (2) and bottom (1) at **5 mm × 19 mm × 15 mm**, and the inside face of each cap to match. A cap's grain runs vertically, so it moves in depth just as the top does and the glue joint doesn't fight itself. 1″ caps leave **10 mm** of wood behind each mortise; ¾″ caps would leave 4. Dry-fit the caps first.
- **Hanging cleat: glue only**, along the top's underside, flush with the wall edge. Long grain to long grain over 46″ is strong, and the box only carries about 36 lb. Don't screw up through the top: the groove leaves just **½″** (¾″ − ¼″) of wood above the cleat.

## French cleat and hanging

The two cleats are the same ¾″ stock cut at **45°**. The wall cleat's bevel faces up and in; the hanging cleat's bevel faces down and out, so the box's weight pulls it **into** the wall and it can only come off by lifting.

1. **Find the studs** and mark the height (see *Height on the wall*). Screw the **wall cleat** to the studs, tall edge out, level, with two **#10 × 3″** screws per stud, one above the other, about ½″ apart, centred on the cleat's wall face.
2. **Lower the mantle straight down** onto the cleat. The hanging cleat drops behind the box's open back, and its bevel seats on the wall cleat's.
3. **Clearance:** the wall cleat's lower edge ends ¼″ above the bottom board's inner face, so nothing binds as the box comes down. The script checks that and refuses to draw a cleat that doesn't clear.

The cleats lock the mantle to the wall at the studs. Two screws per stud at 16″ centres puts **six** screws in a 44″ cleat, each good for well over 100 lb of withdrawal (est.), so against 36 lb of mantle and photos it's overkill, which is fine for something people will lean on. If there's **no stud** where you want it, screw a wider cleat or a backer board across two studs first; don't use drywall anchors alone.

## Build order

1. **Mill** the stock: 4/4 to ¾″, 5/4 to 1″ for the caps. Joint and rip the top, front and bottom with straight edges.
2. **Cut the groove** in the top before anything else, while it's a flat board. A **router table with a 5/8″ straight bit**, fence set so the first pass runs **¾″** from the wall edge and **¼″** deep, then move the fence to **1¼″** (second pass overlaps) and take the second ⅝″ strip. Check the groove with a shop-made 1¼″ gauge block. A **dado stack** works too if yours opens to 1¼″.
3. **Cut the miters**: top front edge and front top edge at **45°**, long points as shown. Cut a test piece first, and check the corner with a square.
4. **Mortise** the ends of the top, front and bottom for the cap Dominos (5 × 30, two, two and one). Do it before gluing so the machine registers on flat faces.
5. **Cut the cleat bevels**: rip both cleats at 45° on the table saw. Cut a matching pair and check they seat with no gap.
6. **Glue the box**: tape-and-fold the top to the front, then glue the bottom into the corner. **Glue the hanging cleat** under the top, long point at the wall edge, flush with the back.
7. **Mortise the caps**, fit them dry, then glue them on one at a time: top, front and bottom Dominos in, caps clamped with a long bar clamp from end to end.
8. **Flush** the caps and the back edge, ease every edge about 1/16″, and sand.
9. **Finish** (below), then hang it.

## Finish

Cherry darkens quickly in light, so test your finish on an offcut and leave it by a window for a week if you want to see where the colour goes. A **hardwax oil** (Osmo Polyx or Rubio Monocoat) is what the rest of the site uses and is easy to touch up. For a surface that will have picture frames dragged across it, **two coats of wipe-on poly** wears better. Don't finish inside the cavity, but do finish the groove, and wax the groove floor if frames stick.

## Height on the wall

Pick the height from the frames and the furniture below, then find the studs there. Add up from the floor: the top of the tallest frame (box top + frame height) has to clear a lamp, switch or ceiling above it. A common gallery rule puts the centre of the picture group at about **57″** from the floor, so a 4½″ box with its top near 48–54″ suits frames about 10–14″ tall.

## Alternative: plywood core with a thin cherry skin

You offered either way, and a plywood box works if you want a wider mantle or have a cherry shortage:

- **Core:** ¾″ Baltic birch for the top, front and bottom, same sizes, mitered the same way with a **tape-and-fold** glue-up.
- **Skin:** resaw cherry to **⅛″** (band saw or table saw) and glue it on every visible face: top, front and caps. Edge-band or veneer the top's wall edge and the exposed cap edges.
- **The catch is the groove.** A ¼″ groove cuts through an ⅛″ skin into the core and shows plywood layers on the groove's sides. Make the top from **solid cherry** even in this version, or skin the groove with ⅛″ cherry after routing it ⅜″ deep. Solid cherry for the top is the simpler fix and costs about 1.3 bd ft.

It saves cherry and moves less, but the solid version needs only four board types, fewer clamps, no resawing and no edge banding, so it is the one this page is written for.

## Open questions

- **Length.** 48″ is a placeholder. Set `L` in the script to your wall (and `WALL_L` to match, keeping it at least 2″ shorter than the box) and re-read the cut list.
- **Frame sizes and thickness.** The lean table uses guesses (est.). Tell me your largest and thickest frames and I'll check the lip and widen the groove if needed.
- **Depth.** 4″ is the upper end of your 3–4″. Set `D` to **3″** for a slimmer ledge, but then the 2″ lip shrinks to 1″, so narrow `G0` or `GW` too; the script's lip assert will tell you.
- **Height.** 4½″ meets "at least that tall". It could be 4″ (the cavity shrinks to 2½″ and the cleats have to fit it; the script's clearance asserts check that).
- **End look.** The caps show a thin band of end grain along the top edge, ¾″ long × 1″ wide, which darkens under a finish. If that bothers you, sand it to a higher grit than the long grain or ease it a touch more.
- **Stud layout.** The drawing's 16″ example is a guess. Find your studs and use them.
