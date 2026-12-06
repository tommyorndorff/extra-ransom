---
title: 'Sonos Beam (Gen 2) Under-TV Hanger for an LG B6E'
date: 2026-12-05T00:00:00.000Z
sidebar:
  order: 10
---

Two printed straps that hang a Sonos Beam (Gen 2) under a wall-mounted LG B6E 55″, with no new holes in the wall or the TV. Each strap uses one of the TV's two **bottom VESA screws**, runs down behind the TV's bottom edge, slants inward and ends in a foot behind the Beam with a shelf under it. A screw goes up through the shelf into one of the two threaded inserts in the Beam's **bottom**. The inserts are 6″ apart and the VESA holes are 300 mm apart, which is what the slant is for.

> **Status (2026-12-05):** designed, not printed or hung. The STLs are watertight and the generator's fit checks pass. Every dimension that sets the strap is now measured; what is left to check on the wall is listed under [Check on the wall](#check-on-the-wall).

[![Rear elevation: two straps run from the TV's bottom VESA holes, 300 apart, down and inward to feet under the Beam, 152.4 apart](/static/sonos-beam-mount/beam-mount-elevation.svg)](/static/sonos-beam-mount/beam-mount-elevation.svg)

## Where it came from

Two earlier designs were the starting point; neither is reproduced here.

- **A wall mount for the Beam (STL, 124 × 250 × 110 mm).** A 4 mm base flange, and an upright plate with two Ø8 holes **150 mm** apart. That matches the 6″ insert spacing, but I had guessed they were on the Beam's back; they are in the **bottom**, so this design differs from it.
- **A hanger-style bracket (sliced project, shape recovered from the toolpaths).** A thin upright about 259 mm long and 97 mm tall, with two screw lugs 170 mm apart, printed on a Bambu X1E with 0.2 mm layers, 6 walls and 25% infill. Those settings are the ones suggested below.
- **Thangs: [Sonos Beam (Gen 2) to LG C1 hanging mount](https://thangs.com/designer/robojoos/3d-model/Sonos%20Beam%20%28Gen%202%29%20to%20LG%20C1%20hanging%20mount-1051399) ([archive](https://web.archive.org/web/2024/https://thangs.com/designer/robojoos/3d-model/Sonos%20Beam%20%28Gen%202%29%20to%20LG%20C1%20hanging%20mount-1051399)).** The same idea for a C1 on its stand: the Beam takes a #10-32 × ½″ screw, the mounts reuse the TV's stand screws, and the front of the Beam ends up flush with the front of the TV.

The Sonos specifications are from the [Beam guide](https://www.sonos.com/en-us/guides/beam) ([archive](https://web.archive.org/web/2024/https://www.sonos.com/en-us/guides/beam)): 651 × 100 × 68 mm (25.63 × 3.94 × 2.68″), 2.88 kg. The guide does not give the insert spacing; the 6″ is measured on this Beam.

## Design

All sizes are millimetres. **(stated)** is from a spec or from a measurement of the Beam, **(est.)** is my estimate, **(chosen)** is mine.

| Item | Size | Note |
|---|---|---|
| TV VESA, bottom row | 300 apart, M6 **(stated)** | LG B6E 55″: 300 × 200. |
| VESA row to the TV's bottom edge | 152.4 (6″) **(stated)** | Measured. The slots trim ±12. |
| Beam inserts | 152.4 apart **(stated)**, #10-32 | In the bottom, 50.8 (2″) from the back face **(stated)**. |
| Gap, TV edge to Beam top | 25 **(chosen)** | Clear of the TV's lower edge. |
| Drop, VESA hole to the Beam's mid-height | 211.4 **(derived)** | 152.4 + 25 + 34. The Beam's bottom is 245.4 below the VESA hole. |
| Strap | 28 wide × 5 thick **(chosen)** | Straight for the first 60, then slants inward. |
| TV-side slot | Ø6.6, 24 long | M6 clearance, height-adjustable. |
| Shelf under the Beam | 28 wide × 5 thick, 65 deep | Ø5.0 hole for the #10-32 screw, through the shelf from below. The Beam's bottom sits on it. |
| Gusset | 25 × 25, 5 thick | Under the shelf, against the strap's foot. |
| Stiffener | 28 wide × 5 thick plate + 5 wide × 6 high centre rib, from 50.8 (2″) below the VESA hole to the foot **(chosen)** | T profile, glued to the strap's back face; see below. |

**How it carries the load.** The Beam weighs 2.9 kg, so each shelf holds about 14 N, about 50 mm out from the strap. That is roughly 0.7 N·m at the shelf's root, or about 6 MPa across the layers. PETG's layer bond is several times that, but it is the weakest point of the part, because the shelf prints standing up. The gusset and six walls are there for that reason. Print one and load it with something heavy before you hang the Beam on it.

**Stiffeners.** The straps flex under the Beam, since a 5 mm strap is thin for its 245 mm length. Two glue-on plates with the strap's own outline (same width, same slant) go on the **back** face, the side away from the Beam. Each has a centred **rib, 5 wide × 6 high**, running its whole length, so the section is a T: the plate is the flange and the rib is the stem. Bending stiffness of the glued strap + plate + rib, compared with the strap alone (calculated, not tested):

| Section | Thickness | Stiffness |
|---|---|---|
| Strap alone | 5 | 1× |
| Strap + 5 mm flat plate | 10 | 8× |
| Strap + 5 mm plate + 5 × 6 rib | 16 | 14× |
| Strap + 4 mm plate + 5 × 6 rib | 15 | 11× |

The rib adds about 75% over the flat plate for 8 cm³ of plastic, and puts the material where a bend loads it most. The rib tapers to nothing over its first 24 mm so there is no sharp step at the plate's top edge. The plates start **50.8 mm (2″) below the VESA hole**, so there is no added thickness where the strap sits between the TV and the wall mount. The Beam's back face and the shelf are on the strap's front face, so they are not affected. Set `STIFF_T`, `RIB_W`, `RIB_H` or `STIFF_START` to change it. If it is still not stiff enough, the fallback is an aluminium flat bar or a wood strip along the same face.

**The Beam's back sits at the TV's back plane.** The strap lies behind the TV (y from −5 to 0) and the Beam's back face rests against it, so the Beam is 100 deep under a TV that is about 47 deep at its lower edge. Expect the Beam to stand about 50 mm proud of the TV's bottom edge. The Thangs mount puts it flush because its wall gap is bigger. Your wall-mount's depth sets what is possible here.

## Check on the wall

The two measurements that set the strap are in: the VESA row is **6″** above the TV's bottom edge (`VESA_ABOVE_EDGE` = 152.4) and the Beam's bottom inserts are **2″** from its back face (`BEAM_HOLE_FROM_BACK` = 50.8), on a flat spot wide enough for the shelf. What is left:

1. **Whether the wall-mount's rail clears the strap.** The strap sits between the TV and the wall-mount's plate, so the M6 screws must be 5 mm longer than the ones you take out. If the rail extends below the bottom VESA row, raise `SLANT_START` or reshape the strap.

Edit the parameter block at the top of the generator and re-run it. It re-checks that the pads stay inside the Beam's length and that the slant does not fold back on itself.

## Files

| Part | Print | Note |
|---|---|---|
| [`beam_mount_right.stl`](/static/sonos-beam-mount/beam_mount_right.stl) | 1 | Strap down, shelf standing up. |
| [`beam_mount_left.stl`](/static/sonos-beam-mount/beam_mount_left.stl) | 1 | Mirror image. |
| [`beam_mount_stiffener_right.stl`](/static/sonos-beam-mount/beam_mount_stiffener_right.stl) | 1 | T-profile plate, glued to the right strap's back face. |
| [`beam_mount_stiffener_left.stl`](/static/sonos-beam-mount/beam_mount_stiffener_left.stl) | 1 | Mirror image. |
| [`generate_beam_mount.py`](/static/sonos-beam-mount/generate_beam_mount.py) | | Parameters, STLs, previews, elevation SVG (`pip install manifold3d trimesh numpy matplotlib`). |

[![Preview of the right strap](/static/sonos-beam-mount/previews/beam_mount_right.png)](/static/sonos-beam-mount/previews/beam_mount_right.png)

**Print:** PETG, 0.2 mm layers, **6 walls, 25% infill**, no supports, strap face down. The strap's load runs along its layers, which is the strong direction; the shelf stands up from it, which is not (see above).

**Hardware:**

- 2× #10-32 × ½″ pan-head screws, for the Beam. The shelf is 5 thick, so they bite 7.7 mm into the insert.
- 2× M6 screws, 5 mm longer than the ones they replace, for the TV.
- Cyanoacrylate (superglue), preferably gel, for the stiffeners. Scuff both faces with 120-grit and wipe with isopropyl first; PETG is a poor surface for glue.

**Stiffeners:** print as shipped, glue face on the bed and the rib up, no supports, same settings. Glue each plate to its strap's back face before hanging anything, lining up the edges, and clamp while it cures. The plate must be on the face **away from the shelf** (the shelf stands up from the front face). Check that there are 11 mm of clear space between the strap and the wall below the TV's edge; the plate and rib take it.

## Hang it

1. With the TV on the wall, take out one bottom VESA screw. Slide the strap's slot over the hole behind the wall-mount's plate and fit the longer M6 screw. Leave it a little loose. Do the other side.
2. Set the Beam on both shelves, its back against the straps, and run a #10-32 screw up through each shelf into the insert. Don't tighten yet.
3. Slide both straps up or down in their slots until the Beam is level and 25 mm under the TV, then tighten all four screws.
4. If the Beam can't reach the shelves, or hits the TV, change `GAP_BELOW_TV` and re-run the generator.

## Open questions

- Does the TV's HDMI/optical panel sit where the Beam would block it? Sanus-style soundbar brackets are reported to cover the ports on LG OLEDs.
- Does the wall-mount leave 5 mm between the TV and its rail?
- Is there 11 mm of clearance behind the strap, below the TV, for the plate and rib? If not, lower `RIB_H` or `STIFF_T`.
- Is a glued PETG stiffener enough, or does the strap still creep under the Beam? Not tested.
- Is the Beam's touch-control top reachable with a 25 mm gap? Sonos asks for at least 25 mm above it.

<!--
provenance:
  stated: [VESA row 6 in above the TV's bottom edge and inserts 2 in from the Beam's back (both measured by the user); Beam 651x100x68 mm, 2.88 kg (Sonos guide); inserts 6 in apart (measured by the user; inserts are in the bottom (stated by the user)); LG B6E 55 VESA 300x200 M6]
  derived: [Z_BEAM_BOTTOM = VESA_ABOVE_EDGE + GAP_BELOW_TV + BEAM_H; DROP = Z_BEAM_BOTTOM - BEAM_H / 2]
  est: []
  generator: public/static/sonos-beam-mount/generate_beam_mount.py
-->
