---
title: 'Skadis Organizers: 3D-Printed Hook-On Shelves'
date: 2026-12-27T00:00:00.000Z
sidebar:
  order: 9
---

A running list of 3D-printed organizers that hang on an IKEA Skadis pegboard. Each one is a printed STL with its own hooks, so it needs no pegs, screws or glue. New ones go in the table below, and each gets a section with its numbers.

> **Status (2026-12-27):** two organizers so far, the 105 mm round shelf and a mason-jar lid holder. Nothing here has been printed or hung yet. The round shelf's sizes come from measuring its STL, the lid holder's from its generator script; neither has met a real board or a real lid.

## The list

| Organizer | Holds | Print | Status |
|---|---|---|---|
| [Round shelf, 105 mm](#round-shelf-105-mm) | one round thing up to 105 mm across | [`round-shelf-105mm.stl`](/static/skadis/round-shelf-105mm.stl) | not printed |
| [Mason-jar lid holder](#mason-jar-lid-holder) | a stack of 3½″ lids on edge, 1¼″ deep | [`mason_lid_holder.stl`](/static/skadis/mason_lid_holder.stl) | designed, not printed |

## Round shelf, 105 mm

A shallow round tray with a low front and a high back, on two L-shaped hooks. The back wall climbs to the top hook, so a tin, jar or cup leans against it instead of sliding off the front.

[![Round shelf, three-quarter view and plan](/static/skadis/previews/round-shelf-105mm.png)](/static/skadis/previews/round-shelf-105mm.png)

**Where it comes from.** The file is not mine. Its sibling, the 100 mm version, came as a 3MF titled "Skadis - 100mm Round Shelf" by Nate @ Brotherworks3D, licensed CC BY, which asks for credit, so it is given here. I take the 105 mm STL to be from the same listing and have not confirmed it. The listing's link was not recorded (open question below).

### Numbers

Millimetres, measured off the STL by `tools/skadis/stl_report.py`. **(derived)** means measured from the mesh. **(est.)** is my guess. **(stated)** is from the designer's 3MF.

| Item | Size | Note |
|---|---|---|
| Outside diameter | 115.0 **(derived)** | |
| Inside diameter at the floor | 107.0 **(derived)** | 1 mm of clearance per side for a 105 mm object. |
| Wall, floor | 4.0, 3.0 **(derived)** | |
| Rim height | 10.0 at the front, 32.0 at the back **(derived)** | The front half is flat at 10. The back half sweeps up to 32 where the hooks leave the tray. |
| Hooks | Two, 4.5 wide, 5 thick **(derived)** | Each is an arm 10 long behind the tray and a tab dropping 7 below it. The tab's tip is rounded. |
| Hook spacing | 20.5 sideways, 20 up **(derived)** | The hooks sit ±10.25 from the tray's centreline. Skadis slots are staggered about 20 mm both ways (from memory, **(est.)**), so the two hooks go into slots in neighbouring rows. |
| Board thickness it expects | 5 | The arm's last 5 mm is the board. Skadis is 5 mm thick (from memory, **(est.)**). |
| Overall | 125 × 115 × 32 **(derived)** | Hooks included. |
| Solid volume | 52.7 cm³ **(derived)** | About 67 g if printed solid in PETG, so less with 15% infill. |

The tray's back edge is flush with the board's front face, so the shelf sits against the board with no gap.

### Printing

As modelled it prints flat: the floor on the bed, the opening up. The designer's 100 mm 3MF used 0.2 mm layers, 3 walls, 15% infill and auto tree supports **(stated)**. The supports are needed because the upper hook's tab starts 20 mm above the bed and the lower arm hangs 7 mm up. Nothing here has been printed with these settings, so print one and check that the hooks come off the supports cleanly and seat in the board before printing more.

PETG should do better than PLA on the hooks: a hook is a thin tab carrying the shelf's weight, and PLA creeps. This is judgment **(est.)**, not a test.

### Open questions

- The listing's URL and whether the 105 mm file is part of it.
- Whether the hook thickness and 20.5 mm spacing match the real board; measure a slot and the board before the first print.
- How much the shelf will carry: no load test yet. Hang it empty, then add weight in steps.
- The hook's tab is 4.5 wide; check it enters the slot with the board's real slot width.

## Mason-jar lid holder

A cradle that holds jar lids standing on edge, faces parallel to the board, like plates in a rack. The stack is 1¼″ deep, front to back. The lids' top 2⅜″ stands clear of the walls, so you take one out with a finger and thumb. Same hooks as the round shelf, so it hangs the same way.

[![Mason-jar lid holder, three-quarter view and plan](/static/skadis/previews/mason_lid_holder.png)](/static/skadis/previews/mason_lid_holder.png)

**I read "1¼″ deep" as the stack's depth**, not how far the holder sticks out from the board. If you meant the latter, say so: it would hold fewer lids and the numbers below change.

This one is mine, so it is generated: `public/static/skadis/generate_lid_holder_stl.py` makes the STL and the preview and prints the numbers below. Change a constant and re-run (`pip install manifold3d trimesh numpy matplotlib scipy networkx`). The hooks are copied from the round shelf's measurements.

### Numbers

Inches for what you measure or buy, millimetres in brackets where the printer cares. **(chosen)** is my choice, **(derived)** comes out of the script, **(est.)** is a guess.

| Item | Size | Note |
|---|---|---|
| Lid diameter held | 3.50″ (88.9) **(stated)** | Your "approx 3.5″". Wide-mouth flat lids are nearer 3.4″ and bands nearer 3.5″, from memory **(est.)**: measure yours. |
| Clearance, each side | 0.10″ (2.5) **(chosen)** | So the cradle is 3.70″ (94.0) inside. |
| Stack depth, inside | 1.25″ (31.75) **(stated)** | Front lip to back plate. |
| Cradle | Circular inside, 4 wall, 3 floor (mm) **(chosen)** | 4.02″ (102.0) outside. A lid sits on the lowest point of the circle. |
| Wall height | 1¼″ (31.75) **(chosen)** | Below the lid's centre, so the lid lifts straight out: the opening at the top is 86.6 mm against the lid's 83.2 mm there **(derived)**. |
| Front lip | ⅞″ (22.2), 4 thick **(chosen)** | Lower than the walls so the lids' faces are easy to reach. |
| Back plate | 1¾″ (44.45), 4 thick **(chosen)** | Tall enough to carry the upper hook with 8 mm to spare. |
| Hooks | As the round shelf | Two, 4.5 wide, 10 long, 20.5 apart sideways and 20 up **(derived from the shelf's STL)**. |
| Overall | 1.96 × 3.99 × 1.75″ (49.8 × 101.4 × 44.5) **(derived)** | Hooks included. |
| Solid volume | 34.7 cm³ **(derived)** | About 44 g if solid PETG, less with 15% infill. |
| Capacity | About a dozen flat lids, or three bands **(est.)** | Assuming a flat lid is about 0.1″ thick and a band about 0.4″. Measure them. |

The underside is cut flat (20 mm wide) so it sits on the bed. The curved floor would otherwise touch only along a line.

### Printing

As modelled, like the round shelf: floor on the bed, opening up, tree supports under the hooks, PETG, 0.2 mm layers, 3 walls, 15% infill. The hook is the same untested design as the shelf's; lids are light, so the load is small.

### Open questions

- Is "1¼″ deep" the stack depth? (See above.)
- The real lid and band diameters. If lids and bands are mixed, the clearance may be too loose for the lids; print one holder per size rather than one for both.
- How far a short stack leans sideways in the cradle. The slack is 2.5 mm a side at the bottom, more higher up; print one and try it with two lids.
- The hooks have the round shelf's open questions: slot width, board thickness, spacing.

## Adding another organizer

1. For someone else's STL: put it in `public/static/skadis/` with a plain name (no spaces), and run `python3 tools/skadis/stl_report.py public/static/skadis/<name>.stl`. It prints the sizes and writes `previews/<name>.png`. It assumes a round tray whose axis is Z and hooks behind it along −X, so for another shape read the report's bounding box and edit the table by hand. For one of mine, write a generator beside the STL, as the lid holder has, and reuse its `hook()`.
2. Add a row to the list and a section with its numbers, evidence tags and credit line.
3. If the designer's licence needs credit, give it.
