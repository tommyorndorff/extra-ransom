---
title: 3D-Printed Rodmaking Tools
weight: 60
sidebar:
  order: 60
---

Small shop tools for the bamboo build process. The blank-making tools tie to steps of the [Morgan Hand Mill workflow](/docs/rods-and-fishing/making/morgan-hand-mill/); the grip, ferrule, and finishing tools serve the later stages the class notes stop short of. All are FDM-printable in PETG or PLA, generated parametrically, and validated watertight. STLs export in print orientation.

**Parametric source:** [`generate_rod_tools_stls.py`](/static/rod-tools-3d/generate_rod_tools_stls.py) — edit the parameter block (indicator stem size, ferrule bore, PVC diameter) and re-run to fit your hardware. The cork grip caliper has its own script, linked in its section.

---

## Depth-gauge base

<img src="/static/rod-tools-3d/previews/depth_gauge_base.png" width="180" align="right">

**For:** checking strip dimensions over steel planing forms — the "set taper from spreadsheet" and final-planing steps.

A 70 × 40 base that rides the flats of the planing form on two end pads (the middle is relieved so bamboo dust doesn't tilt it). A 3/8"-stem dial indicator drops through the centre bore and a printed pinch slit with an M4 cross-bolt clamps it: the socket-head bolt drives through a deep access tunnel on one side, and the nut drops into a top-loaded hex track on the other. Fit a 60° contact point to the indicator and it reads strip depth in the form groove directly.

[`depth_gauge_base.stl`](/static/rod-tools-3d/depth_gauge_base.stl) · print 1 · hardware: M4 × 35 socket-head bolt + nut, dial indicator with 3/8" stem and 60° point

## Node-sanding jig

<img src="/static/rod-tools-3d/previews/node_sanding_jig.png" width="180" align="right">

**For:** "sand nodes on disc sander until flat & flush with enamel" — the fancy sanding jig the class notes tell you to use if you have one.

A 90 mm block with an 8.2 mm channel: the strip lies enamel-down with the node proud of the face, and the printed tapered wedge presses in alongside to friction-lock it — no hardware at all. Present the jig face to the disc sander and the node sands dead flush without dishing the strip on either side.

[`node_sanding_jig.stl`](/static/rod-tools-3d/node_sanding_jig.stl) + [`node_jig_wedge.stl`](/static/rod-tools-3d/node_jig_wedge.stl) · print 1 each · no hardware

## Strip-sanding plate

<img src="/static/rod-tools-3d/previews/strip_sanding_plate.png" width="180" align="right">

**For:** flattening/leveling the enamel face along a strip's full length — the hand-sanding counterpart to the node jig above.

A 250 mm plate with a 60° V-channel down its length. The strip drops in point-down on its beveled (pith-side) edge; the enamel face sits proud above the flat rails on either side. Run a flat sanding board over the top — once the board rides the rails flush, the enamel face is level for the whole length, and the rails stop you from sanding past it.

[`strip_sanding_plate.stl`](/static/rod-tools-3d/strip_sanding_plate.stl) · print 1 · no hardware

## Binding-cord spool caddy

<img src="/static/rod-tools-3d/previews/spool_caddy.png" width="180" align="right">

**For:** cord payoff during binding — implements the Garrison article's spool fix.

The bulk cord spool rides an M8 axle that drops into open cradle slots in the two uprights. The Ø3.5 socket in the base takes a 1/8" brass rod bent into an overhead loop: cord comes off the spool up through the loop, and the springy rod absorbs tension spikes instead of passing them into the wrap — the exact shock-absorber trick from the [Garrison Binder](/docs/rods-and-fishing/making/binders/garrison-binder/) article.

[`spool_caddy.stl`](/static/rod-tools-3d/spool_caddy.stl) · print 1 · hardware: M8 × 120 bolt (or M8 rod) + washers, ~300 mm of 1/8" brass rod, 4 wood screws

## Cork press

<img src="/static/rod-tools-3d/previews/cork_press_knob.png" width="180" align="right">

**For:** gluing up a grip from cork rings.

Two Ø60 pressure discs and two six-lobed knobs with captive ¼-20 nuts. Stack glued cork rings on a length of ¼-20 threaded rod between the discs, spin the knobs down, and leave it to cure. Press the grip off-rod, then ream to the blank and glue it on.

[`cork_press_disc.stl`](/static/rod-tools-3d/cork_press_disc.stl) ×2 · [`cork_press_knob.stl`](/static/rod-tools-3d/cork_press_knob.stl) ×2 · hardware: ¼-20 threaded rod ~300 mm (12″) and two ¼-20 hex nuts

## Cork grip caliper

[![The caliper on a grip, and a close-up of the pointer reading 0.94 inch](/static/rod-tools-3d/previews/cork_caliper.png)](/static/rod-tools-3d/previews/cork_caliper.png)

**For:** measuring a cork grip's diameter to about 0.01″ when you don't own calipers, for example to check it against the [grip templates](/docs/rods-and-fishing/making/cork-grips/templates/). Designed, not printed or tested yet.

The jaws are short and the pointer is long, so 0.01″ at the grip moves the pointer about 1 mm. No vernier: each dark bar is 0.01″ wide and so is each gap, so **every bar edge is a hundredth**. The pointer's straight right-hand edge is the one to read. At the numbered marks and the short marks at each 0.05″, use the mark's left edge.

| | |
|---|---|
| Range | 0.45″ to 1.40″ (the grip patterns run 0.68″ to 1.13″) |
| Pointer to jaw ratio | 3.7 : 1; a 0.01″ bar is 0.91 to 1.03 mm wide |
| Jaw tips | 8 mm rounds with a 0.8 mm contact band; both tips meet in the same plane |
| Pivot | 45° printed cone, so tightening the nut takes out side play |
| Error from the grip's slope | up to 0.003″ at the steepest point of the patterns |
| Error from jaw flex | about 0.001″ at a light 1 N (4 oz) touch (est.) |
| Printed size | scale arm 119 × 210 × 11 mm; pointer arm 42 × 199 × 11 mm |

[`cork_caliper_scale_arm.stl`](/static/rod-tools-3d/cork_caliper_scale_arm.stl) + [`cork_caliper_pointer_arm.stl`](/static/rod-tools-3d/cork_caliper_pointer_arm.stl) · print 1 each · hardware: ¼-20 × 1″ hex bolt, ¼″ flat washer (⅝″ OD), ¼″ split lock washer, ¼-20 wing nut · source: [`generate_cork_caliper_stls.py`](/static/rod-tools-3d/generate_cork_caliper_stls.py)

**Print.** PETG or PLA, 0.2 mm layers or finer, 4 perimeters, 40% infill, no supports, in the orientation supplied (the pointer arm lies upside down). Use a 0.4 mm nozzle or smaller. For a dark scale, change filament 0.6 mm (three 0.2 mm layers) below the scale's top face, at 4.4 mm; the cone and jaw tip above it come out in the second color too. Or rub dark crayon or paint into the bars and wipe the face.

**Assemble.**

1. Push the bolt up through the scale arm from below. It breaks through a thin printed skin above the head pocket.
2. Rub candle wax on the cone, drop the pointer arm on, then add the flat washer, lock washer and wing nut.
3. Snug the nut and swing the arm back and forth a few dozen times to polish the cone. The two arms should not touch anywhere but the cone. The gap between the hubs is designed at 0.6 mm; if they rub, sand the flat face of the pointer arm's hub, not the cone or its hole.
4. Set the nut so the pointer stays where you leave it but moves with a light push.

**Calibrate before trusting it.** Printed parts are rarely the exact size, so expect a fixed offset. Measure things of known size and write the correction on the arm:

| Standard | Diameter |
|---|---|
| ½″ drill shank (full-size, not reduced) | 0.500″ nominal |
| Dime | 0.705″ |
| Penny | 0.750″ |
| Nickel | 0.835″ |
| Quarter | 0.955″ |
| Dollar coin | 1.043″ |

Coin sizes are the legal or Mint figures ([31 U.S.C. § 5112](https://www.law.cornell.edu/uscode/text/31/5112) ([archive](https://web.archive.org/web/2024/https://www.law.cornell.edu/uscode/text/31/5112)), [US Mint table, 2020 copy](https://webarchive.library.unt.edu/web/20201218003308/https://www.usmint.gov/learn/coin-and-medal-programs/coin-specifications)). Use unworn coins, and center the coin's edge on the tips' narrow band. If the shank and the coins all read 0.01″ high, subtract 0.01″. If the error grows steadily with size, note it at each standard and use the nearest one. If repeat readings of one coin differ by more than 0.01″, tighten the nut a little or polish the cone more.

**Measure.** Stop the lathe. Close the jaws slightly smaller than the grip, hold the caliper square to it, and push it straight on until the tips pass the widest point. The grip opens the jaws and friction holds the reading, so you can lift it off and read it. Take a second reading a quarter turn round and average the two.

**Turn to a size.** Set the pointer to the target, tighten the nut, and try it on the stopped grip as you sand. Stop when it just slips over.

**Why not something simpler?** A downloaded set of printed outside calipers was looked at for comparison; none of its geometry is used. It has two 3 mm arms on a 6 mm pin and no scale, so you would still need a ruler. Its pin and holes are both exactly 6 mm, with no clearance, and its arms are stacked, so the tips sit in different planes. A one-piece tapered V slot was also considered. At a 5° half-angle it spreads the scale well, but it wedges: it squeezes the cork with nearly six times the push (ignoring friction), and the contact point is hard to see.

## Finishing V-stands

<img src="/static/rod-tools-3d/previews/finishing_v_stand.png" width="180" align="right">

**For:** supporting and hand-turning a blank during wrap finishing and varnish work.

120 mm-tall stands with a deep 90° V. Glue felt into the V so the blank turns without marking. Print two (or three for long butt sections) and screw them to a board at whatever spacing the section needs.

[`finishing_v_stand.stl`](/static/rod-tools-3d/finishing_v_stand.stl) ×2 · hardware: felt strip, 4 wood screws

## Ferrule slitting collar

<img src="/static/rod-tools-3d/previews/ferrule_slit_collar.png" width="180" align="right">

**For:** cutting even serrations in ferrule tangs.

A collar that slips over the ferrule with six 0.7 mm saw-guide slots. The slots stop 4 mm above the base, so the jeweler's saw bottoms out at a consistent depth and the cuts land at exactly 60° spacing. The bore is parametric — regenerate for each ferrule size you use (the included STL is Ø7.0).

[`ferrule_slit_collar.stl`](/static/rod-tools-3d/ferrule_slit_collar.stl) · print per ferrule size · hardware: jeweler's saw

## Varnish dip-tube cap

<img src="/static/rod-tools-3d/previews/dip_cap.png" width="180" align="right">

**For:** dust-free drying after dip-varnishing in a 1.5" PVC tube.

Caps the tube; the Ø10 centre hole passes the hanging wire so the freshly dipped section can drip and dry inside, sealed from shop dust. It prints pocket-up with zero overhang — flip it over to fit the tube. Regenerate `PVC_OD` if your tube measures differently.

[`dip_cap.stl`](/static/rod-tools-3d/dip_cap.stl) · print 1

---

## Sherline lathe and mill parts

Printed accessories for the Sherline lathe and mill (see [turning on a Sherline lathe](/docs/rods-and-fishing/making/cork-grips/sherline-turning/)). Parts here are other people's STLs, not generated, so there is no parameter script; edit them in your CAD tool.

### Tommy bar handle

**For:** a hex end cap for the Sherline's small tommy bars, so they don't roll off the bench. Glued on, the hex stops the bar rolling.

**Source:** [Sherline Tommy Bar Handle on Printables](https://www.printables.com/model/974448-sherline-tommy-bar-handle) ([archive](https://web.archive.org/web/2024/https://www.printables.com/model/974448-sherline-tommy-bar-handle)). The page blocks automated fetching, so its author, license and notes were not read; check the license there before redistributing the STL. The dimensions below are measured from the downloaded file, not taken from the page.

A 15.8 mm hexagonal cap, 6.0 mm across flats (6.9 mm across corners, corners lightly rounded), with a blind Ø3.96 mm bore (about 5/32″, (est.) read off the mesh) 12.4 mm deep from one end, drill-point bottom, and a small lead-in chamfer at the mouth. The walls at the flats are about 1.0 mm. It is a single watertight body. It prints standing on its closed end with the bore up, no supports.

[`sherline_tommy_bar_handle.stl`](/static/rod-tools-3d/sherline_tommy_bar_handle.stl) · print 1 per bar end · hardware: 5/32″ (4 mm) rod, CA or epoxy

> The bore is the rod's nominal size, with no clearance added. Unless your printer runs loose, test-print a short sample and ream the bore if the rod won't enter, or leave it as a press fit and add glue. Which bar diameter the designer intended is **(unverified)**; check your own bars before printing several.

## Print settings

PETG or PLA, 0.2 mm layers, 3–4 perimeters, 30–40% infill. No supports on any part. The depth-gauge base benefits from a dead-flat first layer — print it alone on a clean bed.

## Related

- [Morgan Hand Mill](/docs/rods-and-fishing/making/morgan-hand-mill/) — the build process these tools serve
- [3D-Printed Garrison Binder](/docs/rods-and-fishing/making/binders/printed-garrison-binder/) — the binder these support
- [Ring-Flyer Orbit Binder](/docs/rods-and-fishing/making/binders/ring-flyer-binder/) — design study for an orbiting-spool binder
