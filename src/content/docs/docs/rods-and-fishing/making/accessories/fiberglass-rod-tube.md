---
title: Fiberglass Rod Tubes with Printed Threaded Ends
---

A **proposed** build: fly-rod tubes laid up in epoxy and E-glass cloth on a metal **mandrel**, with **3D-printed ends** bonded on afterward: a **threaded collar and screw cap** at one end and a **permanent plug cup** at the other. The first is the **9′ 4-piece** tube (**2.2″-class bore, about 32″ long**). The second is a **7′ 2-piece bamboo** tube (about 45″ long). It is the glass-and-plastic sibling of the [coopered wooden tube](/docs/rods-and-fishing/making/accessories/rod-tube/), and it reuses that page's bundle sizing.

## Drawings

Click a drawing to open it full size.

**9′ 4-piece: half sections through both ends**

[![Half sections through the 9-foot tube's two ends: a threaded collar bonded over the tube with a screw cap on top, and a plug cup bonded over the other end](/static/woodworking/fgtube-9ft-ends.svg)](/static/woodworking/fgtube-9ft-ends.svg)

**7′ 2-piece cane: half sections through both ends**

[![Half sections through the 7-foot tube's two ends, same design on a 2-inch bore](/static/woodworking/fgtube-7ft-ends.svg)](/static/woodworking/fgtube-7ft-ends.svg)

The drawings and every number below come from `tools/woodworking/fiberglass_tube_drawings.py` (millimetres; standard library only). Edit its constants and re-run it, then re-run the STL script (see *3D-printed parts*).

## How the pieces fit together

1. The **glass tube** is made on the mandrel, so its **inside diameter is the mandrel's outside diameter**. Nothing inside it needs finishing.
2. The tube is cut to length, then the printed **collar** is bonded over one end and the **cup** over the other. Both go on the **outside**, so the bore stays full size. A collar *inside* the tube would narrow the opening the rod has to pass through.
3. The collar has a **ledge** the tube end butts against, a **flange** the cap seats on, and a coarse **external thread**. The **cap** screws on over it. The cup is the same outside diameter as the cap, so the tube looks symmetrical.
4. The ends are bonded **after** the tube has cured. They never see the cure heat (see *Heat and filament*).

## The numbers

| Item | 9′ 4-piece | 7′ 2-piece cane |
|---|---|---|
| Rod it holds | longest section about 30″ in its sock (stated, see the [wooden tube page](/docs/rods-and-fishing/making/accessories/rod-tube/)) | two sections of about 42″ to 43″ (est.; measure yours) |
| Bundle that must pass the mouth | **1.77″** (derived on the wooden page) | **1.64″** (est., from the wooden page's cane figure) |
| Mandrel (inside diameter) | **2.25″** = 57.15 mm (chosen: the nearest stock aluminum tube above your 2.2″) | **2.00″** = 50.80 mm (chosen) |
| Wall | **1.0 mm** (4 plies × 0.25 mm, est.) | same |
| Tube outside diameter | **2.329″** = 59.15 mm (est., from the wall) | **2.079″** = 52.80 mm (est.) |
| Mouth (hole in the collar's ledge) | **2.09″** = 53.1 mm | **1.84″** = 46.8 mm |
| Cap and cup outside diameter | **3.00″** = 76.2 mm | **2.75″** = 69.9 mm |
| Clear length (inside, felt to felt) | **31.5″** (chosen) | **45.0″** (chosen) |
| **Glass tube length** | **31.31″** = 795 mm | **44.81″** = 1138 mm |
| **Closed length overall** | **31.98″** | **45.48″** |
| Mandrel length (tube + 38 mm trim each end) | **34.3″**, buy 36″ | **47.8″**, buy 60″ |
| E-glass for 4 plies, 30% waste | about **1.0 yd²** (0.83 m²) | about **1.2 yd²** (1.03 m²) |
| Mixed epoxy | about **170 g** (est.) | about **210 g** (est.) |

All of the above except the stated bundle size and the rod sections are **(derived)** by the script from the chosen constants. The wall thickness, ply thickness and the epoxy-to-glass ratio are **(est.)**. A 6 oz/yd² plain-weave ply cures to roughly a quarter millimetre in a hand layup, and mixed epoxy is about the same weight as the glass (est.). Measure the real tube before printing the ends (see *Build order*).

**Why 2.25″ for the first tube.** You asked for 2.2″. Aluminum tube is commonly sold at 2¼″ outside diameter (general knowledge; check the real stock), so the mandrel sets the bore at 2.25″, which is 0.05″ more than you asked for and gives the sock'd bundle 0.24″ a side. If you turn or sand a mandrel to 2.200″, set `bore_in` to 2.2 and everything follows.

**Why 2.0″ for the cane tube.** A 2″ mandrel is easy to find, and the cane bundle is about 1.64″ (est.), so it has 0.18″ a side.

## Heat and filament

The usual worry is that the printed ends might not survive the **cure**. They don't have to.

- **The ends never see the cure.** Make the glass tube first and bond the ends on afterward with room-temperature epoxy. A thin laminate barely warms as it cures (general knowledge), and the printed parts aren't there yet.
- **Where heat does matter** is a **post-cure of the bare tube** (optional) and a **hot car**. Laminating epoxy at room-temperature cure softens around 50 °C to 60 °C unless it has been post-cured (est.), so the tube, not the plastic, is the first thing to give in a hot car.
- **Glass transition temperatures** (stated, vendors; a rough upper limit, because the load-bearing figure is the lower heat-deflection temperature):

| Filament | Tg | Notes |
|---|---|---|
| PLA | about 60 °C (general knowledge) | rejected: softens in a hot car |
| **PETG** | **80 to 85 °C** | **fine if you print on a plain printer.** Don't leave it above about 50 °C for long (stated) |
| **ASA** | **about 100 °C** | **first choice if you have an enclosure.** UV-stable, sands and paints well |
| Nylon (PA) | about 47 to 80 °C (sources disagree) | **rejected** (below) |
| PET-CF, PA12-CF | HDT above 100 °C only when annealed (stated, vendors) | the next step up if a part ever softens; annealing can warp a 3″ ring |

**Why not nylon.** It is the hardest of these to bond with epoxy: poor wettability, and it absorbs moisture (stated, Permabond), and one study found epoxy on printed PA12-CF weaker than cyanoacrylate. It also swells with humidity, which changes thread clearance, and a 3″ ring warps. The one thing nylon is better at, thread wear, hardly matters for a cap you open a few hundred times.

## The glass tube

**Mandrel.** A smooth, straight, rigid tube. Aluminum is the usual choice and the one used by the rocketry builders whose methods this follows. A **straight mandrel is hard to pull out** (stated, university layup guide), and a taper would fix that, but a taper would also change the bore along its length, so use release, not a taper, and plan to chill the mandrel (see below). Check the real outside diameter with calipers at both ends.

**Release.** Clean the mandrel, apply paste wax in several coats, then a liquid release agent. Builders use [Frekote or Easy-Lease](https://www.rocketryforum.com/threads/making-fiberglass-tubes-as-good-as-vac-bag-without-the-vac-bag.127149/latest) (stated), and some add a layer of plastic film. Test the whole release system on a short offcut of mandrel first.

**Layup.** Four plies of 6 oz/yd² E-glass, **cut on the bias** (45° to the warp) so the weave hugs the mandrel and the tube resists crushing. Alternatives: a braided glass sleeve (no seam; general knowledge) or pre-cut sheets rolled on (roll wrapping). Wet each ply out on a plastic sheet, roll it on, and squeegee. Stagger the seams round the tube.

- **Working time:** epoxy [stops wetting out cloth after about 20 minutes](https://www.rocketryforum.com/threads/making-fiberglass-tubes-as-good-as-vac-bag-without-the-vac-bag.127149/latest) (stated). Use a slow hardener, pre-cut the cloth and mix in small batches.
- **Squeeze-out:** this is a hand layup with no vacuum bag, so keep resin to about 1:1 by weight and squeegee off the excess (est.).

**Consolidation.** Wrap the wet tube in [PTFE-coated shrink tape](https://shop1.r-g.de/en/art/390450-D) or peel ply (stated, supplier), overlapping a third. A builder reports that [shrink tape can deform the layup if it shrinks before the epoxy has set](https://www.rocketryforum.com/goto/post?id=563635), so keep the tube warm and steady (20 °C to 25 °C) until it gels.

**Cure.** Room temperature for 24 hours or more, rotating slowly or on a rack so the resin doesn't sag. An optional **post-cure of the bare tube**, 2 to 3 hours at about 60 °C, raises its softening point (est.). Do it before the printed ends go on.

**Release.** Unwrap, then push or tap the mandrel out. If it sticks, put the whole assembly in a freezer: [aluminum contracts more than the laminate](https://www.rocketryforum.com/goto/post?id=563635) and lets go (stated, one builder's account). Cutting the tube lengthwise is the last resort, because it ruins the tube.

**Trim.** Cut off about 38 mm at each end with a cut-off wheel or fine blade, and sand the ends square. **Glass dust is a skin and lung irritant**: wear a respirator and gloves, and cut wet or with a vacuum at the cut.

## Printed ends

The ends are a **collar** (threaded, with a ledge and a flange), a **cap** (screws on, with a felt pad) and a **cup** (the permanent plug).

| Feature | Value |
|---|---|
| Bond length, collar and cup | **30 mm** (about 1⅛″) over the tube's outside |
| Epoxy line | **0.30 mm** a side (the collar's bore is the tube OD + 0.6 mm) |
| Ledge the tube butts against | **4 mm** thick, **2 mm** lip inward of the bore |
| Thread | **two-start, 5 mm pitch** (10 mm lead), **2.0 mm** tall, **45° flanks**, 0.6 mm crests; about 2¾ turns to seat |
| Cap clearance | **0.25 mm** radial (tune with the coupon) |
| Collar wall under the thread | **3 mm** |
| Cap wall over the thread | **3 mm** |
| Cap top / cup floor | **5 mm** each |
| Felt | 1/16″ (1.6 mm) adhesive felt, in a 1 mm recess in the cap, flat on the cup floor |
| Cup vent | 2.5 mm hole in the floor; **fill it with epoxy** after bonding |

**Why this thread.** The sources agree on coarse pitches, rounded-off crests and 0.1 mm to 0.2 mm of clearance a side, tested with a coupon first ([Sovol](https://www.sovol3d.com/blogs/news/3d-printing-threads-and-screws-how-to-design-reliable-fdm-fasteners)). They disagree on print orientation, but layer direction [matters less on a large-diameter thread](https://makersmakingchange.github.io/OpenAT_Design_Guide/Design_Elements_For_3D_Printed_Parts/Threads.html), so both parts print **standing up**, round and accurate. Both flanks are **45°**, which prints without supports. **Two starts** halves the turns: a single 5 mm thread would need five turns to seat. Teeth this size (2 mm) carry a rod tube's loads easily.

**Bonding.**

- **Surface:** sand the collar's and the cup's bores, and the tube's outside ends, with 80-grit, then wipe with isopropyl alcohol. Printed plastic is smooth and slick, and epoxy holds mechanically on the sanded surface.
- **Adhesive:** a slow epoxy thickened with a bit of fumed silica or similar filler to a peanut-butter consistency, so it fills the 0.3 mm gap and doesn't run.
- **Seat:** push each end on until the tube touches the ledge or the cup floor. Wipe squeeze-out, stand the tube upright while it cures, and check the cap threads on.
- **Insurance (optional):** a wrap of one glass layer over the collar's rim, bridging onto the tube.

**Closing.** Stick felt on the cap and on the cup floor. Fill the cup's vent with a drop of epoxy once the bond has cured.

**The flutes** around the cap give a thumb grip. **A tether:** a 1.5 mm cord through one flute works if you want the cap tied to the tube. Add a **gasket** only if you want the tube water-resistant, which this one isn't designed to be.

## 3D-printed parts

| Part | File | Print | Preview |
|---|---|---|---|
| **Test coupon**, collar | [`fgtube_test_collar.stl`](/static/woodworking-3d/fgtube_test_collar.stl) | **1**, first | <img src="/static/woodworking-3d/previews/fgtube_test_collar.png" width="120"> |
| **Test coupon**, cap | [`fgtube_test_cap.stl`](/static/woodworking-3d/fgtube_test_cap.stl) | **1**, first | <img src="/static/woodworking-3d/previews/fgtube_test_cap.png" width="120"> |
| 9′ collar | [`fgtube_9ft_collar.stl`](/static/woodworking-3d/fgtube_9ft_collar.stl) | **1** | <img src="/static/woodworking-3d/previews/fgtube_9ft_collar.png" width="120"> |
| 9′ cap | [`fgtube_9ft_cap.stl`](/static/woodworking-3d/fgtube_9ft_cap.stl) | **1** | <img src="/static/woodworking-3d/previews/fgtube_9ft_cap.png" width="120"> |
| 9′ cup (plug) | [`fgtube_9ft_cup.stl`](/static/woodworking-3d/fgtube_9ft_cup.stl) | **1** | <img src="/static/woodworking-3d/previews/fgtube_9ft_cup.png" width="120"> |
| 7′ collar | [`fgtube_7ft_collar.stl`](/static/woodworking-3d/fgtube_7ft_collar.stl) | **1** | <img src="/static/woodworking-3d/previews/fgtube_7ft_collar.png" width="120"> |
| 7′ cap | [`fgtube_7ft_cap.stl`](/static/woodworking-3d/fgtube_7ft_cap.stl) | **1** | <img src="/static/woodworking-3d/previews/fgtube_7ft_cap.png" width="120"> |
| 7′ cup (plug) | [`fgtube_7ft_cup.stl`](/static/woodworking-3d/fgtube_7ft_cup.stl) | **1** | <img src="/static/woodworking-3d/previews/fgtube_7ft_cup.png" width="120"> |

Generated by [`generate_fiberglass_tube_stls.py`](/static/woodworking-3d/generate_fiberglass_tube_stls.py) (`pip install manifold3d trimesh numpy matplotlib`). It imports the drawing script, so it needs the repo layout. It checks that the cap's thread clears the collar's when seated and one pitch up, and that it **would** clash half a pitch out, so the check isn't blind. It also checks the rod bundle passes the mouth and that every part is watertight.

**Print settings.**

- **Material:** ASA if you have an enclosure; otherwise PETG. Not PLA.
- **Layers and walls:** 0.2 mm layers, 4 or more perimeters, 40% infill, no supports.
- **Orientation:** collar flange down, cap with its closed top down, cup floor down. The collar's ledge bridges about 3 mm, which prints fine.
- **Coupon first.** The pair is a short ring at a small diameter with the same thread profile. If the cap won't turn, raise `T_CLR` (0.25 mm) by 0.1 mm; if it rattles, lower it by 0.05 mm. Re-run both scripts after any change.
- **Tube measured?** After you make the real tube, measure its outside with calipers at several points. If it isn't within about 0.1 mm of the table, set `tube_od_mm` for that tube in the drawing script and re-run before printing the collars and cups.

## Finishing and color

Cured epoxy is non-porous, so you **can't dye the finished tube** the way you would wood or fabric. The color has to go **in** or **on**.

- **In the resin (most durable):** tint the epoxy before it meets the cloth, with a **transparent epoxy dye** (a stained-glass look; the glass turns clear when wet out, so the mandrel's finish and the layers show through) or an **opaque pigment paste** (a solid color). Put the tint in the **outer one or two plies** and use plain resin underneath.
- **Dyed or colored cloth:** some glass cloth is sold pre-colored. Fabric dye does not take on glass.
- **On top, after trimming:** sand the cured tube with 220-grit, then apply a tinted epoxy coat or a two-part polyurethane paint.
- **Clear coat either way:** plain epoxy yellows in sunlight, so finish with a **UV-resistant clear coat**.
- **The printed ends:** don't dye. Sand lightly, prime and paint, or print in the color you want. ASA sands and paints well.

All finishing advice here is general knowledge, not from the sources; test any tint on a scrap ply first.

## Check against a real rod

- [ ] Measure the **longest section** in its sock, including the tie flap. It must be at most **30″** for the 9′ tube (clear 31.5″) and fit the **45″** clear length for the cane rod.
- [ ] Measure the **bundle**, and check that it passes the mouth (2.09″ or 1.84″), not just the bore.
- [ ] Measure the **reel seat and grip** of the cane rod; a large cigar or fat grip may be the limit, not the sections.
- [ ] Does the reel travel separately? These tubes are rod-only.
- [ ] After the first layup, measure the **real wall and outside diameter** before printing the collars and cups.
- [ ] With the cap on, check there is a gap above the felt, so the cap seats on the flange before the felt crushes.

## Build order

1. **Buy the mandrels and measure them.** Check the real outside diameter.
2. **Print the test coupon** and tune the clearance.
3. **Mock up** a rod through a cardboard tube of the same bore.
4. **Prepare the mandrel** (wax, release) and test the release on a short offcut.
5. **Lay up** the 9′ tube: bias plies, shrink tape, a steady 20 °C to 25 °C, 24 hours.
6. **Remove the mandrel, trim** to 795 mm, sand the end faces.
7. **Optional post-cure** of the bare tube.
8. **Measure** the tube's outside diameter. Update `tube_od_mm`, re-run both scripts, and print the collar, cap and cup.
9. **Sand, bond** the collar and cup, then wait for the cure. Fill the vent.
10. **Finish:** felt on the cap and floor, paint or UV clear coat.
11. **Repeat** for the 7′ cane tube. It is the harder pull (1.2 m of mandrel), so the first tube is also the practice run.

## Open questions

- **Wall thickness:** 4 plies at 0.25 mm is an estimate. The real tube sets the collar's bore.
- **Mandrel stock:** the 2¼″ and 2″ outside diameters are my recollection of common aluminum tube sizes; check the supplier's real dimension and tolerance.
- **Mandrel release:** no hobbyist source gave a tested release system for a metal mandrel at this size. Test on an offcut.
- **Thread clearance:** 0.25 mm is a starting value for an FDM printer, to be tuned on the coupon.
- **Epoxy softening point:** the 50 °C to 60 °C figure is a rule of thumb for room-temperature-cure laminating epoxy. Check the datasheet of the epoxy you buy.
- **Cane bundle:** 1.64″ is an estimate from the wooden tube page; measure the real rod.
- **Hot cars:** an ASA cap on a glass tube should survive a parked car. A PETG cap may soften; test with a coupon in a hot car or an oven set to 60 °C.

## Sources

- Tube layup guide (MIT rocketry team wiki), straight mandrels are hard to remove: [wikis.mit.edu/confluence/x/IEn_Bg](https://wikis.mit.edu/confluence/x/IEn_Bg) ([archive](https://web.archive.org/web/2024/https://wikis.mit.edu/confluence/x/IEn_Bg))
- Rocketry Forum, fiberglass tubes without a vacuum bag (release agents, working time): [rocketryforum.com thread](https://www.rocketryforum.com/threads/making-fiberglass-tubes-as-good-as-vac-bag-without-the-vac-bag.127149/latest) ([archive](https://web.archive.org/web/2024/https://www.rocketryforum.com/threads/making-fiberglass-tubes-as-good-as-vac-bag-without-the-vac-bag.127149/latest))
- Rocketry Forum, shrink tape deforming a layup and freezing a mandrel: [rocketryforum.com post](https://www.rocketryforum.com/goto/post?id=563635) ([archive](https://web.archive.org/web/2024/https://www.rocketryforum.com/goto/post?id=563635))
- R&G PTFE-coated shrink tape: [shop1.r-g.de](https://shop1.r-g.de/en/art/390450-D) ([archive](https://web.archive.org/web/2024/https://shop1.r-g.de/en/art/390450-D))
- Easy Composites, roll-wrapped tubes: [easycomposites.co.uk](https://www.easycomposites.co.uk/learning/how-to-make-a-roll-wrapped-carbon-fibre-tube) ([archive](https://web.archive.org/web/2024/https://www.easycomposites.co.uk/learning/how-to-make-a-roll-wrapped-carbon-fibre-tube))
- PETG glass transition: [3dsourced.com](https://www.3dsourced.com/guides/petg-glass-transition-temperature/) ([archive](https://web.archive.org/web/2024/https://www.3dsourced.com/guides/petg-glass-transition-temperature/))
- ASA glass transition: [wevolver.com](https://www.wevolver.com/article/asa-glass-transition-temperature) ([archive](https://web.archive.org/web/2024/https://www.wevolver.com/article/asa-glass-transition-temperature))
- Polymaker, PET-CF annealing: [wiki.polymaker.com](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/fiberon-tm/fiberon-tm-pet-cf17) ([archive](https://web.archive.org/web/2024/https://wiki.polymaker.com/polymaker-products/polymaker-filaments/fiberon-tm/fiberon-tm-pet-cf17))
- Permabond, bonding 3D-printed parts (nylon): [permabond.com](https://permabond.com/how-to-bond-3d-printed-parts/) ([archive](https://web.archive.org/web/2024/https://permabond.com/how-to-bond-3d-printed-parts/))
- Epoxy and cyanoacrylate on printed nylon-12 carbon fiber, International Journal of Adhesion and Adhesives, 2020: [paper PDF](https://dataset-dl.liris.cnrs.fr/db_amethyst/PDFs/10.1016/j.ijadhadh.2020.102602.pdf) ([archive](https://web.archive.org/web/2024/https://dataset-dl.liris.cnrs.fr/db_amethyst/PDFs/10.1016/j.ijadhadh.2020.102602.pdf))
- Sovol, FDM threads and screws: [sovol3d.com](https://www.sovol3d.com/blogs/news/3d-printing-threads-and-screws-how-to-design-reliable-fdm-fasteners) ([archive](https://web.archive.org/web/2024/https://www.sovol3d.com/blogs/news/3d-printing-threads-and-screws-how-to-design-reliable-fdm-fasteners))
- OpenAT design guide, threads: [makersmakingchange.github.io](https://makersmakingchange.github.io/OpenAT_Design_Guide/Design_Elements_For_3D_Printed_Parts/Threads.html) ([archive](https://web.archive.org/web/2024/https://makersmakingchange.github.io/OpenAT_Design_Guide/Design_Elements_For_3D_Printed_Parts/Threads.html))

Search results were read as snippets, not as full pages, in December 2026.

## Build log

Notes from the build: dates, what changed, what to do differently next time.

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, chosen, derived, est.]
  generators:
    - tools/woodworking/fiberglass_tube_drawings.py
    - public/static/woodworking-3d/generate_fiberglass_tube_stls.py
  notes: |
    **(stated)** = from a linked source (snippets). **(chosen)** = a size I picked. **(derived)** = worked out by fiberglass_tube_drawings.py from the chosen constants. **(est.)** = needs a real measurement or a test: ply thickness, epoxy ratio, Tg of the laminate, mandrel stock sizes, the cane bundle. "General knowledge" = unsourced and unverified.
-->
