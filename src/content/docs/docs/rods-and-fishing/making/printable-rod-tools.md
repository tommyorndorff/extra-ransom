---
title: 3D-Printed Rodmaking Tools
weight: 60
sidebar:
  order: 60
---

Small shop tools for the bamboo build process. The blank-making tools tie to steps of the [Morgan Hand Mill workflow](/docs/rods-and-fishing/making/morgan-hand-mill/); the grip, ferrule, and finishing tools serve the later stages the class notes stop short of. All are FDM-printable in PETG or PLA, generated parametrically, and validated watertight. STLs export in print orientation.

**Parametric source:** [`generate_rod_tools_stls.py`](/static/rod-tools-3d/generate_rod_tools_stls.py) — edit the parameter block (indicator stem size, ferrule bore, PVC diameter) and re-run to fit your hardware. The cork grip caliper, the cork turning mandrel, the bodkin and the tippet spool hub have their own scripts, linked in their sections.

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

## Cork sanding block

[![A Ritz sanding block, the block against the turning cork, and the faces of all four blocks](/static/rod-tools-3d/previews/cork_sanding_block.png?v=20261228)](/static/rod-tools-3d/previews/cork_sanding_block.png?v=20261228)

**For:** sanding a cork grip to shape on the lathe. Designed, not printed or tested yet.

One long face is the outline of the finished grip, with sandpaper stuck to it. Push it straight at the spinning cork and the cork takes that shape, with nothing to measure along the way. The back is flat, for truing the rings to a cylinder first. Print the block for the [pattern](/docs/rods-and-fishing/making/cork-grips/templates/) you want:

| Block | Size | Paper, each face | True the cylinder to | Fattest at |
|---|---|---|---|---|
| [Ritz](/static/rod-tools-3d/cork_sanding_block_ritz.stl) | 7″ | 1⅛″ × 7″ | 1⅛″ | both ends |
| [Full wells](/static/rod-tools-3d/cork_sanding_block_full_wells.stl) | 7½″ | 1⅛″ × 7½″ | 1.10″ | rear end |
| [Snub-nose half wells](/static/rod-tools-3d/cork_sanding_block_snub_nose_half_wells.stl) | 7″ | 1⅛″ × 7″ | 1.06″ | rear end |
| [Western](/static/rod-tools-3d/cork_sanding_block_western.stl) | 7½″ | 1⅛″ × 7½″ | 1.10″ | rear end |

Source: [`generate_cork_sanding_block_stls.py`](/static/rod-tools-3d/generate_cork_sanding_block_stls.py)

**Print.** PETG or ASA, 0.2 mm layers, 4 perimeters, 15% infill, no supports, lying on its side as supplied. Avoid PLA: it softens at about 60 °C (140 °F), PETG at about 80 °C and ASA at about 100 °C.

**Heat.** Cork is an insulator, so the heat from sanding goes into the paper and the block. Light pressure, short passes and clean paper keep it down; clogged paper and leaning on it do the opposite. Touch the paper between passes, with the block off the cork. If it is too hot to keep a finger on, let it cool. The tape or glue will probably let go before PETG softens.

**Paper.** Cut 1⅛″ strips across the 9″ width of a standard sheet. Stick one to each long face with spray adhesive or thin double-sided tape. Press it well into the hollows so it doesn't bridge them. Use 60 or 80 grit to shape and 150 to smooth; peel and replace, or print a second block for the finer grit.

**Use.**

1. True the cork to a cylinder with the flat back, down to the diameter in the table.
2. Stop the lathe. Pencil a line round the cork at its fattest point (both ends for a Ritz) and a few more along its length.
3. Hold the block by the finger grooves with **FRONT** at the front of the grip and the two engraved lines at the ends of the cork.
4. Start the lathe at roughing speed and push the block straight at the grip with light, even pressure. Don't slide it along the cork; that smears the shape. Lift it off often to clear the dust and let the cork cool.
5. The cork is cut first where the finished grip is thinnest. Stop when the pencil line at the fattest point just starts to go: the whole face is now touching and the grip is at size.
6. Smooth with the finer grit in the same position, then finish with loose strips.

The cork's end washers must be no bigger than ⅝″ across, so the block's ends can pass over them.

## Cork turning mandrel

[![The mandrel between a chuck and a live centre with a grip on it, the hex in three jaws, and the divot in the small end](/static/rod-tools-3d/previews/cork_mandrel.png?v=20261231)](/static/rod-tools-3d/previews/cork_mandrel.png?v=20261231)

**For:** holding a cork grip on the lathe while you sand it, when its bore is already reamed to a taper. Designed, not printed or tested yet. For rings still on a ¼″ bore, use the threaded rod in [Sherline turning](/docs/rods-and-fishing/making/cork-grips/sherline-turning/) instead.

| | |
|---|---|
| Grip | 7″ long, bored 12 mm at the butt and 8 mm at the tip |
| Taper | 12.45 mm at the shoulder to 8 mm, so a bore reamed up to about 0.4 mm oversize still wedges |
| Nose | 10 mm of straight 8 mm past the tip, so the paper clears the live centre |
| Hex | 10 mm across flats, 20 mm long |
| Divot | 60°, 4 mm across, 3.5 mm deep |
| Overall | 228 mm (9″) |

[`cork_mandrel.stl`](/static/rod-tools-3d/cork_mandrel.stl) · print 1 · no hardware · source: [`generate_cork_mandrel_stl.py`](/static/rod-tools-3d/generate_cork_mandrel_stl.py)

**Print.** PETG or ASA, 0.16 mm layers, 5 perimeters, 100% infill, a brim, no supports. Print it lying on its flat, as supplied, so the layers run along its length; standing up, it could snap at a layer line. On a 220 mm bed, turn it 45°.

**Use.**

1. Put the hex in the 3-jaw chuck with **one jaw on the face opposite the flat** and the shoulder against the jaws.
2. Slide the grip on, butt end first, and push it toward the chuck with a slight twist until it wedges. Don't force it; cork splits.
3. Bring the live centre into the divot, just firmly enough that it turns with the mandrel. Too much pressure bows the mandrel.
4. Spin it slowly by hand and check that it runs true, then sand with light pressure. The middle bends about 0.45 mm under a 5 N (1 lb) push (est.), so finish with very light passes.
5. Stop the lathe, back off the centre and twist the grip off toward the small end.

If the grip slips or rocks, its bore doesn't match the taper: wrap masking tape round the mandrel at the loose end. For another bore or length, change `BUTT_D`, `TIP_D` and `GRIP_L` and re-run the script.

## Bodkin

[![The needle lying in its pocket and cradle at the second pause, the finished bodkin, and cuts through the needle and a magnet](/static/rod-tools-3d/previews/bodkin_body.png)](/static/rod-tools-3d/previews/bodkin_body.png)

**For:** a needle with a proper handle, for picking out thread, placing a drop of varnish or cleaning a guide foot. Three small magnets park it on a steel tool or lamp, by its side or its butt. The print pauses twice, for the magnets and for a sewing needle, and closes over them all. Designed, not printed or tested yet.

| | |
|---|---|
| Needle it fits | 1.25 mm round shank; flat eye end 0.88 mm thick, 1.91 mm wide, 15 mm long |
| Needle in the body | 30 mm: the 15 mm eye end and 15 mm of shank |
| Body | 75 mm long, 16 mm hexagon across the flats, every outside edge and corner rounded to 1.6 mm |
| Pocket width | 1.55 mm at the shank, 2.21 mm at the eye (0.15 mm clearance each side) |
| Glue cup | 5 mm across inside a rounded rim, 2 mm deep; holds about 0.03 ml, roughly a drop |
| Break-off cradle | 20 mm in front of the nose, joined by a tab one layer (0.2 mm) thick and 1.2 mm wide at the snap |
| Longest needle it balances | about 95 mm overall; drawn and checked for 80 mm |
| Flat magnets | two 6 × 2 mm discs, 0.8 mm above the bed-side face, centered 13 and 27 mm from the butt |
| Butt magnet | one 6 × 2 mm disc on edge, 0.9 mm behind the butt face and 2.4 mm below its center |
| Magnets' pull on thick, flat steel | about 500 g for the two flat ones, 190 g at the butt (est.: calculated for N42); the bodkin weighs 20 g or less |
| Carving | scrolls, bands and fans of side-by-side gouge cuts, 0.6 mm wide and 0.4 mm deep, in the face opposite the flat magnets |
| **Pause 1, two flat magnets** | **at 3.0 mm: after layer 15, before layer 16** (0.2 mm layers) |
| **Pause 2, butt magnet and needle** | **at 8.6 mm: after layer 43, before layer 44** |

The 16 mm hexagon makes a stout handle, a bit over four times as long as it is wide, that is easy to grip and slow to roll. The flat it prints on is trimmed by 0.2 mm so the rounded edges beside it print cleanly; the body is 15.8 mm that way. The needle runs 30 of the 75 mm; the rest is handle. The eye lies flat and is wider than the shank's slot, so it can't pull through or roll over; the glue takes up the last bit of play.

A needle longer than about 56 mm is nose-heavy and would tip out of the open pocket. So the print includes a small cradle in front of the nose, with a slot in line with the pocket and at the same height. The needle lies in both until the body closes over it, and then the cradle snaps off.

The two flat magnets hold through the face the bodkin was printed on, the one with the cradle's tab; the carving marks the opposite side. The third holds the bodkin by its butt. It sits a little below the center of the butt face so it can go in at the same pause as the needle, instead of needing a third pause. Either pole can face either way, since both hold to steel. Hung by the butt, the needle points straight out, so use the flat side anywhere a hand might brush past.

[`bodkin_body.stl`](/static/rod-tools-3d/bodkin_body.stl) · print 1 · hardware: one sewing needle, three 6 × 2 mm neodymium disc magnets, CA glue · source: [`generate_bodkin_stl.py`](/static/rod-tools-3d/generate_bodkin_stl.py) (needs `generate_rod_tools_stls.py` beside it)

**Slice.** PETG or PLA, 0.4 mm nozzle, 4 perimeters, 40% infill, no supports, lying on a flat as supplied. Every layer must be 0.2 mm, **including the first**, with variable layer height off, or the pauses land at the wrong height. PLA is the safer choice for the magnets: ordinary neodymium magnets are rated to about 80 °C (K&J Magnetics' figure), and above that they can lose strength for good. A 60 °C PLA bed stays under it; a PETG bed at 70–80 °C is at the edge, so use the coolest bed that holds, or buy a high-temperature (SH) magnet. The hot plastic laid over the magnets is a thin layer that cools fast, but how warm they get is untested. The carving is about as fine as a 0.4 mm nozzle can go: the lands between cuts are one line wide. Leave ironing off, turn on the Arachne wall generator if your slicer has it, slow the last two layers down, and check in the preview that they show the cuts. If a land feels sharp, rub the face with fine sandpaper. Keep the body and cradle as one object: don't split them or let the slicer drop the thin tab. In the preview, layer 1 should show the tab joined to the body. The cradle is a small tower on a 14 mm foot one layer thick, so start on a clean bed and make sure the foot has stuck. If you add a brim, it will cover the snap point, and you will have to cut it there with a knife. Print it alone, with the nose pointing at empty bed, because the needle sticks out over the plate for the second half. Turn off any purge or wipe tower.

**Add both pauses.** Slice, open the preview and drag the vertical layer slider to **layer 16, height 3.2 mm**. Add a pause, then do the same at **layer 44, height 8.8 mm**.

- **PrusaSlicer:** right-click the orange plus on the slider and choose *Add pause print (M601)*. The pause comes [before the chosen layer](https://help.prusa3d.com/article/insert-pause-or-custom-g-code-at-layer_120490) ([archive](https://web.archive.org/web/2024/https://help.prusa3d.com/article/insert-pause-or-custom-g-code-at-layer_120490)).
- **Bambu Studio or OrcaSlicer:** right-click the plus on the slider and choose *Add Pause*. Set the print sequence to by layer, not by object.

Check both before printing. At layer 15 the preview shows the two round magnet pockets open, and at layer 16 they are roofed over. The needle's pocket and the slot at the butt are open at layer 43 and roofed at layer 44. The printer has to stop between the two layers of each pair. Menu names change between versions, and the printer's firmware must support the pause command.

**First pause: the two flat magnets.**

1. Try each magnet dry, with plastic or brass tweezers. It should drop in and sit 0.2 mm below the printed surface. Lift it out again with a bit of steel.
2. Put a small dot of gel CA on each pocket floor, press the magnets down one at a time and let the glue set. Keep the spares well away, or they will jump together. **Don't skip the glue.** A hardened-steel nozzle, and some stainless ones, are magnetic and can lift a loose magnet into the print. A plain brass nozzle isn't, but other steel parts of the print head may still pull. A steel print plate pulls the magnets down, which helps.
3. Check that they are stuck: touch a steel screwdriver to each and lift gently. Then lay a straightedge across the top. Nothing may stand above the print.
4. Resume, and watch the first two layers close over the magnets. The roofs are 6 mm bridges, and may sag onto the magnets, which does no harm.

**Second pause: the butt magnet, then the needle.**

Glue the third magnet first: a dot of gel CA in the slot behind the butt face, then push the magnet down on edge until it touches bottom, 0.2 mm below the surface. Let it set and give it the same screwdriver test. Then:

1. Lay the needle straight down into the pocket and the cradle together, eye end first and flat side down, with the point past the cradle. It should drop in and sit just below the printed surface (0.15 mm by design). If it doesn't fit, clear the slot with a knife tip or cancel here. Raise `CLR` in the script and try again.
2. Let go. The needle should stay put with no glue. If its point is so near the cradle that the thin part rests in the slot, the eye end may lift; hold that one down with a tiny dot of gel CA under the shank, let it set, and ventilate, because hot CA gives off irritating fumes.
3. Lay a straightedge across the top of the body. **Nothing may stand above the print**, or the nozzle will hit it.
4. Keep the bed hot, don't push the part loose, and resume. Watch the first layer go over the pocket.

**Finish.** Take the print off the bed with the cradle still on; the magnets will cling to a steel plate, so flex it. Hold the body and bend the cradle down, away from the needle, until the tab snaps at the nose. Trim the stub and sand it flush, along with any ridge on the bed side; the edges only feel soft once those are gone. Then stand the bodkin point up and put one drop of thin CA in the cup. Let it soak down the needle, and top up if you want the cup full. Mind the point: push it into a cork when you put it away.

**Other needles.** Measure yours and change the needle block at the top of the script. A different thickness also means moving `Z_FLOOR` and `Z_PAUSE` in steps of 0.2 mm. The script stops with a message if the needle doesn't fit, stands too high at the pause, misses the cradle or isn't fully covered, and it prints both pause layers. The magnets and the carving have their own blocks. The scrolls and bands are laid out in `carving()`; the fans between them are placed at random from a fixed seed (`CV_SEED`).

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

## Tippet spool hub

[![The hub and cap, and a cut through the locked cap with three spools and two spacers on the sleeve](/static/rod-tools-3d/previews/tippet_hub.png)](/static/rod-tools-3d/previews/tippet_hub.png)

**For:** carrying large-arbor TroutHunter tippet spools, with their 24.5 mm hole, on a holder with a thin post such as the Fishpond Headgate (9.5 mm). A one-off on this page: it's for fishing, not rodmaking. The sleeve is smooth, so each spool turns by itself. **The two-spool hub is printed and works well**, with its cap and spacer. The three-spool hub is the same part with a longer sleeve, and hasn't been printed yet.

| | |
|---|---|
| Spools | 3, or 2 on the shorter hub; each with a 24.5 mm hole; 8.5 mm tall with the snap ring (measured) |
| Snap ring | 27.5 mm across; the recess it clicks into is 27.0 mm (measured) |
| Bore | 10.0 mm, for a 9.5 mm post |
| Sleeve | 24.1 mm across, 0.4 mm under the spool's hole |
| Spacers | loose rings, 0.8 mm thick: 2 for three spools, 1 for two |
| Room above the stack | 0.4 mm with the cap pushed down, about 0.75 mm with it pulled up |
| Flange, cap and spacers | 29 mm across, too wide to drop into a recess |
| Lock | 3 tabs, about a 30° clockwise turn, past a small bump to an end stop |
| Height with the cap on | 34.6 mm for three spools, 25.3 mm for two |

The cap stops on the hub, not on the spools, so it can't clamp them. The bump is there because a turning spool can rub the cap toward unlocked.

**Why spacers.** These spools click together, a ring on one into a recess in the next, and snapped together they turn as one. Put a spacer between each pair, so the rings can't click in: spool, spacer, spool, spacer, spool, then the cap.

**Which way up.** Either way works. The cap and flange are 29 mm across, so they overlap the rim of a spool's 27.0 mm recess by 1 mm all round and can't drop in. With the snap rings toward the cap, the cap bears on a ring instead and the recess goes against the flange. The cap needs no step to fit the recess, because the sleeve already centers the spools.

[`tippet_test_hub.stl`](/static/rod-tools-3d/tippet_test_hub.stl) · [`tippet_cap.stl`](/static/rod-tools-3d/tippet_cap.stl) · [`tippet_hub.stl`](/static/rod-tools-3d/tippet_hub.stl) (three spools) or [`tippet_hub_2_spools.stl`](/static/rod-tools-3d/tippet_hub_2_spools.stl) (two) · [`tippet_spacer.stl`](/static/rod-tools-3d/tippet_spacer.stl) ×2 or ×1 · no hardware · source: [`generate_tippet_hub_stls.py`](/static/rod-tools-3d/generate_tippet_hub_stls.py)

**Check the sizes.** If one spool isn't 8.5 mm tall, change `SPOOL_H` and re-run the script. The Headgate holds about 5″ (127 mm) of stacked spools, enough for three of these hubs. On another holder, check that the post has room.

**Print the test hub and the cap.** The test hub is one spool tall and has the same sleeve and lock as the full one. ASA or PETG, 0.12–0.16 mm layers, 3–4 perimeters, no supports: hub flange down, cap flat face down, as supplied. For ASA use an enclosure, and a brim if the flange lifts. Put one spool on, drop the cap over the slots, push down and turn it clockwise. The spool should spin freely and the cap should click and stay. Then print the full hub and its spacers; the same cap fits.

**With two spools,** you can skip the test hub and print the two-spool hub, the cap and one spacer. It tests the same things, and the spacer too. Lock the cap, hold one spool and turn the other: the held one should stay still. Give it a few dozen turns each way and check that the cap hasn't crept loose. Don't put two spools on the three-spool hub, where they'd have over 9 mm of slack.

| If | Change |
|---|---|
| The spool drags on the sleeve | lower `SLEEVE_D` (try 23.9) |
| The spool wobbles too much | raise `SLEEVE_D` (try 24.2) |
| The cap won't slide over the tip | raise `REC_D` (try 24.3) |
| The cap turns with no click, or works loose | raise `DETENT` by 0.05 |
| The cap won't turn past the bump | lower `DETENT` by 0.05; 0.25 or less means no click |
| The post is tight in the bore | raise `BORE` |

The script stops with a message if the cap can't go on, turn and hold, if it would clamp the spools, or if the sleeve is too big for them.

---

## Print settings

PETG or PLA, 0.2 mm layers, 3–4 perimeters, 30–40% infill, unless a tool's section says otherwise. No supports on any part. The depth-gauge base benefits from a dead-flat first layer — print it alone on a clean bed.

## Related

- [Sherline tommy bar handle](/docs/machine-shop/tommy-bar-handle/) — a printed hex cap for the lathe and mill tommy bars
- [Morgan Hand Mill](/docs/rods-and-fishing/making/morgan-hand-mill/) — the build process these tools serve
- [3D-Printed Garrison Binder](/docs/rods-and-fishing/making/binders/printed-garrison-binder/) — the binder these support
- [Ring-Flyer Orbit Binder](/docs/rods-and-fishing/making/binders/ring-flyer-binder/) — design study for an orbiting-spool binder
