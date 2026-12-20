---
title: Corsi-Rosenthal Air Cleaner Box
sidebar:
  order: 48
---

A **proposed** Corsi-Rosenthal box built from **four 20×20×1 furnace filters** (19½″ × 19½″ × ⅞″ actual) and a **20½″ box fan** on top, with a MERV 8 electrostatic roll wrapped round the outside as a dust prefilter. The usual cardboard-and-duct-tape frame is replaced by **eight identical 3D-printed corner cups**, four plywood posts, a plywood ring for the fan and a plywood bottom panel. The fan pulls room air through all four filters and blows it up and out. Designed, not yet built.

Labels: **(stated)** from the brief, **(chosen)** a design decision, **(derived)** worked out from those, **(est.)** a guess to confirm on the first build.

## How it goes together

The four filters stand on edge in a **pinwheel**: each filter's end butts the face of the next, so no filter needs a corner piece of its own and the outside is only 20⅜″ square. Every corner is the same, so one cup design serves all four corners, top and bottom. A cup is a ⅛″ floor with an L-shaped slot that grips the end of one filter and the side of its neighbour, and a square socket at the inside corner for a plywood post. The posts, the ring and the panel are what hold the box together; the cups only locate the filters.

[![Plan: four filters in a pinwheel, a printed cup and a plywood post at every corner](/static/woodworking/cr-box-plan.svg)](/static/woodworking/cr-box-plan.svg)

[![Elevation: panel, cups, filter, fan ring and fan](/static/woodworking/cr-box-elevation.svg)](/static/woodworking/cr-box-elevation.svg)

[![Fan ring of four strips and the bottom panel, with screw and Domino positions](/static/woodworking/cr-box-ring-panel.svg)](/static/woodworking/cr-box-ring-panel.svg)

[![The printed cup in plan and section](/static/woodworking/cr-box-cap.svg)](/static/woodworking/cr-box-cap.svg)

Regenerate with `python3 tools/woodworking/cr_box_drawings.py`.

## Numbers

| Item | Value |
|---|---|
| Filters | 19½″ × 19½″ × ⅞″ **(stated)**; 1,521 sq in (10.6 sq ft) of face in all **(derived)** |
| Fan | 20½″ square outside **(stated)**; about 5″ deep **(est.)** |
| Outside of the pinwheel | 19½″ + ⅞″ = 20⅜″ square **(derived)** |
| Air path inside the filters | 19½″ − ⅞″ = 18⅝″ square **(derived)** |
| Cup slot | ⅞″ filter + 1/32″ each side = 15⁄16″ **(chosen)** |
| Outside of cups, ring and panel | 20⅜″ + 2 × (1/32″ + ⅛″) = 20 11⁄16″ square **(derived)**; the fan sits 3⁄32″ inside that on every side |
| Plywood | ¾″ nominal; measured 0.71″ ± 0.01″ **(stated)**, which is what `PLY` is set to. The post sockets are 0.75″ (post + 0.04″), so the ±0.01″ still fits; if you buy different stock, measure it and change `PLY` |
| Posts | 4 × 0.71″ square × 19¾″ (= filter + ⅛″ of cup floor at each end) **(derived)** |
| Ring | 4 strips 0.71″ × 2″ × 18 11⁄16″ in a pinwheel; 16 11⁄16″ square opening **(derived)** |
| Height | 21.17″ to the top of the ring, about 26.2″ with the fan **(est.)** |

Why the ring is 2″ wide and the opening 16 11⁄16″: the post's screw has to land in a strip, and the post's centre sits 1 9⁄16″ in from the outside edges. The opening is still larger than the fan's round guard opening, so it should not choke the fan (**est.**, measure your guard).

## Cut list

| Part | Qty | Size | Notes |
|---|---|---|---|
| Bottom panel | 1 | 0.71″ ply, 20 11⁄16″ × 20 11⁄16″ | Track-saw it from a 2′ × 4′ piece. Counterbore the underside for the four screws. |
| Ring strip | 4 | 0.71″ × 2″ × 18 11⁄16″ | Pinwheel: each strip's end butts the long edge of the next. One **Domino 5×30** per joint, glued. |
| Post | 4 | 0.71″ × 0.71″ × 19¾″ | Rip a strip to exactly the ply's thickness so it is square; all four the same length, because the box stands on them. |
| Corner cup | 8 | printed | [`cr_box_corner.stl`](/static/woodworking-3d/cr_box_corner.stl), print 8. |

One 24″ × 48″ piece of ¾″ plywood covers the panel, the ring and the posts with room to spare.

## Printed corner cup

<img src="/static/woodworking-3d/previews/cr_box_corner.png" width="260" align="right">

[`cr_box_corner.stl`](/static/woodworking-3d/cr_box_corner.stl) · print **8** · source [`generate_cr_box_stls.py`](/static/woodworking-3d/generate_cr_box_stls.py). 2⅝″ × 2⅝″ × 1⅛″ (67.5 × 67.5 × 28.6 mm), so it fits a 220 mm bed. Print floor-down with the slot up: no overhangs, no supports. PETG or ASA, 4 walls, about 20 % infill; about 40 g each solid (**est.**; 8 cups are about 310 g of PETG). The same cup is used upside down at the top. The script imports the dimensions from the drawing script (so it needs the repo layout), checks the mesh is watertight and checks the cup is symmetric about its diagonal, which is why one part serves every corner.

**Print one first** and test-fit a filter corner and a post. Filters' cardboard frames are rarely exactly ⅞″; if the slot is tight, raise `CLR` in `cr_box_drawings.py` to 1⁄16″ and re-run both scripts.

## Hardware and other materials

| Item | Qty | Notes |
|---|---|---|
| #8 × 1½″ flat-head wood screws | 8 | Four down through the ring into the posts, four up through the panel into the posts. Pilot the post's end grain. |
| Closed-cell foam tape, 3⁄16″ thick | about 20′ | Along the top and bottom edge of every filter (it compresses to the cup's ⅛″ floor) and round the top of the ring under the fan. |
| Foil or gasket tape | about 7′ | Over the four vertical joints where the filters meet. |
| 1″ cam straps, 8′ | 2 | Round the whole box at about ⅓ and ⅔ of its height; they hold the prefilter wrap and make the box rigid as a unit. |
| MERV 8 electrostatic roll | 84¾″ × 19¾″ | Four sides at 20 11⁄16″ plus 2″ of overlap, cut to the posts' height. Check your roll's width. |
| Felt pads | 4 | Under the panel's corners. |

## Build sequence

1. Print the cups (one first, then the rest).
2. Cut the panel, the four ring strips and the four posts.
3. Mortise and glue the ring: a 5×30 Domino at each of the four pinwheel joints, flat on a bench. Let it dry square.
4. Drill the post screws: a clearance hole and countersink through the ring and the panel at each red dot on the drawing, 1 9⁄16″ in from both outside edges of the corner (the post's centre); pilot the end grain of each post.
5. Stand the four cups on the panel in a pinwheel and a post in each socket. Slide the filters into the slots (arrows pointing in, towards the fan), tape the vertical joints, and add foam tape along the top and bottom edges.
6. Drop the four top cups (turned over) onto the filters' upper ends and over the posts, set the ring on the posts, and screw down through the ring into the posts. Turn the box and screw up through the panel.
7. Wrap the prefilter round the outside and strap it. Put foam tape on the ring and set the fan on top, blowing **up**, with its controls facing outward.

## Notes and safety

- **The filters' MERV rating decides the result.** The Corsi-Rosenthal studies used MERV 13 filters; furnace filters rated MERV 8 will catch dust and pollen but less of the smallest particles (**est.**; check your filters' rating). The electrostatic prefilter adds a little resistance and extends the filters' life.
- A new box fan should be in good condition with an intact cord; do not leave it running unattended. The fan sits on the ring by weight and suction; nothing pins it, so do not carry the box by the fan.
- Rated airflow for boxes like this depends strongly on the fan and the filters; I have not measured this one. A cheap CO₂ or particle monitor in the room will tell you whether it is doing anything.

## Open questions

- The fan's true outside size and depth. The ring leaves only 3⁄32″ each side; if the fan is wider than 20 11⁄16″ the ring and panel can grow while the cups stay the same (the posts' screws must still land in a strip).
- The filters' real thickness at the ends and whether they stay square once taped.
- Whether every sheet of the plywood is 0.71″: measured on one piece at ± 0.01″, and the sockets allow 0.04″ in all.
- Whether a 2″ ring over the filters' 18⅝″ opening restricts the fan noticeably; if it does, make the ring strips 1¾″ wide.
- Roll width of the MERV 8 prefilter.
