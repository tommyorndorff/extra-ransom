---
title: 3D-Printed Shop Tools
weight: 20
sidebar:
  order: 20
---

Printable jigs and shop tools for woodworking projects — the woodworking counterpart to the [rodmaking tool set](/docs/rods-and-fishing/making/printable-rod-tools/). This page covers the printed parts that the [Adjustable Scarf Jig](/docs/woodworking/shop/scarf-jig/) plan already calls for, plus **table-saw accessories that fit any SawStop** (they key off the standard ¾″ × ⅜″ miter slot and the flat table, not a model).

All are FDM-printable, generated parametrically, and validated watertight. STLs export in print orientation. Print in **PETG**, **4+ perimeters, 40% infill** — the ratio gauge at 100%.

**Parametric source:** [`generate_woodworking_stls.py`](/static/woodworking-3d/generate_woodworking_stls.py) — edit the parameter block and re-run (`pip install manifold3d trimesh numpy matplotlib`). The scarf-jig parts come straight from the plan's dimensions.

---

## Scarf jig

### Ratio setting gauge

<img src="/static/woodworking-3d/previews/ratio_gauge.png" width="200" align="right">

**For:** setting the bed's drop **d** (= 12″ ÷ ratio) without calipers.

A stepped block whose steps are exactly the drop at the 12″ mark for each ratio, tallest to shortest:

| Step | Ratio | Height |
|---:|---|---:|
| 1 | 1:8 | 1.500″ (38.1 mm) |
| 2 | 1:10 | 1.200″ (30.5 mm) |
| 3 | 1:12 | 1.000″ (25.4 mm) |
| 4 | 1:16 | 0.750″ (19.1 mm) |
| 5 | 1:20 | 0.600″ (15.2 mm) |
| 6 | 1:23.3 (Rod 002 splice) | 0.515″ (13.1 mm) |
| 7 | 1:24 | 0.500″ (12.7 mm) |
| 8 | 1:30 | 0.400″ (10.2 mm) |

Stand it on the bed at the 12″ line and raise the bed until the step for your ratio just touches a straightedge across the rails. It prints **on its side** so the heights lie in the print plane and come out exact; **check them with calipers once** after your first print, and adjust the print scale if your printer is off.

[`ratio_gauge.stl`](/static/woodworking-3d/ratio_gauge.stl) · print 1 · no hardware

### Hold-down bar and knobs

<img src="/static/woodworking-3d/previews/hold_down_bar.png" width="200" align="right">

**For:** the plan's ¾″ × ¾″ × 3″ hold-down across the stock's top flat.

The bar has two clearance holes 2″ apart, matching an insert pair in the bed (¼-20 inserts, 1″ either side of center), and a shallow pocket for a cork or rubber pad. Print it with the **pocket facing up**, then flip it over when you fit the pad. Pair it with two fluted knobs, each with a hex pocket that captures a ¼-20 hex-head bolt.

<img src="/static/woodworking-3d/previews/hold_down_knob.png" width="130" align="right">

[`hold_down_bar.stl`](/static/woodworking-3d/hold_down_bar.stl) · print 1 + [`hold_down_knob.stl`](/static/woodworking-3d/hold_down_knob.stl) · print 2 · hardware: two ¼-20 × 1¼″ hex-head bolts (length to suit your inserts), cork or rubber pad

### Pegged fence

<img src="/static/woodworking-3d/previews/fence_pair.png" width="200" align="right">

**For:** keeping the stock square to the hinge line without taping a fence on.

A ¼″ × ½″ strip with Ø6 mm pegs that drop into the bed's ¼-20 inserts on the 2″ pitch, so it registers the same way every time. Print **pegs up**. Two two-peg segments plus one single-peg end piece cover the five pairs at 7, 9, 11, 13 and 15″ from the pin. The strip is ¼″ thick (the plan's ⅛″ hardboard fence is thinner) because the peg needs the width; account for that when you set the stock against it.

The hold-down bar uses an insert pair across the bed, so leave that pair's fence peg out — stop the fence before the bar.

[`fence_pair.stl`](/static/woodworking-3d/fence_pair.stl) · print 2 + [`fence_single.stl`](/static/woodworking-3d/fence_single.stl) · print 1 · no hardware

---

## Table saw (any SawStop)

These are **model-agnostic**: they use the miter slot (standard ¾″ × ⅜″, 19.05 × 9.5 mm — **measure yours to confirm**) or the flat table. Nothing here replaces the saw's guard, riving knife or brake; the push devices are accessories.

> **Safety.** Push blocks and push sticks sit between your hand and the blade. Printed PETG is not rated for that: **inspect before each use, discard anything cracked or crazed, never print them in PLA, and keep a commercial push block as a backup.** Print the first one and push scrap with the saw off before trusting the shape.

### Push block

<img src="/static/woodworking-3d/previews/push_block.png" width="200" align="right">

**For:** pushing stock past the blade under your hand's full control.

A heel-and-toe block: a raised grip, a flat base for pressure on the stock, and an 8 mm heel at the back that catches the end of the workpiece so you push it rather than rubbing it. The base underside has a shallow pocket for a ⅛″ rubber pad (spray adhesive). Print it **standing on its side** (the profile lies flat on the bed); it is solid and fairly heavy, so use 3–4 perimeters and 20–30% infill.

[`push_block.stl`](/static/woodworking-3d/push_block.stl) · print 2 · hardware: ⅛″ rubber pad

### Push stick

<img src="/static/woodworking-3d/previews/push_stick.png" width="200" align="right">

**For:** narrow rips, where there's no room for a block between the blade and the fence.

A 250 mm stick with a wide handle (finger hole included), a slim shaft and a 15 mm hook at the tip that catches the back of the stock. Print it **flat with the hook pointing up**. The hook is only 15 mm deep, so it is for stock about ¾″ and thicker; for thin stock, use a block.

[`push_stick.stl`](/static/woodworking-3d/push_stick.stl) · print 2 · no hardware

### Featherboard (prototype)

<img src="/static/woodworking-3d/previews/featherboard.png" width="200" align="right">

**For:** holding stock against the fence on rips.

Ten fingers leaning 30° toward the feed, on a base with a friction-fit miter-slot runner. **This one is a prototype and is friction-only:** a plain miter slot has no undercut, so there is nothing for a printed part to lock against, and the runner's two crush ribs give a light grip. Treat it as a hold-down for light work, not as a kickback preventer, and **test-fit it in a scrap slot first** — tune `RUNNER_CLEAR` and `CRUSH_RIB` in the script until it needs a firm push. If you want a positive lock, bolt the base to a commercial expanding miter bar instead. Print it **upside down** (runner pointing up) so the fingers stand as vertical walls and flex along their layers.

[`featherboard.stl`](/static/woodworking-3d/featherboard.stl) · print 1 · no hardware

### Setup depth blocks

<img src="/static/woodworking-3d/previews/setup_steps.png" width="200" align="right">

**For:** setting blade height or dado depth without a ruler.

Eight steps, ⅛″ to 1″ in ⅛″ increments. Stand a block next to the blade, lay a straightedge across it, and raise the blade until it just touches. Print it **on its side** so the heights lie in the print plane, and **check them with calipers once**.

[`setup_steps.stl`](/static/woodworking-3d/setup_steps.stl) · print 1 · no hardware

### 90° / 45° blade-angle checker

<img src="/static/woodworking-3d/previews/angle_checker.png" width="170" align="right">

**For:** a quick check that the blade is square to the table (and at 45°) after you tilt it.

A 100 mm right isosceles triangle, 6 mm thick. Stand a leg on the table and the other against the blade body (between the teeth). The accuracy is only as good as your printer, so **check it against a known-good square** before relying on it.

[`angle_checker.stl`](/static/woodworking-3d/angle_checker.stl) · print 1 · no hardware

### Crosscut-sled runner

<img src="/static/woodworking-3d/previews/sled_runner.png" width="200" align="right">

**For:** the miter-slot bars of a crosscut sled.

The [tenoning jig](/docs/woodworking/shop/tenoning-jig/) uses one of these. A 240 mm segment, 18.6 mm wide (0.45 mm under the slot width) and 8.8 mm tall so it stays below the table surface, with six M5 nut pockets on a 40 mm pitch. Lay the sled base on the runners and screw down through it with M5 flat-head machine screws into the nuts. Print 4 and butt them end to end for two 480 mm runners. A runner this tight is a clearance fit, so **tune it with masking tape or thin shims** until it slides without side play, and keep the sled's runners parallel to each other.

[`sled_runner.stl`](/static/woodworking-3d/sled_runner.stl) · print 4 · hardware: 6 M5 nuts and M5 × 25 flat-head screws per segment

---

## Tenoning jig

These print the parts of the [Miter-Slot Tenoning Jig](/docs/woodworking/shop/tenoning-jig/); the wood and the clamp are on that page. It also uses one [sled runner](#crosscut-sled-runner).

### Tenon shim set

<img src="/static/woodworking-3d/previews/tenon_shims.png" width="220" align="right">

**For:** setting the tenon thickness: s = A − (t + T) ÷ 2, stacked between the fence and the stock.

Five plates — **1/16″, 1/8″, 1/4″, 1/2″ and 1/2″** — laid out on one bed (226 × 222 mm), so any 1/16″ step from 0 to 1-7/16″ is reachable. Print them **flat**; the thickness is set by layer count, so **check each plate with calipers** and adjust the print scale or layer height until they match. Each has a pull hole. Print two sets: one for the foot of the fence and one near the clamp.

[`tenon_shims.stl`](/static/woodworking-3d/tenon_shims.stl) · print 2 · no hardware

### Fence bracket

<img src="/static/woodworking-3d/previews/jig_bracket.png" width="200" align="right">

**For:** holding the fence square to the base.

A right-angle bracket with a web and two screw holes per flange (Ø4.6 mm, for #8 screws). Screw it into the base and the back of the fence, one at each end. Print it **on the base flange**.

[`jig_bracket.stl`](/static/woodworking-3d/jig_bracket.stl) · print 2 · hardware: four #8 × 1″ wood screws each

### Jig handle

<img src="/static/woodworking-3d/previews/jig_handle.png" width="180" align="right">

**For:** pushing the jig past the blade.

A flange with two screw holes, a 28 mm post and a rounded top. Screw it to the base behind the fence.

[`jig_handle.stl`](/static/woodworking-3d/jig_handle.stl) · print 1 · hardware: two #8 wood screws

---

## Overarm dust-collection arm

The 90° elbows for the [Overarm Dust-Collection Arm](/docs/woodworking/shop/overarm-dust-arm/): a clamp-on sleeve elbow for 1¼″ Sch 80 pipe, printed in two identical halves with no supports. [`dust_elbow_half.stl`](/static/woodworking-3d/dust_elbow_half.stl) · print 4 · hardware: M4 × 12 hex bolts and nuts. See that page for the design and hardware list.

---

## Not yet designed

The plans also call for these printed parts; none of them has an STL yet:

- Scarf jig: the end-alignment gauge and the beam handles.
- Table saw: a flip-stop and a sled stop block; a positively locking featherboard.

---

## Fly-rod tube aids

The [Coopered Fly-Rod Tube](/docs/rods-and-fishing/making/accessories/rod-tube/) plan calls for nine printed glue-up and check parts (clamp saddles, V-cradles, bore and outside gauges, an octagonal swab, a magnet drill guide, angle gauges and a spacer ring). Their STLs and previews are listed on that page, and the source is [`generate_rod_tube_stls.py`](/static/woodworking-3d/generate_rod_tube_stls.py).

## Birdhouse hardware

The [Western NC Birdhouses](/docs/woodworking/household/birdhouse-plans/) plan uses printed entrance portals in three hole sizes (flush and tunnel versions), a quarter-turn door latch and pivot and fixed caps. Print them in ASA or PETG, not PLA. Their STLs and previews are listed on that page, and the source is [`generate_birdhouse_stls.py`](/static/woodworking-3d/generate_birdhouse_stls.py).

## Brass-rod bending jig

The [Palo Santo, Tea Light and Incense Stand](/docs/woodworking/household/palo-santo-incense-stand/) plan uses a printed rod brake to bend its ⅛″ brass cradle. Two ¼″ steel dowel pins form every bend, and stops on the deck set where they fall. There are two parts, a jig body and a sleeve that lifts both rods together. Their STLs and previews are listed on that page, and the source is [`generate_incense_jig_stls.py`](/static/woodworking-3d/generate_incense_jig_stls.py).

## Pickleball paddle core and jigs

The [Curly Maple Pickleball Paddle](/docs/home-and-outdoors/pickleball-paddle/) plan prints its honeycomb core in ASA as two pieces that splice along the cell walls, plus a test coupon for the practice lamination, a routing template for the wooden tongue, a handle gauge and an optional butt cap. Their STLs and previews are listed on that page, and the source is [`generate_paddle_stls.py`](/static/woodworking-3d/generate_paddle_stls.py).

## All-printed pickleball paddle

The [All-Printed Pickleball Paddle](/docs/home-and-outdoors/printed-pickleball-paddle/) is printed entire: two identical ASA head shells that weld wall to wall, two handle halves, a butt cap, a TPU grip sleeve and an optional TPU edge guard, plus test coupons and fit tests for the guard and the sleeve. Their STLs and previews are listed on that page, and the source is [`generate_printed_paddle_stls.py`](/static/woodworking-3d/generate_printed_paddle_stls.py).

## Dog-hole tool rack

<img src="/static/woodworking-3d/previews/dog_rack.png" width="240" align="right">

**For:** hanging 3/4″ round-shank bench-dog-hole tools (bench dogs, holdfasts, hold-down posts) on a wall, shank down, so they are always where you look for them.

Seven upright sleeves close-packed on a back plate that screws to the wall with **two screws**, one at each end: a row of four against the plate and a row of three nested in its gaps. Print **one**; it is 137 × 55 × 75 mm. The sleeve walls overlap their neighbours, so the sleeves hold each other up and need no ribs. Print in **PETG** (or ASA), **4+ perimeters, 25% gyroid, no supports, no brim**, standing as exported: the bores are vertical, the lip is the first layers, and the only overhangs are the small screw holes.

| Feature | Value |
|---|---|
| Bore | 20.0 mm (0.787″) for a 19.05 mm (3/4″) shank: 0.95 mm loose so nothing sticks. A printed hole runs 0.1–0.2 mm tight, so if a tool still grabs, raise `BORE_CLEAR` to 1.2 and regenerate |
| Lip | 3 mm thick, opening 15 mm (0.59″): a shank rests on 2.5 mm of ledge and cannot fall through |
| Mouth | 1.5 mm lead-in chamfer |
| Sleeve | 28 mm OD, 75 mm tall (about four shank diameters, so tools stand upright), 27 mm centres to every neighbour (a hexagonal pack, so the walls overlap by 1 mm and 7 mm of wall stays between bores). **Tight:** a bench dog's head will clear, but a holdfast's will not clear the slots beside it, so leave every other slot empty for those, or raise `PITCH` and add ribs back |
| Plate | 10 mm thick, 75 mm tall; back-row axes 18 mm off the wall, front-row axes 41 mm |
| Mounting | Two countersunk 4.5 mm holes, 7 mm from each end and 15 mm below the top, for #8 flat-head screws, 2½″ long. They are high on purpose: the tools hang 40–70 mm out from the wall, so the plate tries to tip forward at the top, which loads the screws in tension while the bottom edge bears on the wall. The screws are 122 mm apart and studs are 400 mm apart, so only one can land on a stud: put the other in a heavy anchor, or screw a ledger to the wall first. Anchors into drywall only for light tools |

[`dog_rack.stl`](/static/woodworking-3d/dog_rack.stl) · print 1 · source [`generate_dog_rack_stls.py`](/static/woodworking-3d/generate_dog_rack_stls.py) (slots per row, pitch, bore clearance, lip, height and screw positions are named parameters; it checks the lip against the shank and that the mesh is watertight)

## Rag-in-a-can oiler

<img src="/static/woodworking-3d/previews/oiler_body.png" width="200" align="right">

**For:** wiping a plane sole or saw plate across an oil-soaked rag that stands proud of the can, to lubricate and keep rust off (the Paul Sellers "rag in a can").

A weighted cup with a screw lid. Printed in **PETG or ASA** (PLA can soften or craze with oil), **6 perimeters, 0.2 mm layers, 20–25% gyroid, no supports, no brim.**

| Feature | Value |
|---|---|
| Body | 65 mm OD × 50 mm, 2.4 mm walls, 3 mm solid floor, no holes; foot flares to 75 mm |
| Rag retention | 8 vertical ribs, 1.2 mm high, inside the wall; cavity 60.2 mm wide so a rag can stand 25 mm above the rim |
| Weight | 34 mm × 2 mm pocket in the cavity floor for a 1¼″ fender washer or coins (3 mm of floor stays under it) |
| Thread | 3 mm pitch right-hand buttress, 12 mm long (4 turns); 42° flank below the crest, 7° seating flank above |
| Lid | 0.3 mm clearance per side (`LID_TOL`); 37 mm tall, so the rag squashes about 3 mm when it is closed; 12 grip flutes |
| Bottom | Flat. A felt/rubber pad recess is optional (`PAD_RECESS_D`), but it bridges over air, so it is off by default; stick the pad on instead |

Print the **body open end up** and the **lid top-down** (closed end on the bed). Nothing leans out more than 45° (the generator checks this layer by layer), so no supports are needed. The lid is a dust and evaporation cover, not a seal: there is no gasket, so don't carry it upside down. If the lid binds, raise `LID_TOL` to 0.35–0.4 and regenerate.

<img src="/static/woodworking-3d/previews/oiler_lid.png" width="200" align="right">

[`oiler_body.stl`](/static/woodworking-3d/oiler_body.stl) · print 1 + [`oiler_lid.stl`](/static/woodworking-3d/oiler_lid.stl) · print 1 · source [`generate_oiler_stls.py`](/static/woodworking-3d/generate_oiler_stls.py) (wall, diameter, height, rag standoff and lid tolerance are all named parameters at the top)

## Sanding-disc organizer shelf

<img src="/static/woodworking-3d/previews/sanding_shelf.png" width="220" align="right">

**For:** keeping a round sanding-disc organizer off the bench, on the wall by the sander.

A round shelf with a **130 mm, 5 mm deep pocket** in its top that the organizer's 126 mm base drops into, on a back plate that screws to the wall with **two screws**. The plate rises above the shelf, not below it, so the part prints the way it hangs: shelf flat on the bed, pocket open upward, plate and gussets standing on it. Print **one**; it is 140 × 148 × 70 mm. Print in **PETG** (or ASA), **4+ perimeters, 20–25% gyroid, no supports, no brim**, standing as exported. The only overhangs are the two small screw holes.

| Feature | Value |
|---|---|
| Pocket | 130 mm across × 5 mm deep, with a 0.8 mm lead-in chamfer on the top edge (the full 130 mm holds below it). That is 4 mm over the organizer's 126 mm base; printed holes run about 0.2 mm tight, so it still drops in with about 1.9 mm a side. For a snugger fit, lower `POCKET_D` and regenerate |
| Shelf | 140 mm across × 9 mm thick: a 5 mm rim around the pocket and a 4 mm floor under it. The pocket's back edge is 5 mm off the plate, so the organizer stands clear of the wall |
| Tongue and gussets | The shelf joins the 100 mm plate through a tongue that blends the disc into the plate's foot, plus two 5 mm gussets (18 mm along the shelf, 30 mm up the plate) beside the pocket, 3 mm clear of it, so nothing is in the organizer's way |
| Plate | 8 mm thick, 100 mm wide, 70 mm tall from the underside of the shelf |
| Mounting | Two countersunk 4.5 mm holes, 70 mm apart and 12 mm below the top, for #8 flat-head screws. They are high on purpose: the load in front of the wall makes the plate want to tip forward at the top, so the screws work in tension while the back of the shelf bears on the wall. Only one screw can land on a stud, so put the other in an anchor; a sanding-disc organizer is light enough for drywall anchors. Drive the screws before you set the organizer in |

[`sanding_shelf.stl`](/static/woodworking-3d/sanding_shelf.stl) · print 1 · source [`generate_sanding_shelf_stls.py`](/static/woodworking-3d/generate_sanding_shelf_stls.py) (pocket size and depth, rim, floor, plate, gussets and screw positions are named parameters; it checks that the gussets and countersinks clear the pocket and that the mesh is watertight)

## Vacuum nozzle wheels

<img src="/static/woodworking-3d/previews/vac_nozzle_wheels.png" width="320" align="right">

**For:** making a 12″ Ridgid floor nozzle roll on two 608 bearings instead of scraping the floor.

A frame that snaps onto the nozzle's mouth, printed in two halves that overlap in the middle so each fits a 256 mm bed. The idea and the split snap axle come from *Ridgid Vacuum Nozzle Wheels* by [Jimbo70](https://www.printables.com/@Jimbo70) ([archive](https://web.archive.org/web/2024/https://www.printables.com/@Jimbo70)) on Printables, which is one piece for a smaller nozzle. **Status:** test prints confirmed the bearing fit, the end fit, the curve and a shallower 1.4 mm clip. The 1.8 mm clip and the finished halves are not yet proven.

| Feature | Value |
|---|---|
| Nozzle it fits | Mouth 12.125″ × 1.75″ inside, 5.7 mm wall, one long side curving in to 1⅞″ outside at mid-length, with a bead around the rim. Measure yours: other Ridgid nozzles differ |
| Size | 326 × 62.4 mm assembled |
| Wheels | Two 608 bearings (8 × 22 × 7 mm), 0.5″ in from each end wall, because only 0.25″ is clear inside the mouth at the very ends |
| Floor clearance | 4 mm under the frame |
| Clips | Two on each long side, hooking 1.8 mm past the pocket, 5.3 mm above the rim |
| Joint | 20 mm lap with four locating pegs, glued |

**Print:** flat side down in **PETG**, 5–6 walls, supports on (the axles and the right half's lap tab need them). Print the **curve gauge** and **clip test** first: lay the nozzle on the gauge to check the curve, then snap the clip over the bead a few times and look for whitening at its foot. To assemble, clear the supports, fit the bearings, dry-fit both halves on the nozzle, then glue the lap with the halves clipped on (keep glue off the nozzle).

[`vac_nozzle_wheels_curve_gauge.stl`](/static/woodworking-3d/vac_nozzle_wheels_curve_gauge.stl) and [`vac_nozzle_wheels_clip_test.stl`](/static/woodworking-3d/vac_nozzle_wheels_clip_test.stl) · print 1 each, then [`vac_nozzle_wheels_left.stl`](/static/woodworking-3d/vac_nozzle_wheels_left.stl) and [`vac_nozzle_wheels_right.stl`](/static/woodworking-3d/vac_nozzle_wheels_right.stl) · print 1 each · 2 × 608 bearings, CA or epoxy · source [`generate_vac_nozzle_wheels_stls.py`](/static/woodworking-3d/generate_vac_nozzle_wheels_stls.py) (nozzle size, curve, clip depth and wheel position are named parameters)

## Drill bit holder

<img src="/static/woodworking-3d/previews/bit_holder_2x.png" width="240" align="right">

**For:** keeping two spare ¼″ hex bits on the drill, held by magnets.

A small rounded block that screws to the drill where a belt clip would go. Two hex pockets take ¼″ hex-shank bits, and a magnet under each pocket holds the bit in. It was designed from scratch around the numbers on the DeWalt Magnetic Bit Holder model page (SyltetOy): a ø10 × 3 mm magnet, an M3 × 18 screw and a screw head of at most ø6 mm. The shape is new.

| Feature | Value |
|---|---|
| Block | 32 × 13 × 25.9 mm. Every outer edge and corner has a 2.5 mm radius, and each pocket mouth a 0.8 mm lead-in, so there is nothing sharp to scratch you |
| Pockets | Two hexes, 6.7 mm across flats (the 6.35 mm bit plus 0.35 mm for printed ASA), 20 mm deep, 16 mm apart |
| Magnets | Measured ø10.0 × 2.94 mm, one under each pocket in a ø10.2 × 3.14 mm slot, with 2 mm of plastic below and a 0.8 mm roof above |
| Screw | M3 clearance hole on the centre line between the pockets with a ø6.4 × 2 mm head counterbore on the front. The back is flat and sits on the drill. About 5 mm of an M3 × 18 screw reaches the drill, so check that against your drill |
| Grooves | Nine 1.6 mm wide, 0.65 mm deep rounded grooves leaning 30° from vertical across the front, kept clear of the screw head |

**Print:** upright with the pockets facing up, in **ASA**, 4+ perimeters, 100% infill. **Pause at Z = 5.14 mm**, drop both magnets in with the same pole up, and resume. A dab of glue on top of each magnet helps.

[`bit_holder_2x.stl`](/static/woodworking-3d/bit_holder_2x.stl) · print 1 · 2 magnets ø10 × 2.94 mm, 1 M3 × 18 screw · source [`generate_bit_holder_stls.py`](/static/woodworking-3d/generate_bit_holder_stls.py) (pocket size, magnet size and clearance, groove angle and pitch are named parameters)
