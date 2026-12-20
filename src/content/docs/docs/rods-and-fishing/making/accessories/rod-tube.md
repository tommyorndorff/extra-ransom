---
title: Coopered Fly-Rod Tube
---

A **proposed** build: a wooden fly-rod tube made like the [staved niche arch](/docs/woodworking/household/niche-arch/), with **eight tapered cherry staves** glued edge to edge into an octagonal tube. Inside, the smallest clear round is **2.2″** (your spec: **2.2″ inside diameter**) for **31″** of length, which takes a **9′ 4-piece rod in its sock**. The lid is held on by **two pairs of ⅜″ × ⅛″ N42 magnets**, and a leather tether keeps it with the tube. The staves are ripped on the table saw with the blade tilted **22.5°**, taped on the outside, glued, rolled up like a cigar, and clamped with hose clamps over printed saddles.

## Drawings

Click any drawing to open it full size.

**End view**

[![End view: eight staves forming an octagonal bore with a 2.2-inch inscribed clear circle, the 2.825-inch body, the 3.45-inch welt around the end, and two magnet pockets on the glue line](/static/woodworking/rod-tube-end-id22.svg)](/static/woodworking/rod-tube-end-id22.svg)

**Stave section**

[![Stave section: a trapezoid with a 0.911-inch inside face, a 1.170-inch outside face, 5/16-inch wall and 22.5° edges, with the as-cut 0.35-inch leaf outlined](/static/woodworking/rod-tube-stave-id22.svg)](/static/woodworking/rod-tube-stave-id22.svg)

**Side elevation, lid closed**

[![Side elevation: base plug, felt, 31 inches of clear space, lid spigot, the welts at each end and the lid, with magnets at the lid joint](/static/woodworking/rod-tube-side-id22.svg)](/static/woodworking/rod-tube-side-id22.svg)

**Lid section**

[![Lid section: a 3.45-inch octagonal disc with a 2.17-inch spigot, two magnet pockets and a lead-in chamfer](/static/woodworking/rod-tube-lid-id22.svg)](/static/woodworking/rod-tube-lid-id22.svg)

The drawings come from `tools/woodworking/rod_tube_drawings.py`, and the numbers on this page from `tools/woodworking/rod_tube_calc.py` (needs `numpy` for `rod_tube_magnets.py`; add `--json` to dump the parameters). Edit the constants in both and re-run.

## Design in one paragraph

A regular octagon with a **2.200″** inscribed circle (flat to flat) and a **5/16″** wall. Each stave covers 45°, so each long edge is bevelled at **180° ÷ 8 = 22.5°** off the face normal. That is the blade tilt, read from vertical. The inside face of each stave is **0.911″** wide and the outside face **1.170″**. Outside, the body measures **2.825″** across the flats and **3.06″** across the corners. A short octagonal **welt** (band) of the same staves is glued around each end, so the end face is thick enough to hold ⅜″ magnets. The lid is a cherry disc with an octagonal spigot that locates it in the bore. The base is a glued-in octagonal plug. Everything stays **octagonal**. There is no lathe in the shop, and an octagon can be cut from square stock with two 45° rips, so the plugs, lid and saddles all follow the same 45° geometry. Grain runs along the tube on every part except the lid disc.

## Target interior: what it has to hold

| Item | Value |
|---|---|
| Commercial tubes for 9′ 4-piece rods | about **2″** diameter, **30″ to 31″** long (stated: Sage, Feather Craft, The Fly Shop, REC, Redington; see *Sources*) |
| Commercial tubes for 2-piece rods | **1⅝″** (Feather Craft) to 2″ (REC, "for multi-piece rods and heavier rods with oversize guides") (stated) |
| Larger soft and PVC tubes | **2½″** (Sage Ballistic in one listing, White River PVC tube 30½″ × 2½″) (stated). Some listings say 2″ for the same Sage tube, so those figures are probably outside sizes |
| Longest section of a 9′ 4-piece | about **28″ to 30″** (stated, brief); a Cordura 9′ 4-piece case gives **29″** of inside length (stated) |
| Sock'd bundle at the grip | grip or reel-seat hood **1.20″** + the sock, beside one other section **0.45″** + sock (est.) → it needs a **1.77″** clear round (derived) |
| **Chosen inscribed ID** | **2.200″** flat to flat (stated: you asked for 2.2″ inside). That leaves **0.214″ a side** over the 1.77″ bundle, and the corners add another **0.091″ a side** (2.381″ across corners) (derived) |
| **Chosen clear length** | **31″**, felt to felt (chosen). That takes a 30″ section with the sock's tie flap folded over |

**Why 2.2″.** It is the inside diameter you asked for, a little over a tenth of an inch bigger than the commercial "2″" 4-piece tubes (whose listings don't say whether 2″ is inside or outside) and smaller than the 2½″ soft and PVC tubes. It gives a sock'd bundle **0.21″ a side** of room, so the rod slides in without pushing a sock's bunching. The octagon has **5.5% more area** than its inscribed circle, and a soft sock settles into the corners. The cost is a bigger tube: **2.825″** across the flats and about **2⅛ lb**, against 2⅝″ and 1.9 lb at a 2″ bore.

**What it fits.** It fits **4-piece rods from 7′6″ to about 9′6″** whose longest section is no more than **30″** in its sock. A **2-piece rod** does not fit; it needs the long version below. Most 3-piece 7′6″ rods have sections of about 31″, which is too long, so measure them.

**Long version for 2-piece rods up to 8′6″.** Keep the **same 2.2″ ID**, so the fence setting, saddles, gauges and lid design all carry over, and set `CLEAR = 53` for sections of about 51″ to 52″. The body becomes **54⅝″** long and the staves **56⅛″**, which needs infeed and outfeed support on the saw and a slower glue (see *Glue-up*). A split-cane 2-piece with two tips needs only about 1.64″ (est.), so the 2.2″ ID has plenty of room for it.

## Choosing the stave count

The table assumes ID = 2.200″ and T = 5/16″ (derived).

| Staves N | Blade tilt (180/N) | Inside face | Outside face | Glue face (bevel) | ID across corners | Corner gain per side | OD across flats | OD across corners | Area over the 2″ circle | Wall at a joint if the outside were turned round | Test-ring gap per 0.1° tilt error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 30.0° | 1.270″ | 1.631″ | 0.361″ | 2.540″ | 0.170″ | 2.825″ | 3.262″ | +10.3% | 0.142″ | 0.007″ |
| **8** | **22.5°** | **0.911″** | **1.170″** | **0.338″** | **2.381″** | **0.091″** | **2.825″** | **3.058″** | **+5.5%** | **0.222″** | **0.009″** |
| 10 | 18.0° | 0.715″ | 0.918″ | 0.329″ | 2.313″ | 0.057″ | 2.825″ | 2.970″ | +3.4% | 0.256″ | 0.011″ |
| 12 | 15.0° | 0.589″ | 0.757″ | 0.324″ | 2.278″ | 0.039″ | 2.825″ | 2.925″ | +2.3% | 0.274″ | 0.013″ |

Across the flats the OD is always ID + 2T, whatever N is. Only the corners change.

**Why eight (chosen).**

- **Easy angles.** 22.5° is half of 45°, so it is easy to set and check with a digital angle gauge. The octagon also sits on two faces in a plain **90° V-block**, which holds it straight for clamping, planing and drilling.
- **Plugs from square stock.** A square stick with its four corners ripped off at 45° is an octagon, so the plugs and lid parts need no lathe.
- **Easy staves.** Staves about 1.1″ wide are easy to rip, tape and plane, and there are only 16 bevels to fit.
- **Round enough.** The corners stand only 0.09″ a side beyond the 2.2″ circle, so the sock barely notices them.

**Rejected:**

- **6 staves.** The hexagon echoes a cane rod's section, but it is bulky (3.26″ across the corners). The corners waste 0.17″ a side, and the joints would be very thin if the outside were ever rounded.
- **10 staves.** A good alternative if you want it rounder, but it means 20 bevels and staves only 0.72″ wide inside.
- **12 staves.** The roundest. Its 0.757″ outer face fits inside the thickness of ¾″ stock, so the staves can be **ripped off the edge of a ¾″ board with no resawing**, which also gives quartersawn faces. But there are 24 bevels, and the tilt error accumulates 50% faster than with 8 (the last column). The 0.59″ inside faces are fiddly to tape and clean. It is the fallback if resawing goes badly.

**Wall: 5/16″ (chosen).**

- **¼″** leaves only a 0.27″ glue face and a thin, dent-prone flat once the outside is planed.
- **⅜″** adds about half a pound and makes the tube 2⅞″ across the flats.
- **5/16″** gives a 0.338″ glue face along 34″. A cherry tube weighs about **2.1 lb** with its welts, lid and plug (white oak about 2.8 lb, hard maple about 2.6 lb) (derived; densities est.).

**Leave the outside octagonal.** Rounding it to a 2.825″ cylinder would leave 0.22″ at each joint, which is workable. But it needs a lathe or a long session of hand planing (16 sides, then 32, then sand). The octagon also suits a rod maker's shop. Ease the outside corners 1/32″ to 1/16″.

## The numbers (N = 8, ID 2.2″, wall 5/16″)

| Item | Value |
|---|---|
| Staves | **8**, each covering 45° (chosen); cut **10** plus **3 test strips** |
| Blade tilt | **22.5°** off vertical, set with a digital angle gauge (derived) |
| Inside face width | **0.911″**. This sets the ID, so measure it (derived) |
| Outside face width | **1.170″** finished; **1.201″** as cut from a 0.35″ leaf (derived) |
| Glue (bevel) face | 0.338″ finished, 0.379″ as cut (derived) |
| Inscribed / circumscribed ID | **2.200″ / 2.381″** (derived) |
| Body outside | **2.825″** across the flats, **3.06″** across the corners (derived) |
| Welt (band) outside | **3.45″** across the flats, **3.73″** across the corners. Welt staves are 1.170″ inside and 1.429″ outside (derived) |
| Body length | **32⅝″** = 31 clear + 2 × 1/16 felt + ¾ plug + ¾ spigot (derived) |
| Stave blank length | **34⅛″**; cut it **34¼″** and trim ¾″ off each end after glue-up (derived) |
| Closed length | **33⅜″** with the ¾″ lid disc (derived). Commercial 9′ 4-piece tubes are 30″ to 31″, so this one is longer to take a 30″ section. Shorten `CLEAR` once you have measured your rod |
| Lid spigot | octagon **2.170″** across the flats (1/64″ clearance a side) × ¾″ deep, with a 1/16″ lead-in chamfer (derived) |
| Base plug | octagon **2.200″** across the flats × ¾″, a glue fit (derived) |
| Outside perimeter (for leather loops) | **9.36″** on the body (derived) |

**Thickness does not change the ID.** The inside face width and the tilt set the bore. Any difference in leaf thickness only changes the outside, and the outside is planed after glue-up anyway. So you can rip from leaves that are a little thick (0.35″) and plane the outside down to 5/16″.

## Stock

Cherry is the recommendation: it is light, planes cleanly and darkens well. White oak is heavier and has open pores on the inside, which catch glue. Hard maple is fine but plain. A maple welt on a cherry body makes a nice contrast, and the two move about the same.

- **Staves:** three boards of **4/4 cherry, surfaced to ¾″, 5½″ wide × 36″ long**. Resaw each on the band saw into **two leaves of about 0.35″**, which uses about a 0.05″ kerf (est.). Keep the **factory-planed face of each leaf as the inside face** of the staves; you can't plane the inside after glue-up. The rough band-saw face goes outside and is planed after glue-up. Each leaf gives **three** blanks 1.26″ wide, so five leaves make 15, enough for 10 staves and 3 test strips (derived). Resaw against a tall fence with a ½″ resaw blade. A 5½″ board is within a 14″ saw's resaw height.
- **Welts, lid and plug:** one more 4/4 × 5½″ × 16″ piece.
  - Resaw 12″ of it for the welt strips.
  - Use the rest at ¾″ for the lid disc and the lid spigot.
  - Glue a 6″ stick of three layers (¾ + ¾ + ¾) and rip it to **2.2″ square** for the base plug.
- **Total:** about **4.7 bd ft net**, so **buy about 6 to 7 bd ft** (derived estimate).
- **No resaw?** Buy cherry surfaced to ⅜″ and keep T = 0.35 to ⅜″, or go to 12 staves ripped off the edge of ¾″ stock (see above).

## Cut list

Finished sizes.

| Part | Qty | Size | Notes |
|---|---|---|---|
| Staves | 10 (use 8) + 3 test | 0.35″ leaf × 0.911″ inside / 1.201″ outside × **34¼″** | Both long edges bevelled 22.5°. Outside planed to 5/16″ after glue-up |
| Welt staves | 20 (use 16) | 5/16″ × 1.170″ inside / 1.429″ outside × **⅞″** | Grain along the tube. Rip two 12″ strips, bevel them, then crosscut 12 pieces from each. Sand flush to ¾″ after glue-up |
| Lid disc | 1 (+1 spare) | ¾″ × **3.45″ octagon** | Face grain. Cut a 3.45″ square and take the four corners off at 45° (1.429″ flats) |
| Lid spigot | 1 (+1 spare) | ¾″ × **2.170″ octagon** | Face grain, glued to the disc with the grain parallel (long grain to long grain) |
| Base plug | 1 (+1 spare) | **2.200″ octagon** × ¾″ | **Axial grain**, cut from the 2¼″ laminated stick, so all 8 faces are long grain to long grain with the tube |

**Hardware and consumables:**

| Item | Qty | Notes |
|---|---|---|
| Neodymium discs, **⅜″ × ⅛″, N42**, axially magnetized, nickel plated | 4 (+2 spare) | e.g. K&J D62 (stated: 3/8″ × 1/8″ N42) |
| Epoxy, 5 to 30 minute | small | For the magnets |
| Titebond III or Titebond Extend | 1 bottle | Stave glue-up. A slow-set epoxy is the fallback for the 56″ version |
| Painter's tape | 1 roll, 1″ | FrogTape or similar, outside and inside (see *Glue-up*) |
| Hose clamps | 7 | Size them to close over the saddles' round outside (about 3.5″); check the range on the package |
| Adhesive felt | scrap | 1/16″, for the plug and spigot faces; cork or felt dots for the base |
| Leather | strap + 2 loops + 8″ lace | Sling and tether (see *Carrying*) |
| ¾″ hardwood dowel, 36″ | 1 | Handle for the swab and sanding stick |

## Ripping the staves

**The blade tilt.** Each of the eight staves covers 360 ÷ 8 = 45°. Each long edge takes half of that, **22.5° from the face normal**, which is the blade tilt from vertical (derived; the same rule gives 30°, 18° and 15° for 6, 10 and 12 staves). Set it with a digital angle gauge zeroed on the table, not with the saw's scale.

**Setup.**

- Rip fence on the right; the blade tilts left, away from the fence.
- The stave rides between the fence and the blade with its **inside (factory) face down**. With a left tilt, the strip on the fence side comes out **wider on top**, so the outside face is up.
- Use a sharp 24T to 40T rip blade, with the riving knife on. Use the guard if it clears the sub-fence; otherwise use a push shoe that rides on top of the strip.
- A featherboard goes ahead of the blade. Stand out of line with the blade.

**Steps.**

1. **Rip square blanks** 1.26″ wide from each leaf, factory face marked IN.
2. **First bevel:** with the blade at 22.5°, put the square edge on the plain fence, IN face down. Set the fence to about **1.23″** to the blade at the table, so the cut just bevels the left edge full length. Run every blank, plus the three test strips.
3. **Fit a bevel sub-fence:** rip a 22.5° bevel along a 3″ × 36″ hardwood strip and screw it to the rip fence, so its face leans the same way as the blade. The stave's first bevel then lies flat against it, supported along its full width rather than on one corner.
4. **Second bevel:** turn each blank **end for end, IN face still down**, so the first bevel sits against the sub-fence. Set the distance from the **sub-fence toe to the blade at the table to 0.911″**. That is the inside face width. Without a sub-fence it is **1.056″** from a plain fence to the blade, with the bevel's top corner on the fence, but that number moves with leaf thickness (derived).
5. **Check the three test strips:** they must be trapezoids (wider on top). Measure the inside face with calipers: **0.911″ ± 0.003″**. Each 0.001″ of error changes the ID by about 0.0026″ (8/π).
6. **Test ring:** crosscut eight **2″ pieces** from the test strips. Lay them outside face up, tape every joint, flip the strip over, and roll it into a ring without glue. If the last joint shows a **gap at the outside**, the tilt is **too shallow**. If it shows a **gap at the inside** (the inside corners touch first), the tilt is **too steep**. Correct the tilt by **gap ÷ (16 × T)** radians: a 0.009″ gap is about 0.1° (derived). Re-cut, and repeat until the ring closes with no light at either face.
7. **Run the real staves** without touching the fence. Crosscut them to 34¼″.
8. **Welt staves:** rip two 12″ strips at the same 22.5° tilt. Set the sub-fence toe to blade at **1.170″** (the welt's inside face equals the body's outside face). Crosscut ⅞″ pieces on a sled, using a stop and a hold-down; never hold a ⅞″ piece by hand.

Clean any saw marks off the bevels with a block plane or a 22.5° shooting board. **Tight joints matter more than anything else.**

## Glue-up: tape, glue and roll

Do a **full dry run** first, with the tape, saddles, clamps and cradle staged.

1. **Order and mark** the eight staves outside face up, with matching grain and pencil triangles.
2. **Inside tape (squeeze-out catcher):** turn the staves IN face up. Put 1″ painter's tape down each inside face and **trim it flush with both inside corners** using a knife against a straightedge, while the stave is flat. Leave a **2″ tab** hanging past one end of every stave. Keep the tape off the bevels.
3. **Outside tape (the hinge):** turn them outside face up, edges tight. Run tape along every joint, plus cross strips every 4″, and burnish it. Leave the last joint (stave 8 to stave 1) taped on one side only, ready to close.
4. **Glue:** flip the assembly so the bevels open up as V-grooves. Run a thin bead into each V and brush it out over both faces. Keep glue off the **inner ⅓** of each bevel (the edge at the inside face), so less squeezes out inside. Glue the two free edges too.
5. **Roll it up** like a cigar and tape the closing joint. Set it in the **90° V-cradle** so it sits on two faces.
6. **Check the ends:** put the **2.2″ end gauges** (printed, see below) into both ends. They hold the octagon regular while you clamp, and they sit in the trim allowance.
7. **Clamp:** put the printed **saddles** on about 5″ apart (7 of them), with a hose clamp over each. Tighten from the middle out until a thin bead shows along every joint. Sight down a face for twist; a twisted tube will rock in the V-cradle.
8. **Clean the inside**, in this order:
   - **About 20 to 40 minutes in**, when the beads are rubbery: pull the end gauges, then pull each inside tape strip out by its tab, **slowly and along the tube**. Most of the bead comes away on the tape edges.
   - **Swab:** push the **octagonal swab** through from both ends. It is printed, about 2.10″ across the flats, wrapped in one layer of damp cotton, on the 36″ dowel. Then push a dry rag through.
   - **Look:** shine a flashlight down the bore; any bead shows as a shiny line in a corner.
9. Leave it clamped 1 to 2 hours, then cure it **overnight** before trimming.

**After curing:** scrape any remaining glue line with a card scraper ground to a 135° point on the end of a stick. Sand the inside **along the grain** with 180, then 220, on the octagonal sanding stick (the swab body with flat-backed paper).

**Rejected:**

- **A tight internal mandrel.** It keeps the tube true but blocks any inside cleanup.
- **Relief chamfers on the inside corners.** They make a groove that traps glue rather than one you can clean.

## Trim, plane and welts

1. **Trim to 32⅝″** on a crosscut sled, ¾″ off each end. A ¾″ sled base leaves less than 2⅞″ of cut depth on a 10″ saw, so cut halfway, **roll the tube 180° onto the opposite flat**, and finish the cut. Opposite faces are parallel, so the two cuts meet.
2. **Plane the outside** in the V-cradle with a smoothing or block plane, along the grain, down to **2.825″ across opposite flats**. Check all four pairs with calipers. Ease the outside corners 1/32″ to 1/16″.
3. **Welts:**
   - Tape and roll eight welt staves around each end of the body, with glue on their bevels and inside faces. Let them stand about 1/16″ proud of the end.
   - Clamp with one hose clamp over a saddle.
   - After the glue cures, sand the end flush and square on sandpaper stuck to a flat plate, and plane the welt faces to **3.45″ across the flats** (they start from the same 0.35″ leaves).
   - The welt joints fall on the body's corners. They have to, because face sits on face.
4. **Ease the mouth:** put a 1/16″ chamfer on the inside edge of the mouth, so the guides and the sock do not catch going in.

## Lid, base and magnets

**Lid.**

- **Assembly:** the 3.45″ octagonal disc (¾″ face-grain cherry) is glued face to face to the 2.170″ octagonal spigot (¾″, grain parallel).
- **Fit:** the spigot only **locates** the lid, and the magnets hold it. Its 1/64″ clearance a side covers seasonal swelling, so it should never stick. Cut a 1/16″ lead-in chamfer on the spigot and stick 1/16″ felt on its face.
- **Grip:** chamfer the lid's lower edge and the welt's top edge 1/16″ each, to make a fingernail groove at the seam.
- **Tether hole:** 1/8″, through one corner of the disc, 3/16″ in from both corner faces.

**Base.** Glue the axial-grain 2.2″ octagonal plug flush into the bottom with Titebond. Every face is long grain to long grain with the tube, with the grain parallel, which is the strongest and most movement-friendly joint available here. The bottom then shows three rings of end grain: plug, tube and welt. Add felt inside the plug face and three cork or felt dots under it. The base has no magnets; it never comes off.

**Magnets (chosen):** **four ⅜″ × ⅛″ N42 discs**, axially magnetized: **two in the tube end and two in the lid**, at **opposite faces (180° apart)**.

- **Position:** each pocket is centred on the **tube/welt glue line**, **1.4125″** from the axis, at the middle of a face, not at a corner. That leaves **⅛″ of wood inside and outside** the pocket (derived).
- **Pockets:** ⅜″ brad-point, **0.135″ deep**, so each magnet sits **0.010″ below its surface**. That gives a **0.020″ face-to-face gap** and protects the plating from chipping (chosen).
- **Polarity, alternating:** the tube shows N at face 1 and S at face 5. The lid is the mirror. So the lid **seats in one orientation only**, which keeps the grain matched, and turned 180° it **pushes itself off**, which tells you to turn it. Rotated 45° or 90°, the magnets do not line up and it barely holds. Put a pencil witness mark on the disc and the welt.
- **Marking polarity:** stack all six magnets in a column and dot each top face. A dot face attracts a plain face. Tube face 1 goes **dot up**, tube face 5 **plain up**. Before mixing the epoxy, set each lid magnet onto its tube magnet (it snaps on), then lift it off and press it into the lid pocket with the **face that touched the tube magnet facing out**.
- **Fixing:** set them with a thin film of epoxy and let it cure with the lid off.

**Pull force.**

| Pair (⅜″ × ⅛″ N42) at a face gap of | 0″ | 0.010″ | **0.020″** | 0.030″ | 0.050″ | 0.100″ |
|---|---|---|---|---|---|---|
| Pull per pair, ideal model | 5.1 lb | 4.1 lb | **3.4 lb** | 3.0 lb | 2.3 lb | 1.4 lb |

The model is two coaxial disc magnets with Br = 1.29 T, in a surface-charge model (derived, in `magnets.py`). Real magnets usually come in below an ideal model, so plan on about **75% of it** (est.). For **two pairs at 0.020″** that is **6.9 lb ideal, about 5 lb expected**.

**Is that enough, and easy enough?**

- **What it has to hold:** with the tube upside down, the rod and sock (about 4 to 6 oz) and the lid (about 2 oz) hang on the magnets (est.). Bumps when carrying can multiply that several times. About 5 lb gives roughly **2× margin over a 4 g jolt**.
- **Pulling it off:** 5 lb is a firm but easy straight pull on a ¾″ lid edge. The spigot stops the lid tilting off, so the pull is always straight.
- **Shear:** the spigot also takes all the sideways loads, so knocks from the side do not unseat the lid.
- **Alternatives** (ideal model at 0.020″):
  - Too stiff: swap the lid pair for ⅜″ × 1/16″ discs (two pairs 3.4 lb ideal, about 2.5 lb expected).
  - Too weak: four 1/4″ × 1/8″ pairs (7.4 lb ideal, about 5.5 lb) spread the hold more evenly but lose the one-way keying.
  - Four ⅜″ × ⅛″ pairs (13.8 lb ideal) would be too strong.
- **Test before you glue:** **buy six and test them first.** Hang the lid by a luggage scale with the magnets taped in place.

**Are magnets alone enough for carrying? No, not on their own (chosen).** For a shelf, a truck seat or a rod rack, they are fine. A dropped tube that lands on its lid, or a bag that shoves the lid off, can open it, and then the lid gets lost. So:

1. **Tether, always:** an 8″ leather lace or 2 mm cord through the lid's corner hole, tied to the top sling loop. The lid can open but cannot be lost.
2. **Keeper for travel:** a leather tab with a snap, sewn to the top sling loop, that folds over the lid. Use it whenever the tube goes in a duffel or overhead bin.

## Carrying

- **Sling:** two **leather loops** fit snug around the body (9.36″ perimeter plus the overlap), one just **below the top welt** and one **just above the bottom welt**. The welts stop them sliding off the ends, and no holes go in the tube.
- **Strap:** a 1″ strap between the loops.
- **Tether:** the lid tether ties to the top loop.

Rejected: screw eyes into the 5/16″ wall (too little wood) and printed strap collars (they work, but leather looks better here).

## 3D-printed parts

These are the printed parts that genuinely help. The tube, welts, lid and base stay wood. A plain cut wooden plug beats a printed one for the lid and base: it matches the tube, and with axial grain it moves with the tube.

| Part | Qty | Key dimensions | Material | Why |
|---|---|---|---|---|
| **Hose-clamp saddle** | 7 (+1 for the welts) | Split ring. Bore is an octagon 2.835″ across the flats (planed body plus 0.01″); a second version for the welts at 3.46″. Outside round about 3.5″ (4.1″ for the welts) with a small lip each side, ¾″ wide, printed as two halves | **PETG** (PLA creeps under clamp pressure) | A round band on an octagon bears only on the corners and bruises them. The saddle spreads the load onto the faces |
| **V-cradle blocks** | 4 | 90° V, 3″ long, 4″ wide, with a ⅛″ relief at the bottom of the V | PLA or PETG, or plywood | Holds the octagon on two faces for glue-up, planing, trimming and drilling |
| **End gauges** | 2 | Octagon **2.185″** across the flats (the bore less 0.2 mm a side) × ⅝″ (allow for your printer: print one, measure, adjust), with a pull tab and a 1¼″ hole | PLA | Keeps the ends regular during clamping; doubles as a go-gauge for the bore |
| **Outside gauge** | 1 | Octagonal ring, **2.835″** across the flats, ½″ long, slit so it can flex | PLA | Checks the outside planing |
| **Swab / sanding stick** | 1 | Octagon **2.10″** across the flats × 1½″, ¾″ bore for the dowel, a slot to tuck the rag | PETG | Cleans glue from the inside while it is soft, then sands along the grain |
| **Magnet drill guide** | 1 | Octagon plate **3.45″** across the flats × **1.0″** thick. Side A has a male plug 2.18″ × ¾″ for the tube bore; side B has a socket 2.19″ × 0.80″ deep for the lid spigot. Two 0.385″ guide holes at **1.4125″** radius at opposite face centres | **PETG**, 100% infill around the holes | Puts the four pockets in exactly matching places on the tube end and the lid. Set a stop collar on the bit to the plate thickness + 0.135″ |
| **Stave-angle gauge** | 1 | A 135° inside-angle gauge (two adjacent faces) and a 22.5° bevel gauge | PLA | A quick check of the test ring and finished bore. The digital angle gauge stays the reference for the blade |
| **Short-rod spacer** | as needed | Octagonal ring 2.15″ across the flats, ½″ long, felted | PETG | Takes up length for shorter rods. Optional; a wine cork does the same |

**STL files** (print orientation, validated watertight; generated by [`generate_rod_tube_stls.py`](/static/woodworking-3d/generate_rod_tube_stls.py), which follows the tube's constants: edit `ID_IN` and re-run, `pip install manifold3d trimesh numpy matplotlib`):

| Part | File | Print | Preview |
|---|---|---|---|
| Hose-clamp saddle half, body | [`rod_tube_saddle_body.stl`](/static/woodworking-3d/rod_tube_saddle_body.stl) | **14** halves (7 saddles) | <img src="/static/woodworking-3d/previews/rod_tube_saddle_body.png" width="120"> |
| Hose-clamp saddle half, welt | [`rod_tube_saddle_welt.stl`](/static/woodworking-3d/rod_tube_saddle_welt.stl) | **2** halves (1 saddle) | <img src="/static/woodworking-3d/previews/rod_tube_saddle_welt.png" width="120"> |
| 90° V-cradle block | [`rod_tube_v_cradle.stl`](/static/woodworking-3d/rod_tube_v_cradle.stl) | **4** | <img src="/static/woodworking-3d/previews/rod_tube_v_cradle.png" width="120"> |
| End gauge (2.2″ go-gauge) | [`rod_tube_end_gauge.stl`](/static/woodworking-3d/rod_tube_end_gauge.stl) | **2** | <img src="/static/woodworking-3d/previews/rod_tube_end_gauge.png" width="120"> |
| Outside gauge (slit ring) | [`rod_tube_outside_gauge.stl`](/static/woodworking-3d/rod_tube_outside_gauge.stl) | **1** | <img src="/static/woodworking-3d/previews/rod_tube_outside_gauge.png" width="120"> |
| Swab / sanding stick | [`rod_tube_swab.stl`](/static/woodworking-3d/rod_tube_swab.stl) | **1** | <img src="/static/woodworking-3d/previews/rod_tube_swab.png" width="120"> |
| Magnet drill guide | [`rod_tube_drill_guide.stl`](/static/woodworking-3d/rod_tube_drill_guide.stl) | **1**, 100% infill around the holes | <img src="/static/woodworking-3d/previews/rod_tube_drill_guide.png" width="120"> |
| Angle gauges (135° corner + 22.5° wedge) | [`rod_tube_angle_gauges.stl`](/static/woodworking-3d/rod_tube_angle_gauges.stl) | **1** | <img src="/static/woodworking-3d/previews/rod_tube_angle_gauges.png" width="120"> |
| Short-rod spacer ring | [`rod_tube_spacer.stl`](/static/woodworking-3d/rod_tube_spacer.stl) | as needed | <img src="/static/woodworking-3d/previews/rod_tube_spacer.png" width="120"> |

The saddles print on their cut face with two small lips that keep a hose clamp from walking off. All slip fits use **0.2 mm a side** (`FIT` in the script): print **one end gauge first**, check it against the real bore and a plank of the same cherry, and change `FIT` if it's tight or sloppy. The V-cradle is the only large part (about 4″ × 3″ × 2.4″). If your printer is small, cut the V-block from two pieces of plywood instead.

**Printing notes.**

- **Layers:** 0.2 mm layers, 4 perimeters, 30% to 40% infill. Use 100% around the drill-guide holes.
- **Fit:** print one octagon first and measure it, then adjust for slip fits. About 0.2 mm (0.008″) of clearance a side is a typical start (est.).
- **Elephant's foot:** chamfer the first-layer edge about 0.5 mm.
- **PETG or PLA:** use PETG for anything that takes clamp pressure, glue or a hot car. PLA softens at hot-car temperatures.

## Finishing

- **Inside: bare, or one coat of dewaxed shellac.** Do not oil the inside.
  - An oil finish cures slowly in a capped tube, smells, and can stain a sock.
  - A single thin coat of dewaxed shellac (2 lb cut) dries in an hour, seals the glue lines, and rubs out slick with 320 or a grey pad. Pour it in, swirl it, drain it, and swab the excess.
  - The 135° inside corners are open and will not snag a sock. What does snag is a **glue bead** or **raised grain**, so raise the grain with a damp rag and re-sand at 220 before finishing.
- **Ends:** a felt pad on the plug and on the spigot face. Leave the magnet faces bare.
- **Outside:** a **wipe-on oil-based varnish** (thinned polyurethane or an oil/varnish blend), 3 to 4 thin coats, then wax. It stands up to wet hands and truck beds better than oil alone. Cherry darkens nicely under it. Or use hard wax oil as on the niche arch.
- **Oily rags can self-heat and ignite.** Lay them flat to dry outdoors.
- **Never case a wet rod.** Dry the rod and sock first; a capped wooden tube will hold moisture.

## Check against a real rod

- [ ] Measure the **longest section** (usually the butt) in its sock, including the tie flap folded over. It must be **≤ 31″**, or change `CLEAR`.
- [ ] Measure the **largest diameter**: the grip swell, the reel-seat hood or a fighting butt. With the sock on, does it pass through a 2.2″ ring (the end gauge) together with one more sock'd section?
- [ ] Check the **stripping guide** on the butt or second section. It stands tallest; make sure it does not catch in a corner.
- [ ] Slide the sock'd rod through a **cardboard octagon tube** (2.2″ across the flats, taped up) before cutting any wood.
- [ ] Does the **reel** travel separately? This tube is rod-only.
- [ ] For a **split-cane** rod: does the bag hold the butt and two tips, and is the longest section ≤ `CLEAR`? Its bundle is smaller (about 1.64″ est.).
- [ ] **Lid hold:** with the magnets taped in, hang the tube upside down with the rod in it, then shake it; then pull the lid with a luggage scale. Target **3 to 6 lb**.

## Build order

1. **Mock up** a cardboard octagon and **check it against the real rod** (the list above).
2. **Print** the gauges, saddles, V-blocks, swab and drill guide. Check the printed 2.2″ gauge with calipers.
3. **Resaw** the stave and welt stock. Mark IN on the factory faces.
4. **Rip the blanks**, cut the **first bevels**, fit the **sub-fence**, and cut the **second bevels**. Make the **test ring** and adjust until it closes.
5. **Rip the real staves** and crosscut them to 34¼″.
6. **Tape inside and out, then dry-run** with the saddles and clamps.
7. **Glue, roll and clamp.** Pull the inside tape and swab at the rubbery stage. Cure overnight.
8. **Trim to 32⅝″**, plane the outside to 2.825″, and ease the corners.
9. **Glue the welts** and sand them flush. Chamfer the mouth.
10. **Make the lid and base plug.** Glue in the plug.
11. **Drill the magnet pockets** through the guide, **mark polarity** and **set the magnets** in epoxy.
12. **Finish:** shellac inside, wipe-on varnish outside, then the felt.
13. **Make the sling, loops, tether and keeper.**

## Open questions

- **Bundle size:** the 1.20″ grip and 0.45″ section figures are estimates. Measure a real rod in its sock. If the bundle comes out over about 2.0″, go to `ID = 2.4`. At the stated 2.2″ you have 0.21″ a side.
- **Commercial IDs:** listings disagree about whether "2″" is the inside or outside size (the Sage Ballistic tube is listed at both 2″ and 2½″). This design uses **2.2″** as a true inside flat-to-flat, which beats the 2″ listings whichever way they're measured.
- **Magnet force:** the 75% derating is a rule of thumb. Test the real magnets before epoxying them in.
- **Leaf thickness:** 0.35″ assumes a 0.05″ band-saw kerf and a clean resaw. Anything from 0.33″ to 0.38″ works, because the outside is planed afterwards.
- **Hose-clamp size:** check the package range against the saddle's round outside (about 3.5″, or about 4.1″ on the welts).
- **Glue open time:** 16 bevels × 34″ takes several minutes to spread. Time the dry run. If it takes more than about 8 minutes, use Titebond Extend or a slow epoxy, which is a must for the 56″ version. Epoxy squeeze-out inside then needs alcohol on the swab instead of water.
- **Seasonal movement:** the face-grain lid spigot can swell about 0.02″ across its grain over a year (est.). The 0.030″ clearance should cover it; check the fit in summer.

## Sources

Commercial tube sizes (listing text as quoted in search results, Nov 2026, not read from the full pages; these are retail listings, so they are given as plain text, not links):

- Feather Craft satin silver aluminum tubes: "2-pc tubes: 1 5/8″ dia, 3 & 4-pc tubes: 2″ dia": `https://feather-craft.com/products/feather-craft-satin-silver-aluminum-rod-tubes`
- The Fly Shop aluminum powder-coated tube: 2″, custom-cut, 60″ max: `https://catalog.theflyshop.com/the-fly-shops-aluminum-powder-coated-rod-tubes`
- REC 2″ rod tube (Mountain River Fly Co.), "recommended for multi-piece rods and heavier rods with oversize guides": `https://mrfc.com/products/2022-rec-2-rod-tube-custom-cut-sizes`
- Sage aluminum rod tubes, 9′ 4-piece, 2″ or 2.25″: `https://mudhole.com/products/sage-aluminum-rod-tubes`
- Sage Ballistic tube for 9′ 4-piece, 30″ long, 2″ wide: `https://mudhole.com/products/sage-ballistic-rod-tube-for-9-4-piece-rods`
- Sage Ballistic, 2.5″ inner diameter, 30″ length, for 9′ 4-piece (Fly & Field size table): `https://www.flyandfield.com/collections/all/products/sage-ballistic-bulk-6-rod-tube-10`
- Sage single rod travel tube, inner diameter 2 in: `https://www.steepandcheap.com/sage-single-rod-travel-rod-tube`
- White River Fly Shop rod tube, up to 9′ 4-piece, 30½″ L × 2½″ D: `https://www.basspro.com/shop/en/white-river-fly-shop-rod-tube`
- Redington rod tube, 9′ 4-piece, actual length 31″: `https://redsflyfishing.com/products/redington-rod-tube`
- Cordura case, 9′ 4-piece compartments 29″: `https://www.newegg.com/p/0G0-03FZ-009S1`
- K&J Magnetics D62, 3/8″ × 1/8″ N42 disc: `https://kjmagnetics.com/d62-neodymium-disc-magnet`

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
    []
  notes: |
    **(stated)** = from the brief or a published product listing (see *Sources*). **(chosen)** = a size I picked. **(derived)** = worked out from those by `rod_tube_calc.py`; change a constant there and re-run, and every number on this page moves with it. **(est.)** = an estimate that needs checking against a real rod, real magnets or a test cut.
-->
