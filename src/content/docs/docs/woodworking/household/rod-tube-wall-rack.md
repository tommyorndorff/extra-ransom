---
title: Garage Wall Rack for Fly-Rod Tubes
sidebar:
  order: 49
---

A **proposed** wall rack for rod tubes lying flat, **two deep**: two rails of **3D-printed modules** screwed to plywood backers **from the front, from inside each slot** (so you can add or take off one module at a time with the backers already on the wall), hung on one French cleat screwed into the studs. Each module is one sloped finger that forms the floor of one slot, so five slots take six modules. It holds **10 tubes** (5 levels of a front tube and a rear tube) in a 48″-wide garage-wall zone, and only the backers are cut from plywood. **Designed, not built**, and the wall numbers are read off a photo, so measure before you print.

> **Garage warning.** The tubes keep dust off, not heat. Swings of heat and humidity in a garage are hard on cane rods and on ferrule cement, so treat this as storage for tubes that are used often, and keep a rod you care about indoors. Heat is also why the modules are **ASA or PETG, never PLA**.

Labels: **(stated)** from the owner, **(est.)** read off the owner's photo (scaled by an 80″ door) or assumed, **(chosen)** a design decision, **(derived)** worked out from those. Everything you buy, drill or measure is in inches and screw gauge numbers; only the printable file is in millimetres, because slicers read millimetres.

## The space

| Item | Value |
|---|---|
| Width, tool wall to door trim | **48″** **(stated)** |
| Height of the zone | about **53″ to 96″** above the floor, 43″ **(est.)** |
| Above the door trim | the wall runs on about 17″ further right, at about 83″ to 96″ **(est.)**; not needed here |
| Garage-door track | along the top of the zone; its underside is about 96″ **(est.)**; **how far it sticks out is unknown, so measure it and its underside height 9¼″ out from the wall** |
| Doorbell | a black button about 36″ from the tool wall, its top about 57″ up **(est.)**; the stack is hung from **58″**, above it |
| Wall | painted drywall; studs assumed **16″ on centre** (not stated: find them) |

## The idea in a paragraph

Each slot is a channel **3¼″ wide and 6½″ long** (the biggest cap is 3.00″, and two tubes end to end take 6.0″). The channel's floor **falls toward the wall at 12°**, so the mouth is the high end: a tube that goes in rolls back to the end of the slot and cannot roll out. Two tubes fit end to end, a rear tube against the end of the slot and a front tube against it. **The rear tube can only come out after the front one.** A printed **module** is a back strip with one finger; stacked, the strips butt and each finger is the floor of its own slot and the ceiling of the slot below. Five slots need six modules per rail, twelve in all, **all the same part**. Each module's two screws are driven along the slot's axis from inside the slot above its finger, through a counterbored hole in the slot's end wall, into the backer.

[![The wall zone, with two rails, five levels and tubes of both lengths](/static/woodworking/rod-tube-wall-rack-layout.svg?v=20261226)](/static/woodworking/rod-tube-wall-rack-layout.svg?v=20261226)

[![One rail in side view: six printed modules in alternating colours on a plywood backer, with a close-up of the top two](/static/woodworking/rod-tube-wall-rack-rail.svg?v=20261227)](/static/woodworking/rod-tube-wall-rack-rail.svg?v=20261227)

[![One printed module: the back strip, the sloped finger, the two stepped screw holes along the slot axis and the end wall](/static/woodworking/rod-tube-wall-rack-module.svg?v=20261227)](/static/woodworking/rod-tube-wall-rack-module.svg?v=20261227)

[![The backer seen from the front: a centre line, where each module sits, and the cleat and spacer screws](/static/woodworking/rod-tube-wall-rack-backer.svg?v=20261227)](/static/woodworking/rod-tube-wall-rack-backer.svg?v=20261227)

[![Plan view of the rails, cleat and tubes, with a section through the French cleat](/static/woodworking/rod-tube-wall-rack-plan.svg?v=20261226)](/static/woodworking/rod-tube-wall-rack-plan.svg?v=20261226)

Regenerate the drawings with `python3 tools/woodworking/rod_tube_wall_rack_drawings.py` and the part with `python3 public/static/woodworking-3d/generate_rod_tube_rack_module_stl.py`.

## Numbers

| Item | Value |
|---|---|
| Tubes | 9′ 4-piece **31.98″** long with **3.00″** caps; 7′ 2-piece **45.48″** long with **2.75″** caps (from the [fiberglass tube page](/docs/rods-and-fishing/making/accessories/fiberglass-rod-tube/)) **(stated)** |
| Tubes held | **10**, five levels two deep **(stated)** |
| Slot | 3¼″ wide (largest cap + ¼″), 6½″ long, **12°** **(chosen)**; mouth opening 3⁵⁄₁₆″ measured straight up **(derived)** |
| Finger (the wood between slots) | **¾″** square to the floor **(stated)**, ⁵⁄₈″ wide along the wall **(chosen)**; 25⁄32″ measured straight up at the front **(derived)** |
| Pitch | **4³⁄₃₂″** up the rail, one module's height **(derived)** |
| Module | ⁵⁄₈″ × **7¾″** deep × 4³⁄₃₂″ tall; strip 1″ deep **(chosen)**; **6 per rail, 12 in all** |
| Screws | **two #8 × 1½″ pan-head per module**, driven from the front along the slot's axis (12° below horizontal) through printed 3/8″ counterbores and 11/64″ holes into the backer; 24 in all **(chosen)** |
| Stack of modules | **24⁹⁄₁₆″** tall, 58″ to 82⁹⁄₁₆″ above the floor **(est.)**; the lowest slot corner is 29⁄32″ above the stack's bottom edge |
| Backer | ¾″ plywood (0.71″ **(est.)**, measure yours) or a 1 × 4 hardwood board, 3½″ × **27⁹⁄₁₆″**: the stack plus 3″ above it for the cleat **(chosen)** |
| Depth of the rack | ¾″ cleat + ¹¹⁄₁₆″ backer + 7¾″ module = **9³⁄₁₆″** from the wall **(derived)** |
| Height | backers from 58″ to **85⁹⁄₁₆″** above the floor; **10″** under the track's estimated 96″ underside **(est.)**; the top tubes reach 79³⁄₁₆″ **(derived)** |
| Gap between tubes of neighbouring slots | **1.09″** for 3.00″ tubes; ⅜″ would do **(derived, asserted)** |
| The rear tube's back | 2.8″ from the wall, so it clears the cleat **(derived)** |
| Rail spacing | **24″** centre to centre **(chosen)** |
| Spare in the zone | the 45½″ tube leaves **1¼″** at each end when centred **(derived)** |
| Where the rails can sit | the cleat lets the pair slide; the left rail's centre can be anywhere from **4¾″ to 19¼″** off the tool wall (its left edge **3″ to 17½″**), keeping the long tube ½″ from each wall and its middle 4″ inside both rails. Centred is 12″ off the tool wall, which puts the right backer over the doorbell's height: it clears it by 1″ because the stack starts at 58″ **(derived)** |

### Levels and tubes

| Levels | Tubes | Modules per rail | Modules to print | Stack height |
|---|---|---|---|---|
| 3 | 6 | 4 | 8 | 16⅜″ |
| 4 | 8 | 5 | 10 | 20⁷⁄₁₆″ |
| **5** | **10** | **6** | **12** | **24⁹⁄₁₆″** (the build) |
| 6 | 12 | 7 | 14 | 28⅝″ (the most that fits under the track from 58″) |

**A ten-module version:** leave the top module off each rail. The top slot then has no ceiling, but a tube can't fall out of a slot whose floor slopes toward the wall, and it saves two prints (about 0.8 kg of filament in all instead of about 1.0 kg). The backer stays the same length.

### Slot positions

Heights are measured up from the **bottom edge of the stack** (the backer's bottom edge). "Mouth" is at the module's front edge; the slot's lowest inner corner is 1¹¹⁄₁₆″ in from the module's back face.

| Slot | Floor at the mouth | Ceiling at the mouth | Lowest point of the inner end |
|---|---|---|---|
| 1 | 2.20″ | 5.52″ | 0.91″ |
| 2 | 6.29″ | 9.61″ | 5.00″ |
| 3 | 10.38″ | 13.70″ | 9.09″ |
| 4 | 14.47″ | 17.79″ | 13.18″ |
| 5 | 18.56″ | 21.88″ | 17.27″ |

## The module

[`rod_tube_rack_module.stl`](/static/woodworking-3d/rod_tube_rack_module.stl) · print **12** (or 10) · [four to a Bambu P1S plate (3MF)](/static/woodworking-3d/rod_tube_rack_module_x4_P1S.3mf), so three plates · [generator](/static/woodworking-3d/generate_rod_tube_rack_module_stl.py)

![Side view of one module as modelled, with its two stepped screw holes](/static/woodworking-3d/previews/rod_tube_rack_module.png)

The STL is 7.75″ × 4.09″ × 0.625″ in millimetres (197 × 104 × 16 mm), so it fits any ordinary bed. The generator checks that it is **one watertight body**, that the strip is exactly one pitch tall with equal top and bottom widths (so modules butt), that the finger is ¾″ thick square to the floor, that every outside corner and the edges of both faces are **rounded** (the rounding only removes material: the part sits inside the sharp outline and loses under 3% of its volume), and that the two **stepped holes** (a 3/8″ counterbore from the slot's end wall, then an 11/64″ hole out of the back face) sit where the table below says, with the counterbore floors at the stated depths.

There are no pins or bosses between modules: they just butt, so **any module comes out by unscrewing its own two screws**, not in order from the top.

| Setting | Value |
|---|---|
| Material | **ASA or PETG.** Not PLA: it creeps and softens in a hot garage. |
| Orientation | the plate flat on the bed, the 5/8″ dimension up; **no supports**. The screw holes lie in the layer plane, so the head bears on the plastic along its layers. |
| Edges | **already rounded in the STL**: 2 mm on every outline corner and on the top face's edges, 1 mm on the bed-side edges (kept small so the first layers aren't a steep overhang), and a 2 mm fillet in the slot's inside corner. Nothing is sharp to the hand. The overall size, finger thickness, pitch and holes are unchanged, so modules still butt and every dimension here holds. The rounding takes under 1% off the volume, so the mass below still stands. |
| Walls | **6**: the walls carry the finger's bending, so don't drop this |
| Infill | about **40%** |
| Layers | 0.2 mm |
| Mass | about **80 g** each at those settings, 132 g solid in PETG (ASA is about 16% lighter) **(est.)**; **about 1.0 kg for 12** |
| Time | about 3 to 5 hours each, so 40 to 60 hours for the set **(est.)** |

Printed horizontally, the holes may come out a little tight or with a drooping top: run an 11/64″ bit through each hole by hand, and check that a #8 pan head sits flat on the counterbore floor.

**Print one first.** Screw it to a scrap of backer with two #8 × 1½″ screws (below), and hang **25 lb** from the finger's front tip. If it holds with no more than a hair of sag, print the other eleven, or start with three or four and add more as you go. If a screw pulls out of the plywood, see *Screws*.

## Is the finger strong enough?

Each finger is a short cantilever, ⁵⁄₈″ wide and ¾″ high, carrying two tubes at about 1½″ and 4½″ along its floor. A 3-lb tube **(est.)** is shared by two rails, so one finger carries **1½ lb per tube**.

| Item | Value |
|---|---|
| Bending moment at the root | 8.8 lb·in **(derived)** |
| Section | six walls of 0.42 mm on a ⁵⁄₈″ × ¾″ finger leave a shell that carries **73%** of a solid finger's stiffness; the infill is ignored, so this is the conservative case **(derived)** |
| Stress under the tubes | **about 206 psi** |
| Strength used | printed PETG bent in the plane of its layers, **4,000 psi** **(est.)**: tensile is about 5,800 psi on a datasheet, derated for layer lines. Not looked up for your filament |
| Margin | about **19×**; the script asserts at least 10× |
| Sag at the finger tip | about **0.02″** with a modulus of about 1.5 GPa (2.2 × 10⁵ psi) **(est.)** |
| Load at the tip that would break it | about **28 lb** **(est.)**; the script asserts at least 25 lb |

Because the layers lie along the finger, the printed part is strongest in the direction it is loaded. **Print it the other way (standing on its strip) and the layers cross the finger, which is weak: don't.**

**The weak link is now the thread in the plywood, in a tie with the finger.** Driven from the front, each screw's head bears on a flat counterbore floor in the plastic and its thread bites the backer's plywood face grain, not the plastic (the first version's screw threaded into a printed pilot and pulled out at about 14 lb at the finger tip). The strip pivots about its bottom edge, and each screw pulls in proportion to its height above that edge (1.67″ and 3.33″, so 1½ lb and 3 lb under the tubes' 12.9 lb·in).

| At the finger tip | Value |
|---|---|
| Upper screw's pull under the tubes | about **3 lb**, against about **50 lb** pull-out for a #8 screw with 0.54″ of thread in ¾″ plywood face grain, 12° off square: **16×** **(est.; not looked up; pull-test one)** |
| Tip load that pulls the upper screw out | about **27 lb** **(est.)**: a 25 lb hang puts about 46 lb on the upper screw |
| Tip load that breaks the finger | about **28 lb** **(est.)** |
| At a 25 lb hang: head on the counterbore floor | about **690 psi** on 0.07 in² of printed plastic loaded along its layers (about 5,000 psi **(est.)**) |
| At a 25 lb hang: shear | 12.5 lb a screw, against about 150 lb for a #8 steel screw **(est.)** |

So the 25-lb test is a test of the plywood thread and the finger together, and they are about equal: **a hard yank at a finger tip could pull a screw or break the finger at roughly 27 lb.** The rule stays: **don't hang on the fingers, and don't use the rack as a hook.**

## Screws

**#8 × 1½″ pan-head Phillips wood screws**, two per module (24 for twelve modules), driven **from inside the slot**, along its axis, through the strip and into the plywood backer. No holes are drilled in the backer ahead of time.

| Item | Value |
|---|---|
| Screw | #8 × 1½″ pan head (shank 0.164″, head up to 0.34″). **Washer-head screws (about 0.4″) don't fit the counterbore.** |
| Holes in each strip (printed) | **3/8″ counterbore**, then an **11/64″** through hole; two per module |
| Direction | along the slot's axis: **12° below horizontal**, square to the slot's end wall, so the counterbore floor is square to the screw; the screw meets the backer 12° off square, which a wood screw tolerates |
| Positions on the end wall | **0.775″** and **2.475″** above the slot floor, 0.85″ either side of the wall's middle |
| Counterbore depth | **19⁄32″** at the lower hole, **7⁄32″** at the upper one (printed in). A pan head is about 0.14″ tall, so its top sits **0.45″** (lower) and **0.09″** (upper) below the wall: a tube against the wall never touches a head |
| Floor to the backer's front face | 0.96″ along the screw, the same for both holes |
| Thread in the backer | **0.54″** along the screw; the tip stops 0.18″ short of the back of ¾″ plywood (0.16″ of a 0.69″ one, 0.22″ of a 1 × 4 board) |
| Pilot in the backer | **7/64″**, drilled through the printed hole to 0.6″ past the module |
| Tubes against the wall | a 3.00″ tube is 0.19″ off the wall at the lower hole and 0.36″ off it at the upper, and the heads are below the wall |

**Why 1½″, and why two counterbore depths.** The plywood gives a window only 0.07″ wide for the thread: at least 0.5″ in the wood, and at least 0.15″ of plywood left beyond the tip. The strip is thicker at the lower hole than at the upper (1.55″ against 1.19″ along the screw, because the end wall leans), so a single counterbore depth can't suit both for one screw length. A 1¾″ screw would need the upper counterbore **negative** (the head would stand out of the wall), and a 1¼″ one would need the lower counterbore 0.84″ deep. A 1½″ screw with a deep lower counterbore and a shallow upper one lands the thread in the window for both. Different depths are printed into the part, so the module is still one STL.

**Why #8.** A #6 pan head would also fit, but it would need a smaller counterbore and different lengths, and a #8 has about 18% more thread in the plywood **(est.)**. #8 × 1½″ pan-head screws are a stocked size.

**Reach.** The holes are about 7″ down the slot from its mouth (6.96″ and 6.97″ along the axis, counting the counterbore), so you need a **#2 Phillips driver or bit with about 8″ of reach**, a 6″ extension with a bit, or a long-shank screwdriver. Start each screw by hand. The slot is the corridor: it is 3¼″ wide and parallel to the screw axis, so nothing is in the way as long as the tubes are out of that slot.

**Drilling the pilot.** Put a flag of tape on a 7/64″ bit **1⁹⁄₁₆″ from its tip**, wide enough not to pass the 11/64″ hole, and drill through the printed hole along its direction until the flag touches the counterbore floor. That puts the pilot 0.6″ into the plywood at either hole. If a screw spins loose in the plywood, try a 3/32″ pilot; if it is hard to drive or the plywood splits, try 1/8″. Don't drill deeper than about 0.6″: on 0.69″ plywood the pilot would near the back face.

## Load and fixing

| Item | Value |
|---|---|
| A loaded tube with its rod | about **3 lb** **(est.)** |
| 10 tubes | 30 lb |
| Two rails (12 modules, 2 backers) and the cleat | about 8 lb **(est.)** |
| Total | about **38 lb** |
| Pull-out at the cleat | about 9 lb **(est.)**: the load sits 5¾″ out from the wall on a lever about 24″ tall |
| Cleat screws | **#10 × 3″ structural screws**, at least **4**, two into each stud; about 9 lb each at four screws, against a capacity of roughly 100 lb each **(est.)** |

Studs: a 44″ cleat crosses at least two studs at 16″ centres, usually three. **Find and mark them first.** A cleat on drywall alone would not carry this.

## Cut list

| Part | Qty | Size (T × W × L) | Material |
|---|---|---|---|
| Module | 12 | ⁵⁄₈″ × 7¾″ × 4³⁄₃₂″ | **printed**, ASA or PETG |
| Backer | 2 | 0.71″ × 3½″ × 27⁹⁄₁₆″ | plywood, or a 1 × 4 board; no holes for the modules |
| Wall cleat | 1 | ¾″ × 1¾″ × 44″ after a 45° rip | hardwood; the sloped face rises **away** from the wall |
| Backer cleat | 2 | ¾″ × 1¾″ × 3½″ | hardwood; bevel facing down and in |
| Bottom spacer | 2 | ¾″ × 1¼″ × 3½″ | hardwood or plywood scrap |

Rip a ¾″ × 3½″ × 44″ hardwood board down the middle at 45°: one half is the wall cleat, the other is cut into the two backer cleats and the two spacers.

**Plywood is only the backer.** Any decent ¾″ hardwood plywood will do, or a 1 × 4 hardwood board (0.75″). The screws thread into its face, so avoid a sheet with voids under the strip, and a 1 × 4's face grain (no plies) holds a screw at least as well.

## Hardware and cost

Prices are **(est.)**, not checked.

| Item | Qty | Cost |
|---|---|---|
| ASA or PETG filament, one 1 kg spool (12 modules need about 1.0 kg at 40% infill; buy a second spool or print the ten-module version if your slicer's mass runs high) | 1 | $24.00 |
| ¾″ hardwood plywood, 12″ × 30″ piece (two backers); or one 1 × 4 hardwood board, 5′ long | 1 | $14.00 |
| Hardwood board for the cleats and spacers: 1 × 4 × 48″, maple or oak (or from your stock) | 1 | $10.00 |
| #10 × 3″ structural wood screws (wall cleat into studs) | 8 | $6.40 |
| #8 × 1½″ pan-head Phillips wood screws (the modules, two each) | 24 | $3.36 |
| #8 × 1¼″ flat-head wood screws (cleat pieces and spacers) | 8 | $0.96 |
| Self-adhesive felt or cork sheet to line the slot floors (optional) | 1 | $6.00 |
| Finish for the backers (optional) | 1 | $4.00 |
| **Total** | | **$68.72** |

Tools beyond a drill: a **7/64″ drill bit** for the pilots in the backer (and an 11/64″ one to clean the printed holes), **11/64″ and 9/64″ bits** and a countersink for the cleat and spacer screws, and a **#2 Phillips driver with about 8″ of reach**. The 3/8″ counterbores are printed in, so no counterbore bit is needed.

## Steps

1. **Measure the wall.** Find and mark the studs; mark any outlet, doorbell or thermostat in the zone; measure how far the track sticks out and, **at 9¼″ out from the wall**, how high its underside is. The backers need that underside at least **88⁹⁄₁₆″** above the floor (their top, 85⁹⁄₁₆″, plus 3″); with the estimated 96″ you have plenty of room.
2. **Print one module** and test it: a scrap of backer 3½″ wide, a centre line, the module flush with its bottom edge, two #8 × 1½″ screws as in *Screws*, then hang 25 lb from the finger tip. Pull-test a screw if you like.
3. **Print more:** the other eleven, or three or four now and the rest as you go.
4. **Cut the two backers** and the cleat pieces; rip the cleat board at 45°.
5. **Fit the cleat pieces and spacers from the front.** Each backer cleat goes on the back with its **top edge ¾″ below the backer's top** and its bevel facing down and in; each bottom spacer sits **flush with the backer's bottom edge**. Two #8 × 1¼″ flat-head screws each, driven through the backer **1⅛″ either side of the centre line** (clear of the strip), clearance-drilled 11/64″ in the backer and 9/64″ pilot in the hardwood, countersunk.
6. **Draw the centre line** down the front of each backer.
7. **Hang the wall cleat** level on the studs, its **bottom edge 82¹⁄₁₆″** above the floor (its upper outer edge then reaches 83¹³⁄₁₆″), the bevel facing up and out. It is 44″ long, so the rails can slide on it.
8. **Hang the backers** on the cleat, slide them to the spacing you want (24″ apart), and check that the bottom of each backer clears the doorbell by an inch.
9. **Add modules from the bottom up,** with the backers on the wall. Module 1 sits **flush with the backer's bottom edge and on the centre line** (a try-square on the bottom edge checks it). Hold it there, drill the pilot through each printed hole with the flagged 7/64″ bit, and drive the two screws (the lower hole first), tightening them alternately. Each next module sits **on top of the one below, strip butted, centred on the line**, then the same again: the screws pull it down onto the module below.
10. **Line the slot floors** with felt or cork.
11. **Load rear tubes first**, then fronts. Add a tube by laying it across both rails and letting it roll back.

**To add a module later:** unload the top slot, set the new module on the top one, and drive its screws. **To take one out:** unload the slot above it (its floor goes) and the slot below it (its ceiling slides forward through it), unscrew its two screws from inside the slot above its finger, and slide it forward off the backer.

## Safety

- **Weight:** it carries about 38 lb. The cleat must be in studs, with at least four #10 × 3″ screws.
- **Don't hang on the fingers.** A strong yank at a finger tip could pull a screw's thread out of the plywood or break the finger, at roughly 27 lb at the tip **(est.)**. Lift a stuck tube out by its body, not by the rack.
- **Overhead work:** the top slot is at about 79″. Use a step stool, and lift tubes in with both hands.
- **Tubes overhang the rails** by up to 10¾″ at each end. Keep heads and doors clear of the ends.
- **Don't use the rails as a shelf or a hook.** They are for tubes.
- **Heat:** keep modules away from a space heater or sun through glass; ASA tolerates more than PETG.
- **Keep the track clearance:** never mount the backers higher than 3″ below the track.

## If the wall won't work

A freestanding, umbrella-style rack is the alternative: tubes stand in 3¼″ holes in a base and a top plate on four posts. The plate sits at about 39″ so the 45½″ tube stands 6″ proud (**derived**), and 4-piece tubes ride on 13½″ risers. It needs a wide base or a wall strap against tipping. It is **not designed here**.

## Open questions

1. **The first printed module's load test.** Do two #8 × 1½″ screws in plywood and a 5/8″ finger take 25 lb at the tip? The finger and screw strengths are my estimates, not tests; they are about equal, so expect either to go first.
2. **Screw pull-out in your plywood.** The 50 lb figure is a guess; pull-test one screw. If it is low, use a 1 × 4 backer, or a longer pilot.
3. **Pan-head diameter.** The counterbore is 3/8″ and assumes a head up to 0.34″: measure yours. A washer-head screw won't fit.
4. **Driver reach.** The holes are about 7″ down the slot, so check you can reach them with your driver; the printed holes may also need an 11/64″ bit run through them.
5. **Heat.** How hot your garage gets, and whether PETG or ASA is the right filament.
6. **Track projection and underside height** at 9¼″ out from the wall. Everything above assumes about 96″ **(est.)**.
7. **Stud positions**, and whether anything (outlets, the doorbell, door springs or cables near the right trim) is in the zone. The doorbell figures are read off a photo.
8. **The wall numbers** came from a photo scaled by an 80″ door; the 53″ bottom, the 96″ top and the trim's 83″ height are **(est.)**.
9. **Actual tube diameters.** The slots take up to 3.00″.
10. **How many tubes you need.** Ten, today; the table above shows other counts.
11. **The backer's 3″ extension.** It exists only for the cleat, from the version with screws on the back; with the screws now in the slots you could cut the backer at the top of the stack (24⁹⁄₁₆″) and put the cleat behind the top module.
12. **Where the long tubes go** if the rails slide to one side: the tube ends must stay clear of the tool wall and the trim.

<!--
provenance:
  status: designed, not built (2026-12)
  tags: "(stated) = from the owner; (est.) = read off the owner's photo, scaled by an 80 in door, assumed or a guess at a material property; (chosen) = design decision; (derived) = worked out from those"
  drawings: tools/woodworking/rod_tube_wall_rack_drawings.py -> public/static/woodworking/rod-tube-wall-rack-{layout,rail,module,backer,plan}.svg
  printed_part: public/static/woodworking-3d/generate_rod_tube_rack_module_stl.py -> rod_tube_rack_module.stl (mm; imports the drawing script)
  checks_in_script: slot width and length for two 3.00 in tubes; module outline is one simple polygon and exactly one pitch tall with equal strip widths; finger 3/4 in square to the floor; the two screw holes run along the slot axis square to the end wall, the head sits at least 0.1 in below the wall, the bores stay inside the module, the corridor from the mouth is the slot, the thread in the backer is 0.5 in or more with the tip 0.15 in short of the back face for 0.69 to 0.75 in stock; upper-screw pull-out margin 8x and a 25 lb tip hang within the screw's estimated capacity; head bearing under a quarter of the plastic's estimated compressive strength; finger stress under 1/10 of the assumed strength and tip break load at least 25 lb with 6 walls and the infill ignored; gap between tubes of neighbouring slots; backer top under the track by 3 in; top tube under the track by 2 in; rear tube clears the wall cleat; the 45.48 in tube fits the 48 in zone; cleat screws under the load
  assumed_not_looked_up: printed PETG bending strength 4000 psi, modulus 2.2e5 psi, compressive strength 5000 psi, #8 screw pull-out 50 lb in the plywood face and shear 150 lb, #8 pan-head diameter 0.34 in, tube weight 3 lb, density 1.27 g/cm3
  sources: ../rods-and-fishing/making/accessories/fiberglass-rod-tube.md (tube lengths and cap diameters)
  slot_slope: the first brief said "up toward the wall"; the slots fall toward the wall instead, because the other way a tube rolls out
  history: first drawn as slotted plywood plates (18 tubes); the owner asked for 10 tubes, a 3/4 in web, printed rails and plywood only for the backers, with no metric fasteners; screws first went in from the back of the backer into blind pilots in the plastic (weak link about 14 lb at the tip), then from the front along the slot axis into the plywood
-->
