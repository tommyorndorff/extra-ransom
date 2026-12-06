---
title: 'Tower Section Joiners: Glued Pads and Bolted Bridges'
date: 2026-12-05T00:00:00.000Z
sidebar:
  order: 7
---

A way to lock the stacked sections of a 177 mm PETG tower together without gluing the sections to each other: small **saddle pads** are epoxied to the outside of the tube, one on each side of a seam, each carrying two **M4 heat-set inserts**. A flat **bridge plate** bolts across the seam to the four inserts. Unscrew the bridges and the tower comes apart for cleaning; the pads stay.

![The assembled pair: a tube stub, two pads and a bridge plate](/static/hydroponics-3d/previews/tower_joiner_assembled.png)

> **Assumptions.** The 177 mm is taken as the tube's **outer** diameter. If it is the inner diameter, measure the outside and enter that instead. The tube's real diameter, the insert and the screw are parameters in the generator, and none of the numbers below have been tested on a printed tower yet: print one pad and one bridge first and check the fit.

## The parts

| Part | Qty per joint | Notes |
|---|---|---|
| [`tower_joiner_pad.stl`](/static/hydroponics-3d/tower_joiner_pad.stl) | 2 per bridge: 6 with 3 bridges, 8 with 4 (one above the seam, one below, the same part) | 38 wide × 56 tall, chamfered corners, concave back cut to the tube, flat front, two M4 insert holes |
| [`tower_joiner_bridge.stl`](/static/hydroponics-3d/tower_joiner_bridge.stl) | 3 indoors, 4 outdoors or in wind | 38 × 118 × 8 mm flat plate, four counterbored M4 holes |
| M4 × 0.7 heat-set inserts, about 8 mm long | 4 per bridge | CNC Kitchen, Ruthex or Prusa style, about 6 mm outer diameter |
| M4 × 12 button-head screws (ISO 7380) | 4 per bridge | Stainless, because the tower is wet |
| Two-part structural epoxy | | See [Glue](#glue) |

**Parametric source:** [`generate_tower_joiner_stls.py`](/static/hydroponics-3d/generate_tower_joiner_stls.py). Edit the parameter block at the top and re-run (`pip install manifold3d trimesh numpy matplotlib`). It checks that each part is watertight and prints a fit table (insert floor, wall thicknesses, screw engagement) that fails if you push a number too far.

<img src="/static/hydroponics-3d/previews/tower_joiner_pad.png" width="260" align="right">

### Pad

- The back is a cylinder cut at **radius 88.85 mm** (tube radius 88.5 mm plus a 0.35 mm epoxy line), so it sits concentric with the tube and the glue line stays the same thickness across the whole pad.
- The flat front face is **11.65 mm** thick at the centre line and 13.7 mm at the pad edges, because the tube curves away. Insert holes are 5.6 mm wide and 9.6 mm deep (an 8.1 mm insert plus 1.5 mm for displaced plastic), 20 mm apart, leaving **at least 2.3 mm of PETG** between the bottom of a hole and the glue face.
- The pad is 56 mm tall on purpose: a taller pad spreads the load and cuts the peel stress at its ends, which is where a glued joint like this lets go first.
- The corners are 4 mm × 45° chamfers rather than fillets, so the part prints without overhangs.
- Because it is symmetric top to bottom, the same STL serves above and below the seam.

<img src="/static/hydroponics-3d/previews/tower_joiner_bridge.png" width="260" align="right">

### Bridge plate

- 8 mm thick, with the four screw holes at 20 mm across and 62 mm up and down (56 mm pad height plus the 6 mm gap).
- Each hole is 4.3 mm (a close M4 clearance, to keep slop down) with an 8.4 mm × 2.6 mm counterbore for the button head, which leaves 5.4 mm of plate under the head.
- An M4 × 12 screw puts about 6.6 mm of thread into an 8.1 mm insert and stops 3 mm short of the bottom of the hole.

If the seam on your tower has a lip or a larger gap, change `JOINT_GAP` and regenerate both parts. The tube diameter matters less than you'd think: across a 38 mm pad, a 1 mm error in radius changes the glue line by only about 0.02 mm. Still measure it, and use a gap-filling epoxy.

## Printing

| | Pad | Bridge |
|---|---|---|
| Orientation | **Upright**, tower axis up: the concave face is then a vertical wall and needs no support, and the insert holes print horizontal | **Flat**, counterbore side up |
| Material | PETG | PETG |
| Walls / infill | 5 or more perimeters, 40% or more gyroid or cubic, so the inserts sit in solid plastic | Same |
| Brim | Yes, 5 mm: the footprint is only 14 × 38 mm and the part is 56 mm tall | No |

- Heat-set insert holes shrink and vary by printer. Print a test coupon with holes from 5.4 to 5.8 mm and pick the one where the insert goes in with light pressure. Update `INS_HOLE_D`.
- Install the inserts **before** gluing. Heat from the iron would soften cured epoxy, and the floor under each insert is only 2.3 mm. Push them flush or a hair below the face so the plate sits on plastic and does not rock on the brass.
- Set the iron around the filament's print temperature plus 10–20 °C, push straight and slowly until the insert is flush, and stop. 
- The glue face is rough from layer lines, which helps the bond. Scuff it anyway (below).

## Glue

**Yes, epoxy works on PETG.** PETG is not a low-surface-energy plastic like polyethylene or polypropylene, so it can be bonded, but it needs a clean, scuffed surface. A published study on single-lap PETG joints found that surface treatment plus epoxy raised shear strength well above solvent-cleaned or abraded surfaces, and the joint failed in the plastic rather than the bond ([Springer](https://link.springer.com/article/10.1007/s40194-025-02048-9) ([archive](https://web.archive.org/web/2024/https://link.springer.com/article/10.1007/s40194-025-02048-9))). Epoxy is also the usual hobbyist recommendation for strength and for filling a small gap, which is what a curved pad on a not-quite-round tube needs.

What to buy:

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

1. **Install the inserts** in all the pads, then bolt each pair of pads to a bridge plate with four screws. Do a dry fit on the tube.
2. **Prep the tube and the pad faces.** Mark where each pair goes, centred over the seam with the gap on the seam. Scuff both the pad backs and the tube patches with 80–120 grit, then wipe with isopropyl alcohol and let it flash off. Do not touch the surfaces afterwards.
3. **Tape the front and the seam.** Painter's tape over the pad faces keeps squeeze-out off the inserts. Tape the seam and the underside of the bridge too, so no epoxy can glue the sections together or the plate to the pads. Seat the sections fully first, so the pads carry no dead weight. Mark each bridge with its own pad pair. Put a little wax or petroleum jelly on the screw threads, not on the glue surfaces.
4. **Mix the epoxy**, spread it about 0.5 mm thick on each pad back, then press the whole pad–bridge–pad assembly onto the tube in one move. Tape or strap it so it can't slide while it cures. If the tube is vertical, make sure the epoxy is thick enough that the pads do not slide down.
5. **Cure** at the datasheet temperature for the full time (typically 24 hours to full strength) before loading.
6. **Unbolt the bridges** to separate the sections; bolt them back to join them.

## Strength, roughly

These are hand estimates from the Opus review of this design, not test results.

- A 100 N gust at the top of a 1.8 m tower is about 180 N·m at the lowest seam. The section seat takes the compression; the bridges take the tension. With 3 bridges the worst one carries roughly **1 kN**.
- The bridge puts the screws in **shear**. Steel M4 screws are not the limit (about 4 kN each). Bearing on the 5.4 mm of plate under the counterbore is about 0.85 kN per screw, and insert pull-out is probably high hundreds of newtons or more.
- **The glue line in peel is the weak link.** The bridge pulls on one side of the pad, about 14 mm outside the glue line, so each pad is also twisted and its edge nearest the seam is pulled away from the tube. That is why the pad is 56 mm tall (edge stress falls roughly with the square of the height) and why the epoxy should form a small fillet around the pad edge.
- 3 pairs are adequate in a garage and marginal outdoors in gusts. Use 4 outdoors.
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
