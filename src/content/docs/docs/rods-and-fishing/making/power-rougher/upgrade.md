---
title: "Upgrade: twin-cutter power rougher"
sidebar:
  order: 1
  label: Upgrade (twin cutters)
---

The bigger machine, kept in case the [trim router rougher](/docs/rods-and-fishing/making/power-rougher/) proves too slow. It is a powered machine that turns split or sawn cane strips into rough 60° triangles, ready for heat treating and then planing or milling. **Designed, not built.** Nothing here has cut cane yet.

The [machines surveyed](/docs/rods-and-fishing/making/power-rougher/machines-surveyed/) page covers what is sold and what people have built.

## What it does

- Takes a strip with its nodes flattened, **enamel side down** on a flat bed.
- Cuts both bevels in **one pass** with two 60° milling cutters side by side on one arbor.
- **Feeds the strip itself** with two driven rubber rollers, so hands stay away from the cutters.
- Sets the finished height, flat to apex, anywhere from 0.080″ to 0.250″ (a hex rod 0.16″ to 0.50″ flat to flat).
- Takes strips up to 0.40″ wide.

## The design choices

| Choice | Why | What was passed over |
|---|---|---|
| Two 60° double-angle cutters, touching | The space between their rims is a 60° valley, so one pass makes both faces and the apex | Router with one bit and several passes: simpler, but every strip is handled six to eight times (3 + 3 for tips and mids, 4 + 4 for butts: see the trips table on the main page) |
| Flat bed, enamel down | The enamel is the reference for every strip size, with no grooved bed per size | V bed with the strip apex down |
| Belt-driven arbor with a bearing each side of the cutters | DIY builders report vibration and runout from big cutters on router collets and long arbors | Router chamfer-bit stacks, which are also reported to be off 60° |
| Zero-clearance insert | Supports the whole finished face right at the cut | A bed relieved under the cutter, reported to let the strip chatter |
| Both feed rollers driven | Steady feed against the cutter; burns and divots are blamed on stopping and uneven hand feed | Push sticks and a hand pull |
| Self-centering jaws | Both faces come out equal whatever the raw width | A fixed fence, set per batch |

[![Section across the bed at the cutters](/static/rod-tools/power-rougher/rougher-section.svg)](/static/rod-tools/power-rougher/rougher-section.svg)

## How the cut works

A double-angle cutter's rim is a V. A 2¾″ × ½″ × 1″-bore 60° cutter has flanks 0.433″ deep **(derived)**. Put two face to face and the flanks that meet form a 60° valley: the finished strip's two bevels and its apex. The arbor sits 0.942″ + *h* above the bed **(derived)**, where *h* is the finished height.

The outer tips of the valley reach *below* the bed surface, by 0.183″ to 0.353″. They run in two slots in a replaceable insert. The strip of insert left between the slots is exactly as wide as the finished enamel face, so there is one insert for each size, plunged by the cutters at that size's setting.

[![The cut at three strip sizes](/static/rod-tools/power-rougher/rougher-strips.svg)](/static/rod-tools/power-rougher/rougher-strips.svg)

| Insert | Height *h* | Enamel face | Hex flat to flat | Arbor over bed |
|---|---:|---:|---:|---:|
| Tip | 0.110″ | 0.127″ | 0.220″ | 1.052″ |
| Mid | 0.170″ | 0.196″ | 0.340″ | 1.112″ |
| Butt | 0.230″ | 0.266″ | 0.460″ | 1.172″ |

Pick a setting about 0.030″–0.060″ over the largest final height in the section, the leftover DIY builders report **(est.)**. It cuts straight, not tapered.

## Layout

[![Side view](/static/rod-tools/power-rougher/rougher-side.svg)](/static/rod-tools/power-rougher/rougher-side.svg)

[![Plan view](/static/rod-tools/power-rougher/rougher-plan.svg)](/static/rod-tools/power-rougher/rougher-plan.svg)

## Numbers

| Item | Value | Tag |
|---|---|---|
| Cutters | 2.75″ × 0.5″, 1″ bore, 60°, HSS | (stated) |
| Teeth per cutter | about 20 | (est.) |
| Spindle speed | 4,600 rpm (4″ sheave on a 3450 rpm motor, 3″ on the arbor) | (derived) |
| Tip speed | about 3,300 ft/min | (derived) |
| Feed | 1″ per second, adjustable; a 5′ strip takes a minute | (est.) |
| Chip per tooth at that feed | about 0.017 mm | (est.) |
| Height adjustment | about 0.001″ per dial mark, 0.018″ per turn | (derived) |
| Bed | 3″ × 24″, pivoting 11″ before the cutter; 1.9° of tilt at most | (derived) |
| Rollers | 1″ diameter, 3.9″ apart, about 19 rpm, 5 lbf spring each | (est.) |
| Cutting force, worst case | about 4 N | (est.) |
| Roller pull available | about 18 N | (est.) |
| Shortest strip it can feed | about 6″ | (est.) |

The force figures rest on assumed values for cane's cutting energy and for rubber-on-cane friction. They say the rollers have plenty in hand on paper, and nothing more.

## The parts that matter

**Arbor.** A 1″ keyed shaft, 10″ long, in two UCFL205-16 two-bolt flange bearings on the outside of two ¾″ plywood cheeks, 4″ apart. The cutters sit in the middle, clamped between 1″-bore spacers 1⅝″ across. Spacers any larger would rub the bed. The bearing's speed rating needs checking on the maker's datasheet: the only figure found was 5,900 rpm, from a search summary for the metric version.

**Bed and height.** Two layers of ¾″ Baltic birch with a UHMW wear strip and a pocket for the insert (3″ × 4″ × ½″ Delrin). It swings on a ⅜″ pin at the infeed end. A ¼-28 screw on a side ear 10½″ past the cutter bears on the base, and a spring holds the bed down onto it. The printed dial has 18 marks, read against a bent-wire pointer.

**Rollers.** Each rides on a swing arm, spring loaded, with its roller edge 0.12″ clear of the cutters. A 12 V gear motor turns both pivot shafts with one timing belt, and a second belt runs down each arm, so the arms can lift without changing belt length. A PWM controller with a reversing switch sets the speed. The outfeed roller has a 60° groove that rides the new apex and holds the strip on line.

**Guide.** Two printed jaws on racks, turned by one pinion, so they always open the same amount each side. A rubber band over the top posts closes them on the strip. It sits in a pocket in the bed before the infeed roller.

**Motor and guards.** A ¾ hp TEFC motor on a hinged plate under the base, its weight tensioning the V-belt. A magnetic paddle switch that a knee or a hand can hit. A ¼″ polycarbonate hood over the cutters with a 2½″ dust port, a chip chute under the insert and a closed belt guard.

**Frame.** A ¾″ plywood base about 26″ × 13″; cheeks joined to it with Festool Dominos and screws, with a cross brace.

**Where the Sherline comes in.** Facing the spacers so the cutters run true, and turning the pivot pin and roller shafts.

## Printed parts

Generated by `generate_power_rougher_stls.py`, which checks the guide for clashes at five openings.

| Part | Print | Material |
|---|---:|---|
| [Guide tray](/static/rod-tools-3d/rougher_guide_tray.stl) | 1 | PETG |
| [Guide lid](/static/rod-tools-3d/rougher_guide_lid.stl) | 1 | PETG |
| [Guide rack](/static/rod-tools-3d/rougher_guide_rack.stl) | 2 | PETG |
| [Guide blade](/static/rod-tools-3d/rougher_guide_blade.stl) | 2 | PETG |
| [Guide pinion](/static/rod-tools-3d/rougher_guide_pinion.stl) | 1 | PETG |
| [Height dial](/static/rod-tools-3d/rougher_height_dial.stl) | 1 | PETG |
| [Infeed roller](/static/rod-tools-3d/rougher_roller_infeed.stl) | 1 | TPU |
| [Outfeed roller](/static/rod-tools-3d/rougher_roller_outfeed.stl) | 1 | TPU |

The [script](/static/rod-tools-3d/generate_power_rougher_stls.py) holds the dimensions.

## Bill of materials

Only the cutter price was read on a seller's page (2026-12-26). The rest are estimates to be priced before ordering.

| Item | Qty | Cost | Tag |
|---|---:|---:|---|
| [Qualtech 60° double-angle cutter, 2¾″ × ½″ × 1″](https://drillsandcutters.com/2-3-4-x-1-2-x-1-60-degree-hss-double-angle-cutter/) | 2 | $136.20 | (stated) |
| Motor, ¾ hp, 3450 rpm, TEFC | 1 | $180.00 | (est.) |
| Sheaves (4″ and 3″) and V-belt | 1 set | $35.00 | (est.) |
| 1″ keyed shaft | 1 | $25.00 | (est.) |
| UCFL205-16 flange bearings | 2 | $30.00 | (est.) |
| 1″ arbor spacers, collars and shims | 1 set | $20.00 | (est.) |
| 12 V gear motor, PWM reversing controller, supply | 1 set | $50.00 | (est.) |
| Timing belts, pulleys, ¼″ shafts, small bearings | 1 set | $35.00 | (est.) |
| Baltic birch, ¾″ | ½ sheet | $60.00 | (est.) |
| UHMW strip and Delrin insert stock | 1 set | $35.00 | (est.) |
| Polycarbonate, ¼″ | 1 piece | $20.00 | (est.) |
| Magnetic paddle switch | 1 | $35.00 | (est.) |
| Screw, inserts, springs, pivot pin, fasteners, Dominos | | $30.00 | (est.) |
| PETG and TPU filament | | $10.00 | (est.) |
| **Total** | | **$701.20** | |

Commercial roughers were listed or reported at about $850 to $1,700, so this saves less than it might seem. The case for building is the one-pass cut with powered feed.

## Build sequence

1. Buy the cutters first. Measure the included angle, the thickness, the keyway and what the flanks do where the two touch.
2. Buy the motor, then lay out the belt run and the base slot to suit it.
3. Cut the cheeks as a pair, taped together, and bore the arbor holes in one setup. Fit the bearings and arbor.
4. Face the spacers and stack the cutters. Spin by hand, then check runout with an indicator.
5. Build the bed, pivot, screw and spring. Check the bed is parallel to the arbor side to side, and shim one pivot block if it is not.
6. Mount the motor, sheaves, belt guard and switch.
7. Print and fit the guide. Line its center up under the joint between the cutters.
8. Fit the roller arms and feed drive. Run them with no cutters turning first.
9. Make the hood and chute.

## Setup and test cuts

1. **Plunge an insert.** Lift both rollers. Drop the bed to its lowest, start the spindle, and raise the bed slowly to the setting. The cutters make their own slots.
2. **Zero the dial on a real strip.** Run scrap, then measure flat to apex with calipers or a depth gauge in a planing form. Move the pointer, not the math.
3. **Center the cut.** Measure both new faces. If they differ, move shims from one side of the cutter pair to the other.
4. Start with soft wood, then scrap cane, then nodes. Keep each pass to about 0.060″ of height; drop the setting in two passes for thick strips.
5. Run every strip at one setting before changing it. Feed each with the same end first.

Prepare strips first: split or saw to about ¼″ wide, flatten the nodes, take out sharp kinks and point the leading end.

## Safety

- The cutters turn against the feed. Never climb cut, and never run without both rollers bearing.
- Stand to one side. Builders report thrown strips, usually after a heavy cut.
- Hood closed whenever the spindle turns. Unplug to change cutters, inserts or shims.
- No gloves or loose sleeves near the rollers and belts.
- Clear a jam only with the machine stopped and unplugged.
- Collect the dust at the hood and wear a respirator. Cane dust and chips are fine and plentiful.

## Open questions

1. Do two stock cutters meet cleanly? A flat or radius on the rim, or relief on the side faces, could leave a fin at the apex or rub. No listing read states these.
2. Are the cutters really 60°? Measure; regrind or return if not.
3. Is 0.017 mm a tooth too light, so the cutter rubs and burns? Try a faster feed, or a smaller spindle speed.
4. Do the rollers hold the strip without slipping, and does the grooved roller bruise the apex?
5. How much do node sweeps upset the two face widths, with the guide 4″ ahead of the cut?
6. UHMW or Delrin for the insert, and how many settings does one survive?
7. The bearing speed rating.
8. **Taper, later.** A stepper on the height screw, stepped by an ESP32 counting roller turns, could rough a taper. Not designed; the pivot geometry would need correcting for.

<!--
provenance:
  status: designed, not built (2026-12)
  tags: "(stated) = read on a seller's or maker's page; (derived) = follows from stated or chosen values; (est.) = estimate, search summary or assumption"
  drawings: tools/woodworking/power_rougher_drawings.py -> public/static/rod-tools/power-rougher/
  printed_parts: public/static/rod-tools-3d/generate_power_rougher_stls.py
  sources:
    - "https://drillsandcutters.com/2-3-4-x-1-2-x-1-60-degree-hss-double-angle-cutter/ (price, size, material; teeth, keyway, tip flat and max rpm not stated)"
    - "Search summaries only: 20 teeth (another maker's same size); UCFL205 limiting speed 5900 rpm; UCFL205-16 bolt spacing 3 57/64 in"
    - "Design lessons: see machines-surveyed.md"
-->
