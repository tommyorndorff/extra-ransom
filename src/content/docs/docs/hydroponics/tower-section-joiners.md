---
title: 'Tower Section Joiners: Glued Pads and Bolted Bridges'
date: 2026-12-05T00:00:00.000Z
sidebar:
  order: 7
---

A way to lock the stacked sections of a 177 mm PETG tower together without gluing the sections to each other: small **saddle pads** are epoxied to the outside of the tube, one on each side of a seam, each carrying one **M4 heat-set insert**. A flat **bridge plate** bolts across the seam to the two inserts. This is extra protection to keep the sections from walking apart, not the main support, so the parts are small. Unscrew the bridges and the tower comes apart for cleaning; the pads stay.

![The assembled pair: a tube stub, two pads and a bridge plate](/static/hydroponics-3d/previews/tower_joiner_assembled.png)

> **Assumptions.** The 177 mm is taken as the tube's **outer** diameter. If it is the inner diameter, measure the outside and enter that instead. The tube's real diameter, the insert and the screw are parameters in the generator, and none of the numbers below have been tested on a printed tower yet: print one pad and one bridge first and check the fit.

## The parts

| Part | Qty per joint | Notes |
|---|---|---|
| [`tower_joiner_pad.stl`](/static/hydroponics-3d/tower_joiner_pad.stl) | 2 per bridge: 6 with 3 bridges, 8 with 4 (one above the seam, one below, the same part) | 26 wide × 26 tall (a third of the face area of the first 38 × 56 draft), chamfered corners, concave back cut to the tube, flat front, one M4 insert hole |
| [`tower_joiner_bridge.stl`](/static/hydroponics-3d/tower_joiner_bridge.stl) | 3 indoors, 4 outdoors or in wind | 26 × 58 × 8 mm flat plate, two counterbored M4 holes |
| M4 × 0.7 heat-set inserts, about 8 mm long | 2 per bridge | CNC Kitchen, Ruthex or Prusa style, about 6 mm outer diameter |
| M4 × 12 button-head screws (ISO 7380) | 2 per bridge | Stainless, because the tower is wet |
| Two-part structural epoxy | | See [Glue](#glue) |

**Parametric source:** [`generate_tower_joiner_stls.py`](/static/hydroponics-3d/generate_tower_joiner_stls.py). Edit the parameter block at the top and re-run (`pip install manifold3d trimesh numpy matplotlib`). It checks that each part is watertight and prints a fit table (insert floor, wall thicknesses, screw engagement) that fails if you push a number too far.

<img src="/static/hydroponics-3d/previews/tower_joiner_pad.png" width="260" align="right">

### Pad

- The back is a cylinder cut at **radius 88.85 mm** (tube radius 88.5 mm plus a 0.35 mm epoxy line), so it sits concentric with the tube and the glue line stays the same thickness across the whole pad.
- The flat front face is **11.65 mm** thick at the centre line and 12.6 mm at the pad edges, because the tube curves away. The insert hole is 5.6 mm wide and 9.6 mm deep (an 8.1 mm insert plus 1.5 mm for displaced plastic), on the centre line, leaving **at least 2.1 mm of PETG** between the bottom of the hole and the glue face and about 10 mm of wall around it.
- The pad is only 26 mm tall, a third of the face area of the first draft (676 mm² against 2,128 mm²). That is enough for a backup, but a short pad concentrates peel stress at its ends, which is where a glued joint like this lets go first. If you want it to carry real load, make it taller (`PAD_H`) before wider.
- The corners are 3 mm × 45° chamfers rather than fillets, so the part prints without overhangs.
- Because it is symmetric top to bottom, the same STL serves above and below the seam.

<img src="/static/hydroponics-3d/previews/tower_joiner_bridge.png" width="260" align="right">

### Bridge plate

- 8 mm thick, with the two screw holes on the centre line, 32 mm apart (26 mm pad height plus the 6 mm gap).
- Each hole is 4.3 mm (a close M4 clearance, to keep slop down) with an 8.4 mm × 2.6 mm counterbore for the button head, which leaves 5.4 mm of plate under the head.
- An M4 × 12 screw puts about 6.6 mm of thread into an 8.1 mm insert and stops 3 mm short of the bottom of the hole.

If the seam on your tower has a lip or a larger gap, change `JOINT_GAP` and regenerate both parts. The tube diameter matters less than you'd think: across a 26 mm pad, a 1 mm error in radius changes the glue line by only about 0.02 mm. Still measure it, and use a gap-filling epoxy.

## Printing

| | Pad | Bridge |
|---|---|---|
| Orientation | **Upright**, tower axis up: the concave face is then a vertical wall and needs no support, and the insert holes print horizontal | **Flat**, counterbore side up |
| Material | PETG | PETG |
| Walls / infill | 5 or more perimeters, 40% or more gyroid or cubic, so the inserts sit in solid plastic | Same |
| Brim | Yes, 5 mm: the footprint is only 13 × 26 mm and the part is 26 mm tall | No |

- Heat-set insert holes shrink and vary by printer. Print a test coupon with holes from 5.4 to 5.8 mm and pick the one where the insert goes in with light pressure. Update `INS_HOLE_D`.
- Install the inserts **before** gluing. Heat from the iron would soften cured epoxy, and the floor under each insert is only 2.1 mm. Push them flush or a hair below the face so the plate sits on plastic and does not rock on the brass.
- Set the iron around the filament's print temperature plus 10–20 °C, push straight and slowly until the insert is flush, and stop. 
- The glue face is rough from layer lines, which helps the bond. Scuff it anyway (below).

## Glue

**Yes, epoxy works on PETG.** PETG is not a low-surface-energy plastic like polyethylene or polypropylene, so it can be bonded, but it needs a clean, scuffed surface. A published study on single-lap PETG joints found that surface treatment plus epoxy raised shear strength well above solvent-cleaned or abraded surfaces, and the joint failed in the plastic rather than the bond ([Springer](https://link.springer.com/article/10.1007/s40194-025-02048-9) ([archive](https://web.archive.org/web/2024/https://link.springer.com/article/10.1007/s40194-025-02048-9))). Epoxy is also the usual hobbyist recommendation for strength and for filling a small gap, which is what a curved pad on a not-quite-round tube needs.

**What I'm using: 3M Scotch-Weld DP2216 B/A Gray.** It is a toughened, flexible, paste-type structural epoxy, which suits this joint because peel at the pad edges is the weak link. It does not sag on a vertical tube, and its working time is long (roughly 90 minutes; confirm on the datasheet), so a pad pair can be placed and bolted up without a rush. Expect about a day before handling and about a week to full strength at room temperature, longer in a cold garage. It is not rated for drinking-water contact, which is acceptable because the pads are on the outside of the tube; keep squeeze-out away from the inside of the seam. I have not yet confirmed that 3M lists PETG for it, so run the peel test below before trusting it. It is a 2:1 product, so it needs a 2:1 dispenser; a 1:1 dispenser will not meter it correctly.

**Budget alternatives that fit the same dispenser.** I could not find a verified cheaper third-party cartridge, so treat these as criteria, not recommendations:

- The cartridge must be the **same mix ratio as your dispenser** (EPX-style plungers are ratio-specific), and the same cartridge size.
- Pick a **toughened or flexible** formulation with 30 minutes or more of working time. Skip anything sold as "5-minute" or "rapid".
- Generic 50 mL "AB structural epoxy" cartridges sold online are far cheaper than 3M's, but their strength, working time and filler are unverified. Treat them as unproven until they pass the peel test.
- 3M's rigid DP420 (2:1, about 20 minutes working time) fits a 2:1 dispenser but is not cheaper, so it is a different option, not a budget one.
- The cheapest dependable route is a **hand-mixed syringe epoxy** with a 30-minute working time, such as Devcon 2 Ton Clear. It needs no dispenser, but you mix it yourself at the stated ratio.

General selection notes, whichever you use:

What to look for in any epoxy:

- **A structural two-part epoxy with a 30–60 minute working time.** You need the time to place three or four pads and bolt the jig on. Avoid 5-minute epoxy: it sets before you finish, and it is brittle.
- **Gap-filling** with a bond line up to about 0.5 mm, because the pads are drawn with a 0.35 mm line and a printed tube is never perfectly round. Thickened or putty-style epoxy is fine; avoid metal-filled putties in a hydroponic system.
- **The tower is wet, so look for NSF/ANSI 61 or FDA 21 CFR 175.300 on the datasheet** if you want to be careful. The pads are outside the tube, so the glue should never touch nutrient solution, but a seam can weep. See [Epoxy and food safety](/docs/hydroponics/sourcing-in-the-usa/#epoxy-and-food-safety).

Alternatives:

- **Methacrylate structural adhesives** (the "plastic bonder" type, in a dual cartridge) are marketed for PETG and ABS and tolerate peel better than epoxy ([Permabond](https://permabond.com/how-to-bond-3d-printed-parts/) ([archive](https://web.archive.org/web/2024/https://permabond.com/how-to-bond-3d-printed-parts/))), but they smell strongly, cost more, and I found no independent PETG numbers. Reasonable if you expect the pads to see a lot of peel.
- **Cyanoacrylate** is good for a tack-down, not for the bond: it does not fill gaps and is brittle.
- **Plain solvent cement** (PVC or ABS cement) does not weld PETG. Skip it.

Whichever you pick, glue two scrap pieces first and try to peel them apart, since lap-shear data does not predict peel ([Hackaday](https://hackaday.com/2025/01/30/comparing-adhesives-for-gluing-petg-prints) ([archive](https://web.archive.org/web/2024/https://hackaday.com/2025/01/30/comparing-adhesives-for-gluing-petg-prints))). Check the datasheet's cure time and temperature: epoxy is slow below about 15 °C, and a garage in winter is below that.

## Assembly

The bridge plate doubles as the alignment jig, so the pads end up the right distance apart and flat to each other.

1. **Install the inserts** in all the pads, then bolt each pair of pads to a bridge plate with two screws. Do a dry fit on the tube.
2. **Prep the tube and the pad faces.** Mark where each pair goes, centred over the seam with the gap on the seam. Scuff both the pad backs and the tube patches with 80–120 grit, then wipe with isopropyl alcohol and let it flash off. Do not touch the surfaces afterwards.
3. **Tape the front and the seam.** Painter's tape over the pad faces keeps squeeze-out off the inserts. Tape the seam and the underside of the bridge too, so no epoxy can glue the sections together or the plate to the pads. Seat the sections fully first, so the pads carry no dead weight. Mark each bridge with its own pad pair. Put a little wax or petroleum jelly on the screw threads, not on the glue surfaces.
4. **Mix the epoxy**, spread it about 0.5 mm thick on each pad back, then press the whole pad–bridge–pad assembly onto the tube in one move. Tape or strap it so it can't slide while it cures. If the tube is vertical, make sure the epoxy is thick enough that the pads do not slide down.
5. **Cure** at the datasheet temperature for the full time (typically 24 hours to full strength) before loading.
6. **Unbolt the bridges** to separate the sections; bolt them back to join them.

## Strength, roughly

These are hand estimates from the Opus review of this design, not test results.

- A 100 N gust at the top of a 1.8 m tower is about 180 N·m at the lowest seam. The section seat takes the compression; the bridges take the tension. With 3 bridges the worst one carries roughly **1 kN**.
- The bridge puts the screws in **shear**. Steel M4 screws are not the limit (about 4 kN each). Bearing on the 5.4 mm of plate under the counterbore is about 0.85 kN per screw, and insert pull-out is probably high hundreds of newtons or more. With one screw per pad a 1 kN bridge load is about 1 kN per screw, which is at the edge of those figures, so the small bridge is for backup duty only.
- **The glue line in peel is the weak link, and the small pads make it weaker.** The bridge pulls on one side of the pad, about 14 mm outside the glue line, so each pad is also twisted and its edge nearest the seam is pulled away from the tube. With roughly a third of the glue area and a 26 mm height, the same load puts about three times the average stress on the glue and more at the pad ends. Form a small epoxy fillet around the pad edge to help. The smaller pads are a deliberate choice for a backup that keeps sections from walking apart; if the tower sees real wind, the old numbers no longer apply, so go back to the taller pad or add bridges.
- With 3 pairs the load per pad drops, so 4 is the safer count outdoors. Treat any of this as unproven until the peel test passes.
- Fast epoxies (5–30 minute) can lose strength at modest temperatures. PETG itself softens near 80 °C, and a dark tower in direct summer sun can approach that, so prefer a slower, toughened epoxy and keep the tower in shade, or print the pads and bridges in ASA.
- If you ever reprint the sections, lugs or a flange printed into each section would carry this load without relying on glue in peel.

## Open questions

- The tube's real outer diameter, and whether it is round. Measure at the seam in at least three places and set `TUBE_OD`.
- Whether the sections' own seam has a lip or step that changes how the pads sit.
- The exact insert and screw you buy. If they differ from M4 × 8.1, update `INS_HOLE_D`, `INS_LEN` and `SCREW_LEN` and read the fit table.
- No joint has been printed or loaded yet. Print a pad and a bridge, glue a pad to a scrap piece of tube, and pull on it.
- Slop: plastic creep under the screw heads may let a bridge slip a few tenths of a millimetre after the preload relaxes. If that matters, add a small boss on the plate that keys into a pocket in each pad.

<!--
provenance:
  generator: public/static/hydroponics-3d/generate_tower_joiner_stls.py
  stated: tube diameter ~177 mm (assumed OD); PETG; heat-set inserts; independent PETG bridge pieces
  derived: pad and bridge dimensions, insert floor, screw engagement
  est.: strength figures, epoxy bond line, hole diameter for the inserts
-->
