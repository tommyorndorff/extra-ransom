---
title: 'Sonos Beam (Gen 2) Under-TV Hanger for an LG B6E'
date: 2026-12-05T00:00:00.000Z
sidebar:
  order: 10
---

Two flat printed straps that hang a Sonos Beam (Gen 2) under a wall-mounted LG B6E 55″, with no new holes in the wall or the TV. Each strap uses one of the TV's two **bottom VESA screws**, through a fixed hole. It runs down behind the TV's bottom edge, slants inward and ends in a foot that lies flat against the Beam's back. A screw goes through the foot, from the wall side, into one of the two threaded inserts in the **centre of the Beam's back**, **8″ below the VESA hole**. The inserts are 6⅝″ apart and the VESA holes are 300 mm apart, which is what the slant is for.

> **Status (2026-12-10):** designed, not printed or hung. The STLs are watertight and the generator's fit checks pass. On 2026-12-10 the height-trim slot became a fixed hole, the insert spacing became 6⅝″, the drop to the Beam screw was set at 8″, the shelf under the Beam gave way to a screw into the Beam's back, and the glued stiffeners gave way to ribs printed with the strap, because the earlier straps sagged under the Beam. What is left to check on the wall is listed under [Check on the wall](#check-on-the-wall).

[![Rear elevation: two straps run from the TV's bottom VESA holes, 300 apart, down and inward to feet on the Beam's back, with screws 168.3 apart and 203.2 below the VESA holes](/static/sonos-beam-mount/beam-mount-elevation.svg)](/static/sonos-beam-mount/beam-mount-elevation.svg)

## Where it came from

Two earlier designs were the starting point; neither is reproduced here.

- **A wall mount for the Beam (STL, 124 × 250 × 110 mm).** A 4 mm base flange, and an upright plate with two Ø8 holes **150 mm** apart that screw into the Beam's back, as this design does. This Beam's inserts measure 6⅝″ (168 mm) apart, so that plate's holes don't match them.
- **A hanger-style bracket (sliced project, shape recovered from the toolpaths).** A thin upright about 259 mm long and 97 mm tall, with two screw lugs 170 mm apart (close to the 6⅝″ insert spacing), printed on a Bambu X1E with 0.2 mm layers, 6 walls and 25% infill. The settings below keep the layers and walls but use solid infill.
- **Thangs: [Sonos Beam (Gen 2) to LG C1 hanging mount](https://thangs.com/designer/robojoos/3d-model/Sonos%20Beam%20%28Gen%202%29%20to%20LG%20C1%20hanging%20mount-1051399) ([archive](https://web.archive.org/web/2024/https://thangs.com/designer/robojoos/3d-model/Sonos%20Beam%20%28Gen%202%29%20to%20LG%20C1%20hanging%20mount-1051399)).** The same idea for a C1 on its stand: the Beam takes a #10-32 × ½″ screw, the mounts reuse the TV's stand screws, and the front of the Beam ends up flush with the front of the TV.

The Sonos specifications are from the [Beam guide](https://www.sonos.com/en-us/guides/beam) ([archive](https://web.archive.org/web/2024/https://www.sonos.com/en-us/guides/beam)): 651 × 100 × 68 mm (25.63 × 3.94 × 2.68″), 2.88 kg. The guide does not give the insert spacing; the 6⅝″ is measured on this Beam.

## Design

All sizes are millimetres. **(stated)** is from a spec or from a measurement of the Beam, **(est.)** is my estimate, **(chosen)** is mine.

| Item | Size | Note |
|---|---|---|
| TV VESA, bottom row | 300 apart, M6 **(stated)** | LG B6E 55″: 300 × 200. |
| VESA row to the TV's bottom edge | 152.4 (6″) **(stated)** | Measured. |
| Beam inserts | 168.3 (6⅝″) apart **(stated)**, #10-32 | In the centre of the Beam's back **(stated)**, taken as mid-height, 34 up from its bottom **(est.)**. |
| Drop, VESA hole to the Beam screw | 203.2 (8″) **(stated)** | The Beam's bottom is 237.2 below the VESA hole. |
| Gap, TV edge to Beam top | 16.8 **(derived)** | 203.2 − 34 − 152.4. Sonos asks for 25 above the Beam. |
| Strap | 28 wide × 5 thick, flat **(chosen)** | Straight for the first 60, slants inward to the Beam's top, then straight down its back. The foot ends flush with the Beam's bottom. |
| TV-side hole | Ø6.6, round | M6 clearance. A fixed hole, not a slot: no height trim on the wall. |
| Beam-side hole | Ø6.0 **(stated)** | Through the foot into the insert. Loose on a #10-32 (4.8), which gives a little room to line up both inserts. |
| Ribs | Two edge ribs, 5 wide × 12 high, on the back face, from 50.8 (2″) below the VESA hole to the end of the foot **(chosen)** | Printed with the strap; flat above 50.8. See below. |

**How it carries the load.** The Beam weighs 2.9 kg, so each screw carries about 14 N, in shear through the 5 mm foot. The Beam's weight sits about 50 mm in front of the strap, so it also tries to tip forward: its lower back presses on the foot, and the screw takes about 20 N of pull. Both are small for a #10-32 screw in a metal insert. The strap prints flat, so the load runs along its layers, which is PETG's strong direction. Hang something heavy from one strap before you hang the Beam on it, and leave it for a day to see whether it creeps.

**Ribs.** A flat 5 mm strap sags under the Beam: the Beam's weight sits about 50 mm in front of the strap, which bends the strap's lower end down and back toward the wall, and the slant twists it as well. So from **50.8 mm (2″) below the VESA hole** down, each strap has **two edge ribs, 5 wide × 12 high**, printed as part of the strap on its back (wall-side) face. They follow both edges through the slant and join round the end of the foot, so the section is a channel 17 mm deep. Above that line the strap is flat on both faces, where it is clamped between the TV and the wall mount. The ribs ramp up from nothing over 24 mm so there is no sharp step where they start. The Beam screw's head sits in the channel between them, 18 mm wide, so the ribs run past it to the end of the foot, which is where the Beam pulls hardest. The front face, against the TV and the Beam, stays flat.

Bending stiffness of the section, compared with the flat strap (calculated, not tested):

| Section | Depth | Stiffness |
|---|---|---|
| Flat strap, 28 × 5 | 5 | 1× |
| Earlier glued T stiffener (5 plate + 5 × 6 rib) | 16 | 14× |
| **Two edge ribs, 5 × 12 (this design)** | 17 | about 21× |
| Two edge ribs, 5 × 10 | 15 | 15× |

Printing the ribs with the strap, rather than gluing on a stiffener, also removes the glue line, which PETG holds poorly and which can creep. Set `RIB_START`, `RIB_W` or `RIB_H` to change them. If they are still not stiff enough, deeper ribs help most (stiffness goes up roughly with the cube of the depth); the fallback is an aluminium angle along the back.

**The Beam's back sits at the TV's back plane.** The strap lies behind the TV (y from −5 to 0) and the Beam's back face rests against it, so the Beam is 100 deep under a TV that is about 47 deep at its lower edge. Expect the Beam to stand about 50 mm proud of the TV's bottom edge. The Thangs mount puts it flush because its wall gap is bigger. Your wall-mount's depth sets what is possible here.

## Check on the wall

The measurements that set the strap are in: the VESA row is **6″** above the TV's bottom edge (`VESA_ABOVE_EDGE` = 152.4), the drop from the VESA hole to the Beam screw is **8″** (`SCREW_DROP` = 203.2), and the Beam's back inserts are **6⅝″** apart (`BEAM_HOLE_DX`). What is left:

1. **How high the inserts sit in the Beam's back.** The generator takes them as mid-height, 34 mm up from the bottom (`BEAM_HOLE_UP`). That only moves the Beam and the gap under the TV (16.8 mm now), not where the screw goes into the strap.
2. **Whether the wall-mount's rail clears the strap.** The strap sits between the TV and the wall-mount's plate, so the M6 screws must be 5 mm longer than the ones you take out. If the rail extends below the bottom VESA row, raise `SLANT_START` or reshape the strap.

Edit the parameter block at the top of the generator and re-run it. It re-checks that the Beam clears the TV, that the strap is flat above `RIB_START`, that the screw head fits between the ribs, that the feet stay inside the Beam's length and that the slant does not fold back on itself.

## Files

| Part | Print | Note |
|---|---|---|
| [`beam_mount_right.stl`](/static/sonos-beam-mount/beam_mount_right.stl) | 1 | Strap with its ribs. |
| [`beam_mount_left.stl`](/static/sonos-beam-mount/beam_mount_left.stl) | 1 | Mirror image. |
| [`beam-mount-template-print.pdf`](/static/sonos-beam-mount/beam-mount-template-print.pdf) | | 1:1 templates, one US-letter landscape sheet per strap, with both holes, the rib outline, and where the TV's edge and the Beam fall. Print at 100% and check the 1″ and 100 mm scale bars. |
| [`generate_beam_mount.py`](/static/sonos-beam-mount/generate_beam_mount.py) | | Parameters, STLs, previews, elevation SVG, print template (`pip install manifold3d trimesh numpy matplotlib`; the PDF needs `rsvg-convert`). |

[![Preview of the right strap](/static/sonos-beam-mount/previews/beam_mount_right.png)](/static/sonos-beam-mount/previews/beam_mount_right.png)

**Print:** PETG, 0.2 mm layers, **6 walls, 100% infill**, no supports, front face on the bed and the ribs up. The parts are small, so solid infill costs little and stiffens the thin web; 25% infill leaves its middle mostly air. A stiffer filament such as PETG-CF also helps against sag.

**Hardware:**

- 2× #10-32 × ½″ pan-head screws, for the Beam. The foot is 5 thick, so they bite 7.7 mm into the insert.
- 2× M6 screws, 5 mm longer than the ones they replace, for the TV.
Check that there are 12 mm of clear space behind the strap, toward the wall, from 2″ below the VESA hole down; the ribs take it.

## Hang it

1. With the TV on the wall, take out one bottom VESA screw. Put the strap's hole over the VESA hole, behind the wall-mount's plate, and fit the longer M6 screw. Leave it a little loose. Do the other side.
2. Hold the Beam up with its back against the two feet, line the feet's holes up with the inserts, and run a #10-32 screw through each foot, from the wall side, into the insert.
3. Check that the Beam is level, then tighten all four screws.
4. If the Beam sits too high or too low, change `SCREW_DROP` and re-run the generator. The holes are fixed, so the height can't be trimmed on the wall.

## Open questions

- Does the TV's HDMI/optical panel sit where the Beam would block it? Sanus-style soundbar brackets are reported to cover the ports on LG OLEDs.
- Does the wall-mount leave 5 mm between the TV and its rail?
- Is there 12 mm of clearance behind the strap, from 2″ below the VESA hole down, for the ribs? If not, lower `RIB_H`.
- Are the ribs enough, or does the strap still creep under the Beam? Not tested.
- Are the inserts at the Beam's mid-height? If not, set `BEAM_HOLE_UP`.
- Is the Beam's touch-control top reachable with a 16.8 mm gap? Sonos asks for at least 25 mm above it.

<!--
provenance:
  stated: [VESA row 6 in above the TV's bottom edge (measured by the user); Beam 651x100x68 mm, 2.88 kg (Sonos guide); inserts in the centre of the Beam's back, 6 5/8 in apart (stated by the user, 2026-12-10; replaces the earlier "in the bottom, 6 in apart, 2 in from the back"); 8 in drop from the VESA hole to the Beam screw and a fixed TV-side hole instead of the slot (stated by the user, 2026-12-10); LG B6E 55 VESA 300x200 M6]
  derived: [Z_BEAM_BOTTOM = SCREW_DROP + BEAM_HOLE_UP; Z_BEAM_TOP = Z_BEAM_BOTTOM - BEAM_H; GAP_BELOW_TV = Z_BEAM_TOP - VESA_ABOVE_EDGE (16.8)]
  chosen: [flat from the VESA hole to 2 in below it, ribs allowed below (user, 2026-12-10, after the earlier printed brackets sagged down and back); two 5 x 12 edge ribs printed with the strap]
  est: [inserts at the Beam's mid-height (BEAM_HOLE_UP = 34)]
  generator: public/static/sonos-beam-mount/generate_beam_mount.py
-->
