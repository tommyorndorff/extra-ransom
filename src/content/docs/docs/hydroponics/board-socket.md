---
title: 'Plywood Board Socket with Angled Peg'
date: 2026-12-27T00:00:00.000Z
sidebar:
  order: 8
---

A printed sleeve that slides over the end of a **¾″ × 1¼″ plywood board** and carries a short round peg, set at a slight angle, on the closed end. It replaces the ring-shaped socket on an earlier part with a rectangular one; the peg and the angle are kept exactly.

<img src="/static/hydroponics-3d/previews/board_socket_peg.png" width="260" align="right">

> **Assumptions.** The board is taken as exactly 0.75″ × 1.25″. Plywood sold as ¾″ is often nearer 0.70″, so **measure your board with calipers** and set `BOARD_W` and `BOARD_L` in the generator before printing. The socket depth (40 mm) and the 3 mm walls are my choices, not from the original.

## The part

| Feature | Value |
|---|---|
| Socket | 19.35 × 32.05 mm (the board plus 0.3 mm for printed ASA), 40 mm deep, open at the bottom, with a 0.8 mm lead-in chamfer at the mouth |
| Walls | 3 mm, with 3 mm rounded vertical corners; the outside is 25.35 × 38.05 mm |
| Ceiling | At least 4 mm of plastic between the board end and the shoulder, measured at the low side of the slope |
| Peg | 9.64 mm across, 4.0 mm long, perpendicular to the shoulder |
| Angle | The shoulder is tilted **8°** from the board axis and falls toward the **1¼″ wide face**, so the peg leans straight out of that face. `TILT_AZIMUTH` turns it (0 is the wide face, 90 is the narrow one, 45 is the diagonal the original used) |
| Size | 25.4 × 38.0 × 50.4 mm |

The peg diameter, length and 8° angle were measured from the original part's model; everything else is new.

[`board_socket_peg.stl`](/static/hydroponics-3d/board_socket_peg.stl) · print 1 · no hardware · source [`generate_board_socket_stl.py`](/static/hydroponics-3d/generate_board_socket_stl.py) (`pip install manifold3d trimesh numpy matplotlib`; it checks the part is watertight)

## Printing

| | |
|---|---|
| Orientation | **Open end on the bed, peg up.** The load runs along the board axis, so it squeezes the layers together instead of pulling them apart. The peg's 8° lean needs no support |
| Material | ASA: it holds a steady load without creeping the way PLA or PETG do, and it takes heat and UV |
| Walls / infill | 6 or more perimeters (the 3 mm wall is then almost solid), 6 top and bottom layers, 100% infill or at least 60% gyroid |
| Temperatures | Nozzle 250–260 °C, bed 95–100 °C, enclosed or at least draft-free |
| Cooling | Fan 0–20%, but 60–100% for the ceiling bridge only |
| Brim | 6–8 mm, to stop the corners of the 25 × 38 mm footprint lifting |
| Bridge | The ceiling is a 19 × 32 mm bridge. Slow it to about 25 mm/s |

- Print the bottom 15 mm of the socket first and slide a plywood offcut into it before committing to the full part.
- If the load is heavy, raise `FLOOR_MIN` to 6–8 mm for a thicker ceiling.
- The peg meets the shoulder with a sharp corner. Because the peg leans, a base fillet would strengthen it; there isn't one yet.
- Nothing holds the board in the socket except the fit. Add a set-screw hole if the board needs to stay put under a pull.
