---
title: 'DIY 1 lb Fluid-Bed Roaster (240 V, Artisan-Controlled)'
sidebar:
  order: 30
---

A home-built hot-air roaster that takes a pound of green coffee per batch, about twice what the FreshRoast SR800 holds. A vacuum-cleaner blower pushes room air through two heat-gun elements and up through a 4″ borosilicate sight glass, where the beans circulate in a fountain. An ESP32 reads two thermocouples, fires the heater and the blower through solid-state relays, and talks to Artisan over USB using the TC4 serial protocol, so Artisan logs the roast and can run it from a profile. A separate 24 VAC safety chain cuts the heater without any help from the ESP32.

> **Status (2026-12-09):** designed, not built. The firmware compiles; nothing has run on hardware, and no part has been bought, measured or fitted. Every dimension that depends on the sight glass or the heater elements is provisional, and every threshold below (fan limits, trip temperatures, PID gains, the airflow-switch setting) is an estimate to be re-set during [commissioning](#verify-before-trusting-it). Parts and prices were checked on 2026-12-09, and the build costs more than first estimated: see [Bill of materials](#bill-of-materials).

[![Section through the air path: intake silencer, blower in its printed shroud, orifice meter, black-iron heater pipe with two elements, elbow with the ET probe, throat clamp, cone, 12-inch sight glass, hood with loading port, and the can cyclone](/static/coffee-roasting/fluid-bed-roaster/roaster-section.svg)](/static/coffee-roasting/fluid-bed-roaster/roaster-section.svg)

## What it does

- **Batch:** 0.5 to 1 lb (227–454 g) of green coffee.
- **Heat:** about 4.7 kW from two 1,980 W heat-gun elements in parallel on 240 V (see [Sizing](#sizing) for why the number is higher than the nameplate).
- **Air:** an Ametek Lamb two-stage vacuum blower, phase-controlled from the ESP32 and capped at 75% in firmware, because it is much more blower than the bed needs.
- **Chamber:** a 60° stainless cone under a 4″ × 12″ tri-clamp sight glass, so you can watch the beans the whole time. It lifts off the base to dump, the same motion as the SR800's chamber.
- **Chaff:** no screen above the beans. Chaff rides the air out of the top and into a cyclone made from a paint can.
- **Control:** Artisan sends heater and fan values (or runs the firmware's own PID), and logs ET and BT as on the [other roasts on this site](/docs/coffee-roasting/logging-roasts/).
- **Safety:** a two-pole contactor feeds the heater, and its coil runs through an E-stop, two independent over-temperature limits, a thermal fuse, a chamber-seated switch and an airflow switch. The firmware adds its own trips on top of that, but it is not the safety system.

### Why go past the SR800

The SR800 is a good roaster for its size, and the first roast logged here shows its limits. A 220 g batch is its practical ceiling. On the [2026-07-05 Honduras roast](/docs/coffee-roasting/2026-07-05-honduras-finca-el-conejo-catuai-organic/) the roast ran far too dark, the bean probe glitched for the first three minutes, and "chaff clogged at the top and didn't pass into the lid". That last note drove the main design choice here: there is no screen above the beans for chaff to mat against. The air carries it straight out of the chamber, through a 2″ exit, and into a separate collector.

The other reason is control. The SR800's heat and fan are knobs; Artisan can only watch. Here Artisan sets both, so a roast can be repeated from a saved profile, and the logs on this site will record what the machine was told to do as well as what the beans did.

Until this is built, the SR800 is the roaster in use. What can be done to it in the meantime (an extension tube, less fan noise, and a route to ESP32 control) is on the [SR800 upgrades](/docs/coffee-roasting/sr800-upgrades/) page.

## Sizing

Numbers are labelled the way the [furniture plans](/docs/woodworking/furniture-plans/) are: **(stated)** comes from a source (listed in [Sources](#sources)), **(derived)** is calculated here, and **(est.)** is my judgement. All of it is theory until the [airflow sweep and loft test](#verify-before-trusting-it) are done.

### The bed

The chamber is a **spouted bed**: instead of blowing air evenly through a perforated plate under the beans (a fluidized bed), all the air enters through one small hole at the bottom of a cone. It punches a column of beans up the middle (the spout), they spray out of the top (the fountain), and they slide back down around the outside (the annulus) to be picked up again. A spouted bed circulates large particles like coffee beans strongly at a lower pressure than fluidizing a flat plate, and it has no large screen to clog. The trade-off is a narrower working range of airflow, which commissioning has to find.

Geometry: the column is the 4″ tri-clamp bore, 97.3 mm (3.83″) **(stated)**, so 74.4 cm² of area **(derived)**. The cone is 60° included, from 97.3 mm down to the 47.5 mm bore of a 2″ ferrule; that is 43.1 mm tall and holds 184 mL **(derived)**. Air enters through a 35 mm orifice ring under the cone. The ratios sit inside the published spouted-bed guidance (Olazar suggests an inlet-to-cone-bottom ratio of 0.5–0.83): 35 ÷ 47.5 = 0.74 and 35 ÷ 97.3 = 0.36 **(derived)**.

Densities: green bulk density 0.67 g/mL **(est.)**; roasted bulk density 0.28–0.38 g/mL **(stated)**, so a medium roast swells 1.8–2.0× **(derived)**.

| | 0.5 lb (227 g) | 1 lb (454 g) |
|---|---|---|
| Green volume | 339 mL | 678 mL |
| Green bed depth above the throat | 64 mm (21 mm above the cone top) | 110 mm (66 mm above the cone top) |
| Roasted volume (1.8–2.0×) | 610–680 mL | 1,220–1,360 mL |
| Roasted bed depth above the throat | 100–110 mm | 182–201 mm |
| Bed weight ÷ column area | 299 Pa (1.2″ WC) | 599 Pa (2.4″ WC) |

All values in the table are **(derived)**. "WC" is inches of water column, the usual unit for fan pressure.

**Why a 4″ bore:** a 3″ bore would make a 1 lb bed about 180 mm deep at about 4.2″ WC, which is deeper and more prone to slugging (the bed lifting as a plug instead of spouting). A 5″ bore needs about 1.6× the air, which means 6 kW or more of heat, more than a 30 A circuit can carry with the blower on the same leg **(derived)**.

**Height:** above the cone top there are 305 mm of glass plus a 100 mm hood cylinder and a 40 mm hood cone. A fully roasted 1 lb bed tops out about 160 mm above the cone top **(derived)**, leaving roughly 290 mm for the fountain below the hood cone, or about 330 mm to the top of the hood cone as drawn **(derived)**. I expect the fountain to rise 1–1.5× the bed depth **(est.)**, so 200–300 mm. That is tight, which is why the hood is extended and why late-roast airflow has to be capped.

### Airflow, and how it falls through the roast

- **Green beans, minimum fluidization** (Wen–Yu correlation, 6.6 mm beans at 1,200 kg/m³, air at 200 °C): about 2.06 m/s **(derived)**. A published 1 kg fluid-bed coffee study reports 2.16–2.19 m/s at 220–250 °C **(stated)**, which agrees.
- **Minimum spouting, 1 lb green** (Mathur–Gishler, 97.3 mm column, 35 mm inlet, 110 mm bed): 35 SCFM with cold air, 27.6 SCFM with 200 °C air **(derived)**. For 0.5 lb: 27 SCFM cold, 21 SCFM hot **(derived)**. SCFM is standard cubic feet per minute, a measure of mass flow that doesn't change with air temperature.
- **End of roast** (about 8 mm beans at about 650 kg/m³, 230 °C): Wen–Yu gives 15.8 SCFM, about 21% less than green beans need **(derived)**. Mathur–Gishler predicts no drop, because the taller bed cancels the lighter beans. Fluid-bed practice is to turn the fan down through the roast, so I designed to the Wen–Yu trend and left the real window to commissioning.

| Phase | BT | 1 lb | 0.5 lb |
|---|---|---|---|
| Charge to turning point | 20→100 °C | 38–45 SCFM | 28–34 SCFM |
| Drying | 100–160 °C | 30–35 | 23–27 |
| Maillard | 160–200 °C | 26–30 | 20–23 |
| First crack to drop | 200–228 °C | 22–27 | 17–21 |

The phase table is **(est.)**, built from the correlations above. The design requirement that falls out of it is **at least 45 SCFM at about 10″ WC** (spout onset with 1 lb at charge) and a running range of 20–40 SCFM **(derived)**.

Pressure the blower has to overcome at 40 SCFM, all **(est.)**:

| Item | Pressure drop |
|---|---|
| Bed, steady spouting (0.7–1.0 × weight ÷ area) | 1.7–2.4″ WC |
| Bed, peak at spout onset | about 4–5″ |
| Two heater elements | 1.5–2.5″ |
| Hood, exhaust and cyclone | 1.0–1.5″ |
| Orifice flow meter (permanent loss) | 0.5″ |
| Throat ring, screen and elbow | 0.6″ |
| **Total, steady** | **about 5.5–7.7″** |
| **Total, at spout onset** | **about 8–10.5″** |

**Blower check.** The Ametek Lamb 116336-01's bulletin gives 91 CFM at 9.4″ WC and 72 CFM at 29.3″, 8.0 A and 916 W at most, and 84.3″ sealed **(stated)**. That is about twice the requirement. From the fan laws (flow proportional to speed, pressure to speed squared), it needs about 60% speed for 45 SCFM at 10″ and 27–53% across the 20–40 SCFM running range **(derived)**. Those are speeds, not firmware fan percentages; how the firmware's fan command maps to motor speed is unknown until the [airflow sweep](#verify-before-trusting-it).

### Heater power

The heater is sized by the air, not the beans. Heating a pound of beans from room temperature to drop and boiling off their moisture takes about 265 kJ **(derived)**, an average of only 0.42 kW over a 10.5-minute roast. Heating 40 SCFM of air to 200 °C takes far more. Heater power = mass flow × 1.02 kJ/kg·K × (ET − 20 °C) ÷ 0.9, where 0.9 covers housing losses **(est.)** and ET is the inlet air temperature.

**What the elements actually are.** The Master Appliance 30084 element is rated 1,980 W and 9 A at 220 V (equivalently 2,070 W at 230 V) **(stated)**. McMaster's "for 240 V AC" is the supply class, not a rating at 240 V. That implies about 24.4 Ω hot **(derived)**, so at 240 V each element makes about 2.36 kW and the pair about **4.7 kW at 19.6 A** **(derived)**. If they turn out to be about 29 Ω instead, the pair makes 3.96 kW at 16.5 A. The sheets give no resistance, so **measure both elements before buying fuses and wire**; expect about 23–25 Ω each cold **(est.)**. At 240 V each element runs about 19% above its nameplate power, which the higher airflow per element (compared with a heat gun) should tolerate **(est.)**.

Highest ET each heater can reach **(derived)**:

| Airflow | 3.96 kW (29 Ω elements) | 4.71 kW (24.4 Ω elements) |
|---|---|---|
| 40 SCFM (charge) | 174 °C | 203 °C |
| 30 SCFM (drying) | 225 °C | 264 °C |
| 25 SCFM (late roast) | 266 °C | 313 °C |
| 20 SCFM | 327 °C, must be capped | 386 °C, must be capped |

So 4.7 kW is comfortable and even 3.96 kW can finish a pound if late airflow is trimmed to about 22–23 SCFM. The real limit is the glass and gaskets, not the element: at 15 SCFM and full power, ET would reach about 560 °C **(derived)**. That is why the firmware caps heat by fan speed and ET, and why the hardware limit trips at 330 °C.

For comparison: 4.7 kW over 454 g is 10.4 W/g, 3.96 kW is 8.7 W/g **(derived)**. Tije & Jan's small build ran 1.76 kW for 200 g (8.8 W/g) and reached first crack in 4:45 at full power **(stated)**. The SR800 is about 1,750 W for 220 g, or 7.9 W/g (retailer figure, unverified).

### Current and circuit

- **Heater, 240 V line to line:** 19.6 A **(derived)**; design wire, fuses and SSR for that.
- **Blower, 120 V from L1 to neutral:** 8.0 A at most **(stated)**, less at the speeds it will run.
- **Control (transformer, 5 V supply, Inkbird):** about 0.5 A **(est.)**.
- **Line 1 peak:** 19.6 + 8 + 0.5 ≈ **28 A** with the blower at full; about 24 A typical **(derived)**. Line 2 carries only the heater.
- **Supply:** a **30 A two-pole breaker, 10 AWG copper, and a NEMA 14-30R** (four-wire: two hots, neutral, ground), the usual dryer outlet. GFCI breaker where NEC 210.8(A) requires it (garages, basements, laundry areas). **Never a NEMA 10-30**, the old three-wire dryer outlet with no ground.

### How this compares with real builds

These are from forum threads, blogs and trade news. Several forum quotes came from search excerpts because the forums blocked automated reading, so which thread each line came from is not fully verified.

| Source | Batch | Heat | Air and chamber |
|---|---|---|---|
| Home-Barista, "Fluid Bed Roaster Build" ([thread](https://www.home-barista.com/roasting/fluid-bed-roaster-build-t62194.html)) | about 1 lb | 3,300 W 240 V heat-gun element | 1 HP hot-tub blower, 4″ sight glass; "normal gaskets melt at 4–500 °F" |
| Home-Barista, theoretical fluid-bed build ([thread](https://www.home-barista.com/roasting/brainstorming-theoretical-fluid-bed-build-t57718.html)) | 1 lb | "650 W per 100 g" (≈2.95 kW/lb), but also "1.5–2 kW for 400–500 g" | "2–3 inWS spouts a 3.5″ bed" |
| homeroasters.org, "Choosing a blower" ([thread](https://homeroasters.org/forum/viewthread.php?thread_id=5642) ([archive](https://web.archive.org/web/2024/https://homeroasters.org/forum/viewthread.php?thread_id=5642))) | | | "at least 10″ WC"; vacuum motors under 100 CFM fit |
| homeroasters.org, heat-gun fluid bed ([thread](https://homeroasters.org/forum/viewthread.php?thread_id=5168) ([archive](https://web.archive.org/web/2024/https://homeroasters.org/forum/viewthread.php?thread_id=5168))) | 500 g | | "23 CFM is not enough" |
| HomeRoast digest ([page](http://themeyers.org/HomeRoast/Topic23670.htm) ([archive](https://web.archive.org/web/2024/http://themeyers.org/HomeRoast/Topic23670.htm))) | | | "pressure set by bed height, not weight" |
| Alex Campbell's roaster ([Hackster](https://www.hackster.io/news/roasting-coffee-beans-with-your-own-homebrew-machine-737931b007c0)) | 1 lb | SSR-controlled element | spa blower, clear chamber |
| Coffee Crafters Duo ([Daily Coffee News](https://dailycoffeenews.com/2026/06/30/coffee-crafters-returns-to-its-roots-with-new-2-pound-roaster-the-duo/) ([archive](https://web.archive.org/web/2024/https://dailycoffeenews.com/2026/06/30/coffee-crafters-returns-to-its-roots-with-new-2-pound-roaster-the-duo/))) | 0.2–2 lb | 3,550 W, 240 V 20 A | cyclone chaff collection in development |
| Coffee Crafters Valenta 3 ([Daily Coffee News](https://dailycoffeenews.com/2024/09/16/coffee-crafters-launches-the-valenta-3-electric-roaster) ([archive](https://web.archive.org/web/2024/https://dailycoffeenews.com/2024/09/16/coffee-crafters-launches-the-valenta-3-electric-roaster))) | up to 3 lb | 5,200 W, 240 V 40 A | electric fluid bed |
| kwwong's blog ([post](https://kwwong818.blogspot.com/2021/07/coffee-machine-roaster.html) ([archive](https://web.archive.org/web/2024/https://kwwong818.blogspot.com/2021/07/coffee-machine-roaster.html))) | aiming for 0.5 kg | 2 kW heat-gun element | 400 W blower; scourer chaff filter |

Where they disagree: "1.5–2 kW is enough for 400–500 g" conflicts with both the per-gram rules and the airflow calculation; it probably reflects longer roasts or recirculated air (unverified). The commercial 2–3 lb machines manage on 3.5–5.2 kW because deep beds use the air more efficiently. Two elements at about 4–4.7 kW sits in the middle.

## Design, bottom to top

The section drawing above follows the air. Everything up to the heater's cold end sees room air and can be 3D-printed; everything from the heater on is metal, glass or graphite.

1. **Intake silencer** (printed PETG). An 80 mm bell mouth, two baffles and open-cell foam. A vacuum motor at speed is loud, about 70–75 dBA **(est.)**.
2. **Blower.** The Ametek Lamb 116336-01 is a **peripheral-bypass** motor: its cooling air is separate from the air it blows, and the working air leaves all round the rim of the can rather than from one spout. A printed ASA **collector shroud** gathers it into a 2″ outlet. The motor sits in a printed cradle on rubber isolators; the shell runs 60–90 °C **(est.)**, which is why the shroud and cradle are ASA rather than PETG. It is a brushed universal motor, so its speed is set by phase-angle control (below), not PWM.
3. **2″ silicone coupler** to the meter spool.
4. **Orifice-meter spool** (printed ASA): 47.5 mm bore, 150 mm long, with a 38.1 mm × 3 mm orifice plate and 5/16″ barbed pressure taps 47 mm upstream and 24 mm downstream of it. The pressure difference across the plate measures airflow: flow ≈ 39 × √(ΔP in ″WC) SCFM, with a discharge coefficient of 0.61 **(derived)**. Its outside is printed to the pipe's 60.3 mm OD so one silicone coupler joins it to the heater. The Dwyer ADPS airflow switch reads these taps, and a manometer on the same taps is how you measure airflow during commissioning. Because it reads flow rather than pressure, it opens both when the blower stops and when the outlet is blocked.
5. **60 mm silicone coupler** onto the cold end of the heater pipe. This replaces a second tri-clamp adapter (they cost $69–94 each); the cold end never gets hot because the blower always runs on after the heater stops.
6. **Heater**, horizontal in the base: a 2″ schedule-40 **black-iron** pipe nipple, bore 52.5 mm. The two elements in their mica sleeves sit end to end from 90 mm inside the inlet face, inside a rolled stainless shim sleeve that takes up the gap between their 44 mm (est.) diameter and the pipe. Their leads run back through fiberglass sleeving and leave through ceramic bushings 20–60 mm from the inlet face into a grounded steel terminal box. The **manual-reset 120 °C limit thermostat** clamps to the pipe 40 mm from the inlet face, upstream of the coils: in normal running it sees cool incoming air, but if the airflow stops, heat soaks back along the pipe and trips it. The 240 °C thermal fuse sits beside it, out of the airstream. One inch of ceramic blanket under an aluminum jacket wraps the lot. Use black pipe only, never galvanized (zinc fumes), and degrease and burn it off outdoors before fitting anything.
7. **2″ black-iron 90° elbow** turning the air upward. Two 1/8 NPT holes tapped on its outer radius take the **ET probe** (tip on the centreline of the vertical leg, 30–40 mm in) and the Inkbird's separate limit probe. The drawings put ET about 200 mm past the last coil, more than the 150 mm needed to keep radiation from the coils out of the reading (under 5 °C, est.).
8. **2″ NPT × tri-clamp adapter**, screwed into the elbow. The one stainless fitting in the heater path.
9. **Throat stack**, held by one 2″ clamp that is also the quick release for dumping: adapter ferrule, graphite gasket, the **orifice ring** (22 ga stainless, 64 mm OD, 35 mm hole; stays on the base), graphite gasket, then the cone module's ferrule.
10. **Cone module.** A 2″ weld ferrule at the bottom with a 15 mm collar riveted inside it and a 47 mm disc of 1/8″-hole perforated stainless tabbed into the collar (the bed rests on this; chaff goes up, not down, so it doesn't clog). Above it, the 60° cone in 24 ga 304 stainless, riveted and sealed with copper RTV, then a 97 mm collar riveted inside a 4″ medium (1-1/8″) weld ferrule. The **BT probe** goes through a 1/8 NPT bulkhead 28 mm above the throat, square to the cone wall and 10–15 mm in, so its tip sits in the downward-moving annulus about 27–30 mm off the axis and out of the spout (estimated 35–43 mm across) **(est.)**. That is 36 mm below the bed surface even at 0.5 lb **(derived)**.
11. **Sight glass**: 4″ tri-clamp, 12″ ferrule to ferrule, borosilicate. I expect a 95–100 mm bore and at least a 9 mm wall **(est.)**; neither is stated by the seller. Replace its stock silicone end seals with graphite or PTFE. If it has tie rods, put **Belleville washers** (conical spring washers) under the nuts: stainless rods grow about 0.5 mm more than the glass when hot **(derived)**, and the springs keep the seals loaded. Tighten evenly, finger-tight plus a quarter turn.
12. **Hood module**: a 4″ ferrule, a 97 mm × 100 mm rolled stainless cylinder with a 2″ **loading port** at 45° (centred 50 mm up, metal slip cap), then a 60° cone from 97 mm down to a 51 mm × 50 mm exit collar.
13. **Chaff and the cyclone.** In the glass the air rises at about 2.5–3 m/s, enough to lift chaff out of the bed continuously; in the 2″ exit it speeds up to about 10–14 m/s **(derived)**. A 2″ tube carries it to a **cyclone** built from a 1 gal unlined paint can: a 2″ tube enters tangentially 45 mm below the lid, and a 2″ vortex finder through the lid reaches 110 mm down. The air spins, the chaff drops into the can, and the air leaves through the middle. Expected loss about 1″ WC **(est.)**. If roasted beans start reaching the hood, clamp a 4-mesh bean stop at the exit.
14. **Exhaust**: 2″ to 3″ increaser, then 3″ semi-rigid aluminum duct to a window, no more than about 3 m.
15. **Loading**: blower at charge speed, ET 180–200 °C, pour through a printed funnel with a metal spout into the hood port.
16. **Dumping**: send COOL (Artisan's DROP button does), pull the exhaust duct off the hood collar, open the throat clamp, and lift the whole cone + glass + hood module (about 4 kg, est.) by a hardwood yoke clamped under the tie-rod nuts. Pour into the cooler and rest the hot module on a wood cradle lined with ceramic fiber. Lifting the module opens the chamber switch, which drops the contactor whatever the firmware is doing.
17. **Cooling**: a 12″ perforated stainless pan on a plywood box, with a 4″ inline fan pushing room air up through the beans (so the fan never handles hot air). Target below 40 °C in 4 minutes or less, with stirring **(est.)**. In-chamber cooling is fine for half a pound, but for a pound the glass and cone hold roughly 250 kJ **(est.)** and it would take too long.

The overall height to the top of the exhaust bend is about 880 mm (35″) **(derived from the drawing constants)**, too tall to sit under a typical kitchen range hood, and the base runs about 1.1 m from the intake to the column **(est., drawing layout)**.

[![Exploded chamber stack from the throat up: elbow adapter, graphite gasket, orifice ring, graphite gasket, cone module, 4-inch gasket, sight glass with tie rods and Belleville washers, 4-inch gasket, hood module](/static/coffee-roasting/fluid-bed-roaster/roaster-chamber-exploded.svg)](/static/coffee-roasting/fluid-bed-roaster/roaster-chamber-exploded.svg)

**Gaskets.** Silicone tri-clamp gaskets are fine to about 230 °C and only belong on cold joints. Every hot joint gets flexible graphite cut from sheet: the throat stack, the cone-to-glass joint and the glass's own end seals. The glass-to-hood joint, which runs cooler, can take a PTFE gasket (rated 232 °C, marginal). Gaskets insulate, so every clamped joint also gets a braided ground strap across it.

### What can be printed

| Part | Material | Highest temperature (est.) |
|---|---|---|
| Intake silencer, cooler ducting, funnel body | PETG | room air |
| Blower cradle, collector shroud | ASA | 60–90 °C |
| Orifice-meter spool | ASA | 30–60 °C, provided the blower runs on after the heater stops |
| Electronics enclosure, if printed | PETG or ASA | 50 °C or less, at least 150 mm from hot parts and behind a shield |

Nothing downstream of the heater pipe's inlet face is printable: not the elbow, chamber, hood, cyclone or funnel spout.

### Probes

The roaster has two thermocouples on the ESP32 and one on the Inkbird, all type K:

- **ET (inlet air)** in the elbow, the control and safety temperature.
- **BT (beans)** in the cone, as described above. Set its depth during commissioning; spiky BT means the tip is touching the spout.
- **The Inkbird's own probe**, also in the elbow, wired only to the Inkbird.

**Probe size.** The [equipment list](/docs/coffee-roasting/) gives the existing probe as 1.5 mm × 100 mm with a 1/16″ compression fitting and a PTFE ferrule. Either 1.5 mm or 1/8″ probes work here, because both sizes of compression fitting thread into the same 1/8 NPT holes. A 1.5 mm probe responds faster for BT, and 100 mm is long enough at both points.

**Ferrules.** PTFE ferrules are rated to 260 °C **(stated)**. That is fine for BT, where the cone wall stays at or below about 235 °C **(est.)**, and a PTFE ferrule can be loosened to move the probe. It is **not** fine for ET, which runs 250–320 °C: the inlet probe needs a stainless ferrule, which swages on once and can't be moved. Switch BT to stainless as well once its depth is final.

**Grounding.** The MAX31856 boards are designed for **ungrounded** thermocouples, where the junction is insulated from the sheath. A grounded probe whose sheath touches the earthed roaster body gives faults and noise. Check each probe with an ohmmeter from the sheath to each lead: it must read open. If the existing probe is grounded, or you only have one, buy the ungrounded pair listed under the BOM.

The existing Phidget TMP1101 and the [headless Artisan setup](/docs/coffee-roasting/artisan-linux-setup/) can stay as an independent cross-check (for example, a probe on the heater jacket during commissioning) added to Artisan as an extra device. It is for logging only: the path through a USB hub, a Linux box, the network and the Mac has too many links to trust for anything that must act within a second.

## Files

- [`generate_roaster_drawings.py`](/static/coffee-roasting/fluid-bed-roaster/generate_roaster_drawings.py) writes all five drawings on this page from one constants block (Python 3, standard library only). Edit the constants and re-run `python3 public/static/coffee-roasting/fluid-bed-roaster/generate_roaster_drawings.py` from the repository root.
- Drawings: [section](/static/coffee-roasting/fluid-bed-roaster/roaster-section.svg), [exploded chamber](/static/coffee-roasting/fluid-bed-roaster/roaster-chamber-exploded.svg), [flat patterns](/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns.svg), [mains wiring](/static/coffee-roasting/fluid-bed-roaster/roaster-wiring-mains.svg), [safety chain](/static/coffee-roasting/fluid-bed-roaster/roaster-safety-chain.svg).
- [`roaster-flat-patterns-print.pdf`](/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns-print.pdf): the flat patterns tiled onto letter sheets at 1:1, with a 1″ grid, overlap guides and a scale bar. To rebuild it after changing the constants: `python3 tools/woodworking/print_tiles.py public/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns.svg --ppi 76.2 --grid` (needs `rsvg-convert`). Check the scale bar with a ruler before cutting.
- Firmware: [`firmware/fluid-bed-roaster/`](https://github.com/tommyorndorff/extra-ransom/tree/main/firmware/fluid-bed-roaster) (PlatformIO). Pins and every threshold are in its `include/config.h`.

## Bill of materials

**This costs more than I first estimated.** The lean build was pitched at about $1,000–1,150. With prices checked on 2026-12-09 it comes to **about $1,671 before shipping**, and $645 of that is my estimate for parts with no checkable listing (sheet metal, enclosure, wiring sundries and the like). Ordering from Zoro, DigiKey, AutomationDirect, US Plastic, McMaster and Amazon separately adds roughly $60–100 of shipping **(est.)**.

Where the money goes:

- **Safety chain and mains, about $316:** contactor, transformer, E-stop, limit thermostat, thermal fuses, the Inkbird and its probe, chamber switch, airflow switch, fuses and holders, cord.
- **Estimated sundries, about $290:** enclosure, DIN hardware, ferrule kit, cord grips, outgoing cords, high-temperature wire, junction box, sheet metal, rivets, heat shield, fasteners.
- **Hot-side tri-clamp parts and glass, about $255:** the sight glass, 4″ ferrules, clamps and gaskets, graphite sheet, the 2″ clamps, ferrule and gaskets.
- **Heater, about $225:** elements, the black-iron housing, insulation and jacket.
- **SSRs and heatsinks, $158** (already cut from about $215 with the Crydom parts).
- **Blower, $92.**

**Realistic trims** bring it to roughly **$1,450–1,500**: skip the ferrule crimper if you own one (−$25); reuse an enclosure (−$45); buy the sight glass direct from OakStills if the 4″ × 12″ size is near their "from $56" price (up to −$50); buy the airflow switch from the $25 seller (−$13); use a cheap 1/8 NPT K probe for the Inkbird, which isn't on the ESP32 and so needn't be ungrounded (about −$35); and use 2″ clamps you already have. Going below about $1,400 would mean dropping safety parts or using unbranded SSRs and glass, which I wouldn't do. In particular, avoid "Fotek"-pattern SSRs: counterfeits are widely documented with undersized triacs that fail shorted, and on a 20 A heater that would turn the contactor and limits from backups into the only protection.

Prices are in USD for the quantity shown, before shipping and tax, checked on 2026-12-09. Some retailers blocked automated checks, so a few listings were confirmed from search results only; those prices are marked †. Prices marked (est.) have no checked listing.

### Roaster body

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| Blower, Ametek Lamb 116336-01, 2-stage peripheral bypass, 120 V | 1 | [Zoro: Ametek Acustek 116336-01](https://www.zoro.com/ametek-vacuum-motorblower-peripheral-2-stage-1-speed-acustek-116336-01/i/G2121926) | $91.55 † | 5.7″ frame, wire leads. 7.9–8.0 A max, 916 W in, 91 CFM at 9.4″ WC, 84.3″ sealed **(stated)**. Fallback: [Electric Motor Warehouse 116336-01](https://electricmotorwarehouse.com/116336-01-ametek-lamb-vacuum-blower-motor-advance-56207802-clarke-44903a-tornado-14800), $109.95, out of stock when checked. |
| Printed parts: collector shroud, cradle, intake silencer, orifice-meter spool, funnel body | — | own ASA and PETG filament | $12 (est.) | Cold side only; see [What can be printed](#what-can-be-printed). |
| Rubber isolators and open-cell foam | 1 set | generic | $10 (est.) | Blower cradle and silencer. |
| Silicone hose couplers | 2 | 2″ ID, and 2-3/8″ (60 mm) ID | $20 (est.) | Shroud to meter spool, and meter spool to the pipe's 60.3 mm OD. |
| Heater elements, Master Appliance 30084 | 2 | [McMaster 3149K28](https://www.mcmaster.com/product/3149K28/) | $90 (est.) | Same element as the HG-502D and VT-752D heat guns; McMaster's page shows no price. 1,980 W, 9 A at 220 V **(stated)**. [DigiKey 30084](https://www.digikey.com/en/products/detail/master-appliance-co/30084/10130381) lists $36.34 each, but only at quantity 11, not stocked, 4-week lead. **Measure their resistance before buying fuses.** |
| Heater housing, 2″ × 18″ schedule-40 black steel nipple | 1 | plumbing supplier or home centre; black, threaded both ends | $20 (est.) | Bore 52.5 mm, so the elements need a rolled stainless shim sleeve. Black only, never galvanized. 18″ puts ET about 200 mm past the last coil if each element is about 100 mm long **(est.)**; measure the elements first, since shorter ones would allow a shorter nipple. |
| 2″ black malleable-iron 90° elbow, FNPT × FNPT | 1 | Mars Supply: Midland Metal MIM65108 | $8.68 † | Tap 1/8 NPT twice on the outer radius, for ET and for the Inkbird probe. |
| 2″ tri-clamp × 2″ MNPT adapter, 316 | 1 | [Zoro: Steel & O'Brien 21MP-2-316](https://zoro.com/steel-obrien-2-tri-clamp-end-x-male-pipe-thread-2656-long-316-21mp-2-316/i/G5154202) | $68.99 † | Screws into the elbow; the throat clamp closes on it. Alternative: [US Plastic Kuriyama TCMPS-SS200](https://www.usplastic.com/catalog/item.aspx?itemid=170725), $94.37. |
| 2″ tri-clamp clamps, single pin, 304 | 2 | [Zoro: Abbott Rubber 13MHHM-200](https://zoro.com/abbott-rubber-2-in-clamp-304ss-single-pin-13mhhm-200/i/G410607018) | $18.98 † | Throat clamp and a spare. A wing-nut clamp is a quicker release. |
| 2″ silicone tri-clamp gaskets | 2 | [US Plastic SIL-40MPX200](https://www.usplastic.com/catalog/item.aspx?itemid=142175) | $4.64 | −80 to 450 °F. Cold joints and test fits only. |
| Ceramic fiber blanket, 1″, 8 lb, 2300 °F, 24 × 24″ | 1 | [Zoro: Sterling Seal pre-cut ceramic insulation](https://www.zoro.com/sterling-seal-supply-24x24x1-pre-cut-ceramic-insulation-8lb-2300f-2300cfb8lb24x24x1x1/i/G900721927/) | $24.99 † | Heater jacket. Wear a respirator when cutting it. |
| Foil tape and aluminum flashing | — | generic | $20 (est.) | Heater jacket; encapsulates the fiber. |
| Sight glass, 4″ tri-clamp × 12″, borosilicate | 1 | [Amazon B0G1XQPQTG (OakStills)](https://www.amazon.com/dp/B0G1XQPQTG) | $105 † | Price from an eBay listing of the same unit; OakStills' own page says "from $56" across sizes. 304 ends, 12″ ferrule to ferrule, glass −15 to 450 °C **(stated)**; listings give 3 bar or 6–10 bar. **Bore, wall and tie rods are not stated.** Buy it first and measure. |
| 4″ tri-clamp weld ferrules, medium (1-1/8″), 304 | 2 | [Zoro: Steel & O'Brien L14AM7-4-304](https://www.zoro.com/steel-obrien-4-tri-clamp-end-x-medium-weld-ferrule-1-18-long-304ss-l14am7-4-304/i/G5153563/) | $44.38 † | Cone top and hood. The length leaves room for rivets. |
| 2″ tri-clamp weld ferrule, medium, 304 | 1 | generic | $8 (est.) | Cone bottom. |
| 4″ tri-clamp clamps | 2 | [MoreBeer: ForgeFit 4″ clamp (FF400)](https://morebeer.com/products/forgefitreg-stainless-triclamp-4-clamp) | $34.98 † | Cone to glass, glass to hood. |
| 4″ PTFE tri-clamp gaskets | 2 | [US Plastic 4″ PTFE gasket](https://www.usplastic.com/catalog/item.aspx?itemid=170772) | $12.80 | −40 to 450 °F (232 °C), marginal. Glass-to-hood joint only; cone-to-glass gets graphite. |
| Flexible graphite sheet, 1/16″, 12 × 12″ | 1 | [Zoro Select ZUSAG1/16-12X12](https://www.zoro.com/zoro-select-gasket-sheet-116-thick-12-l-12-w-zusag116-12x12/i/G0215856/) | $26.29 † | All hot gaskets: throat stack, cone to glass, the glass's end seals. |
| 304 stainless sheet, 24 ga (0.024″), 12 × 24″ | 1 | generic | $35 (est.) | Cone, collars, hood, heater shim sleeve. |
| Perforated 304, 1/8″ holes, about 22 ga | 1 small | generic | $15 (est.) | 47 mm throat screen. |
| Stainless blind rivets, 1/8″, stainless mandrel | 100 | generic | $18 (est.) | |
| Permatex Ultra Copper RTV 81878, 3 oz | 1 | [Zoro: Permatex 81878](https://www.zoro.com/permatex-3-oz-ultra-copper-high-temp-rtv-silicone-gasket-81878/i/G821865595/) | $8.59 † | Rated 700 °F intermittent **(stated)**. Seals the riveted seams. |
| Belleville washers, stainless | 8–12 | sized to the glass's tie rods | $12 (est.) | Keep the end seals loaded as the rods grow. |
| Handle yoke hardware | — | shop stock | $6 (est.) | Hardwood yoke for lifting the chamber. |
| 1 gal unlined steel can and lid | 1 | [Zoro: Basco MPC128UL-P](https://zoro.com/basco-paint-can-and-lid-unlined-1-gal-mpc128ul-p/i/G6515509) | $9.55 † | Cyclone body. |
| 2″ OD tube, 16 ga, about 36″ | 1 | 304 or aluminized exhaust tube | $35 (est.) | Hood exit, cyclone inlet, vortex finder, loading port. |
| 2″ to 3″ increaser and 3″ semi-rigid aluminum duct, 8 ft | — | generic HVAC | $20 (est.) | Exhaust to a window. |
| Perforated stainless pan, 12″ | 1 | pizza or steamer pan | $15 (est.) | Cooling tray. |
| 4″ inline fan, about 100 CFM | 1 | [Home Depot: VIVOSUN VSV-IFA4](https://www.homedepot.com/p/VIVOSUN-100-CFM-4-in-Inline-Booster-Duct-Fan-with-Low-Noise-in-Black-wal-VSV-IFA4/329293991) | $25.99 † | Pushes room air up through the cooler. Same price at vivosun.com. |
| Ceramic terminal block, 3 circuits | 1 | McMaster 5602T34 (1,200 °F, 30 A per circuit, 300 V) | $15 (est.) | In the heater's terminal box. |
| High-temperature wire set | 1 set | MG (mica-glass) 14 AWG, 10 ft (e.g. McMaster 8209K17); 18 AWG MG; fiberglass sleeving; non-insulated ring terminals | $40 (est.) | MG for the last 30 cm to the elements and for the limit and thermal-fuse leads. |
| Steel junction box, cord grip, ground jumpers | — | 4″ steel box and cover, strain relief, braided ground straps | $30 (est.) | Heater terminal box; straps across every gasketed joint. |
| BT bulkhead, 1/8 NPT, stainless | 1 | 316 half coupling and locknut | $12 (est.) | Through the thin cone wall. ET and the Inkbird probe thread straight into the iron elbow. |
| Aluminum heat-shield sheet, 0.032″ | 1 | generic | $20 (est.) | |
| Fasteners and feet | — | generic | $20 (est.) | |
| Stainless ferrules for the existing 1/16″ probe fitting | — | 1/16″ compression ferrules | $8 (est.) | Replace the PTFE ferrule once BT depth is final. |

**Roaster body subtotal: $966.41**, of which $481 is estimated.

### Controller and mains

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| ESP32 dev board | 1 | [DigiKey: Espressif ESP32-DEVKITC-32E](https://www.digikey.com/en/products/detail/espressif-systems/ESP32-DEVKITC-32E/12091810) | $10.00 | Any WROOM-32 DevKit; not a WROVER, which lacks GPIO 16 and 17. |
| Thermocouple amplifier, MAX31856 | 2 | [Adafruit 3263](https://www.adafruit.com/product/3263) | $35.00 | $17.50 each, for ET and BT. Selectable 60 Hz noise filter and fault reporting. |
| USB-serial adapter for Artisan | 1 | [Adafruit FTDI Friend (284)](https://www.adafruit.com/product/284) | $14.75 | FT232RL, 3.3 V signals. Only TX, RX and GND are wired. |
| 5 V DIN-rail supply | 1 | [DigiKey: Mean Well HDR-15-5](https://www.digikey.com/en/products/detail/mean-well-usa-inc/HDR-15-5/7703796) | $12.50 | 5 V 2.4 A from 85–264 VAC. |
| Heater SSR, 50 A, zero-cross | 1 | [AutomationDirect: Gefran GQ-50-60-D-1-3](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/solid_state_relays/gq-50-60-d-1-3) | $38.50 | SCR output, 48–600 VAC, 3–32 VDC control, I²t ≤ 1,800 A²s, cURus listed **(stated)**. Up to about 27 W of heat at 20 A **(derived)**. Not the GQ-50-24, which stops at 230 VAC. |
| Heater SSR heatsink, ≤ 0.96 °C/W | 1 | [AutomationDirect: Gefran HS-70-67](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/solid_state_relays/solid_state_relay_accessories/hs-70-67) | $35.00 | 35 A at 40 °C, DIN mount **(stated)**. At 27 W it rises about 26 °C **(derived)**, fine up to 64 °C inside the box. |
| Blower SSR, instant-on, 25 A | 1 | [DigiKey: Carlo Gavazzi RM1B23D25](https://www.digikey.com/en/products/detail/carlo-gavazzi-inc/RM1B23D25/9520355) | $56.05 | The datasheet says instant-on, "for phase control"; 42–265 VAC, 4–32 VDC control, turn-on ≤ 0.1 ms **(stated)**. **DigiKey's listing mislabels it zero-cross; check the label when it arrives.** The Crydom D2425-10 is an equally good choice for $5.90 more. 10-week lead when checked. |
| Blower SSR heatsink | 1 | [AutomationDirect: Gefran HS-60-10](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/solid_state_relays/solid_state_relay_accessories/hs-60-10) | $23.00 | ≤ 2.6 °C/W **(stated)**; about 8–10 W at 8 A **(est.)**. Check it fits the RM1B's standard 47.6 mm hole pitch. Fallback: [Crydom HS301 at DigiKey](https://www.digikey.com/en/products/detail/sensata-crydom/HS301/2122802), $32.29. |
| Thermal pad for the blower SSR | 1 | SSR thermal pad, puck size | $5 (est.) | The Gefran comes with its own. |
| Contactor, 2-pole, 30 FLA / 40 A resistive, 24 VAC coil | 1 | [Zoro: White-Rodgers 90-244S1](https://www.zoro.com/white-rodgers-defpurposemagcontactor-24vac-2p-30a-90-244s1/i/G3156511/) | $13.49 † | Coil 6.5 VA sealed, 30 VA inrush **(stated)**. One distributor lists it as discontinued; alternative [Kele: EE Controls T30A2-G](https://www.kele.com/product/relays-and-contactors/contactors/ee-controls/t30a2-g), $34.14. |
| Control transformer, 40 VA Class 2, 120 → 24 VAC | 1 | [Kele: Functional Devices TR40VA001](https://www.kele.com/smartbuy/tr40va001/) | $22.88 † | Covers the contactor's 30 VA inrush. |
| E-stop, 22 mm, twist release, 1 NC | 1 | [AutomationDirect GCX1136](https://www.automationdirect.com/adc/shopping/catalog/pushbuttons_-z-_switches_-z-_indicators/emergency_stop_pushbuttons_-a-_stations/22mm_emergency_stop_pushbuttons/gcx1136) | $21.00 | 60 mm mushroom, metal base. In the control-box lid. |
| Manual-reset limit thermostat, 120 °C, normally closed | 1 | [DigiKey: Honeywell 2455RM-90820471](https://www.digikey.com/en/products/detail/honeywell-sensing-and-productivity-solutions/2455RM-90820471/3531999) | $30.14 | On the heater pipe's cold end. 10 A at 240 VAC, flange mount. |
| Thermal fuse, 240 °C | 2 | [DigiKey: Cantherm SDF-DF240S](https://www.digikey.com/en/products/detail/cantherm/SDF-DF240S/1014771) | $1.74 | 200 °C holding, 10 A at 250 V. One spare. |
| Independent high limit, Inkbird ITC-100RH | 1 | [Inkbird ITC-100](https://inkbird.com/products/pid-temperature-controller-itc-100) | $29.99 † | Order the RH variant: relay output, 100–240 VAC supply, 3 A contacts **(stated)**. No probe included. Its **main** relay goes in the chain (see [Wiring](#wiring)). |
| K probe and fitting for the Inkbird | 1 + 1 | [AutomationDirect ProSense THMK-T06L06-01](https://cdn.automationdirect.com/static/specs/psthermoprobelwt.pdf) + [AutomationDirect CF18-125N](https://www.automationdirect.com/adc/shopping/catalog/process_control_-a-_measurement/temperature_sensors_-a-_transmitters/compression_fittings/cf18-125n) | $56.50 | Probe $46.00: ungrounded, 1/8″ 316 × 6″, 6 ft leads. Fitting $10.50: 316 with a stainless ferrule. |
| Chamber-seated microswitch, roller lever, SPDT | 1 | [DigiKey: Omron V-15G5-1C25-K](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/V-15G5-1C25-K/113889) | $3.90 | Use the NO contact, closed when the chamber is seated. |
| Airflow switch, Dwyer ADPS-04-2-N, 0.12–1.6″ WC | 1 | [SupplyHouse: Dwyer ADPS-04-2-N](https://www.supplyhouse.com/Dwyer-ADPS-04-2-N-Adjustable-Differential-Pressure-Switch-w-M20-Connection-12-1-6-W-C) | $38.54 † | Seen from $25.00 to $38.54. SPDT; contacts 1.5 A resistive / 0.4 A inductive **(stated)**, so it must never close onto the contactor's inrush (see [Wiring](#wiring)). Not the -N-C variant. |
| Fuses, heater legs, 25 A fast-acting midget, 10 × 38 mm, 600 V | 2 | [Zoro: Littelfuse KLKD025](https://zoro.com/littelfuse-midget-fuse-klkd-series-fast-acting-25a-600v-ac-non-indicating-klkd025/i/G6875178) | $15.30 † | 19.6 A is 78% of 25 A. They protect the wiring, not the SSR. The Bussmann KTK-25 is equivalent but [$74.39 each at DigiKey](https://www.digikey.com/en/products/detail/eaton-bussmann-electrical-division/KTK-25/265008). |
| Fuse, blower, 15 A time-delay midget | 1 | [Zoro: Littelfuse FLQ015](https://zoro.com/littelfuse-midget-fuse-flq-series-time-delay-15a-500v-ac-non-indicating-10ka-at-500vac-flq015/i/G6874137) | $7.79 † | Time-delay rides through the motor's inrush. |
| Fuse, control, 2 A time-delay midget | 1 | [Zoro: Littelfuse FLQ002](https://zoro.com/littelfuse-midget-fuse-flq-series-time-delay-2a-500v-ac-non-indicating-10ka-at-500vac-flq002/i/G6880723) | $21.14 † | Transformer, 5 V supply and Inkbird. |
| Fuse holders, DIN, 10 × 38 mm, 1-pole, 30 A, 600 V | 4 | [Zoro: ASI AFB01F1P](https://www.zoro.com/automation-systems-interconnect-din-rail-600v-fuse-holder-cartridge-fuse-holder-1-pole-30a-10x38mm-midget-fuse-afb01f1p/i/G615660375) | $29.80 † | $7.45 each, sold in pairs. |
| Dryer cord, NEMA 14-30P, 10/4 SRDT, 6 ft | 1 | [Zoro: Superior Electric RVA1562](https://www.zoro.com/superior-electric-4-wire-30-amp-dryer-cord-nema-14-30p-srdt-10awg4-6ft-rva1562/i/G504389523) | $23.65 † | Four-wire only, never a 10-30. |
| Cord grips, liquid-tight | 4 | sized to 10/4, 10/3 and 14/3 cord | $15 (est.) | |
| Outgoing cords | 1 set | 10/3 (heater) and 14/3 (blower) SJOOW, about 3 ft each | $20 (est.) | See [Wire gauges](#wire-gauges). |
| DIN rail, terminal blocks, PE bar, end stops | 1 set | 35 mm DIN hardware | $25 (est.) | |
| Wire ferrules and crimper | 1 kit | generic | $25 (est.) | Skip if you own one. |
| Enclosure, about 12 × 10 × 6″, with backplate | 1 | steel or polycarbonate | $45 (est.) | Heatsinks outside or on a vented wall. |
| Perfboard, headers, screw terminals | 1 set | generic | $8 (est.) | |
| Small parts | 1 set | H11AA1 optocouplers × 3 ([DigiKey: Vishay H11AA1](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/H11AA1/1731509)), SN74HC123N, PN2222A × 3, Omron G5LE-1 DC5 relay, 1N4148, 1N5819, 3.3 kΩ ½ W × 3, 10 kΩ and 1 kΩ resistors, 1 µF, 10 µF and 100 nF capacitors | $15 (est.) | |
| MOVs and RC snubber | 1 set | Littelfuse V150LA10AP and V275LA20AP; Paktron Quencharc 104M06QC100 | $6 (est.) | Prices from search results. One distributor lists the Quencharc at $129; shop around. |

**Controller and mains subtotal: $704.66**, of which $164 is estimated.

**If your probes are grounded, or you have only one:** add two ungrounded K probes and fittings for ET and BT, the same [ProSense THMK-T06L06-01](https://cdn.automationdirect.com/static/specs/psthermoprobelwt.pdf) and [CF18-125N](https://www.automationdirect.com/adc/shopping/catalog/process_control_-a-_measurement/temperature_sensors_-a-_transmitters/compression_fittings/cf18-125n) as the Inkbird's, for **$113.00** (not in the total). Their leads are stripped, which suits the MAX31856 screw terminals; for the lift-off BT lead add a THMK-MP mini plug and THMK-MJ jack ($4.00 + $4.25). If you use the existing 1.5 mm probes for both ET and BT, ET needs its own 1/16″ fitting with a stainless ferrule, which isn't listed or priced here.

**Lean-build total: $1,671.07** ($966.41 + $704.66), of which $645 (39%) is estimated, plus shipping.

### Optional upgrades

Not in the total. "Net" is the extra cost after dropping the part it replaces.

| Part | Qty | Example | Price | Notes |
|---|---|---|---|---|
| Front panel: OLED, two pots, LOCAL/REMOTE toggle, buzzer, two 24 VAC pilot lights | 1 set | [Adafruit 0.96″ 128×64 OLED (326)](https://www.adafruit.com/product/326) and generic parts | $37.50 | OLED $17.50, the rest about $20 (est.). For running without Artisan. The current firmware has no display or LOCAL mode, so this also needs firmware work. |
| Third MAX31856, exhaust probe and fitting | 1 | [Adafruit 3263](https://www.adafruit.com/product/3263), ProSense THMK-T06L06-01, CF18-125N | $74.00 | A probe in the hood 50 mm above the glass. A sudden exhaust spike is the best early warning of a chaff fire. Set `HAVE_EXHAUST = true`, which adds a 260 °C exhaust trip **(est.)**. |
| Main 2-pole disconnect, ≥ 30 A | 1 | DIN 2-pole switch-disconnector, 240 VAC | $30 (est.) | Without it the plug is the only way to stop everything, including the blower in a fire (see [Safety](#safety)). The first upgrade I'd make. |
| USB isolator | 1 | [Adafruit USB Isolator (2107)](https://www.adafruit.com/product/2107) | $34.95 | Between the Mac and the FTDI Friend; fully isolates the Mac from the roaster. |
| Crydom SSR set | 1 set | [Crydom D2425-10](https://www.digikey.com/en/products/detail/sensata-crydom/D2425-10/221773) ($61.95), [Crydom HS301](https://www.digikey.com/en/products/detail/sensata-crydom/HS301/2122802) ($32.29), Crydom D2425 ($60.71), HS201DR (about $60, est.) | $214.95 | Replaces the Gefran and Gavazzi set ($152.55): +$62.40 net. The D2425 is only a 25 A part at a 19.6 A load. |
| Stainless heater housing: 2″ tri-clamp spool, tri-clamp 90° elbow, clamp and gasket | 1 set | [G.W. Kent 2″ × 12″ spool](https://www.gwkent.com/2in-sanitary-pipe-spool-tc-x-12in-l.html) ($103.95, out of stock) or IBSpot 2″ × 12″ spool ($154.57), [Zoro: Wayland 2″ clamp 90° elbow 316L](https://zoro.com/wayland-2in-clamp-90-elbow-316l-2cmp/i/G412508481) ($24.65), clamp and gasket (about $12) | $140.60–191.22 † | Replaces the nipple, elbow and adapter ($90.88): +$50–100 net. The 47.5 mm bore needs no shim, and stainless won't shed scale into the beans' air. The same length question applies: a 12″ spool may be too short. |
| Blower, Ametek Lamb 116472-13 | 1 | Electric Motor Warehouse 116472-13 | $136.99 † | Price from a Newegg listing; EMW lists $179.95, out of stock. Tangential bypass with a Ø48 mm spout, so no printed shroud. +$45.44 net. It draws 11.6 A at full speed **(stated)**, which would put L1 near 32 A **(derived)**, so the fan cap matters even more. |
| Cooling fan, AC Infinity Cloudline S4 | 1 | [AC Infinity: Cloudline S4, 4″](https://www.acinfinity.com/component-cooling/inline-duct-fan-systems/cloudline-s4-quiet-inline-duct-fan-system-with-speed-controller-4-inch/) | $89.99 † | 205–226 CFM (listings disagree), quieter, speed control. +$64.00 net. |

Taking every upgrade would add about $400–450 net **(derived)**.

## Wiring

The mains side has three branches off the cord, each with its own fuse. The heater is the big one, and the safety design hangs on one idea: **a solid-state relay fails shorted, so it can't be the only thing between the heater and the mains.** Upstream of the heater SSR is a two-pole contactor that opens both 240 V legs, and the contactor's 24 VAC coil runs through every safety device in series. Open any one of them and the heater loses power, whatever the SSR or the ESP32 is doing.

[![Mains schematic: NEMA 14-30 cord to TB1; L1 and L2 through 25 A fuses, contactor K1 and heater SSR1 to the two elements in parallel; L1 through a 15 A fuse and SSR2 to the blower and back to neutral; L1 through a 2 A fuse to the transformer, 5 V supply and Inkbird; protective earth star](/static/coffee-roasting/fluid-bed-roaster/roaster-wiring-mains.svg)](/static/coffee-roasting/fluid-bed-roaster/roaster-wiring-mains.svg)

**Cord and terminals.** A NEMA 14-30P four-wire 10/4 dryer cord (L1 black, L2 red, N white, ground green) through a cord grip to TB1: L1, L2 and N terminals rated for 10 AWG, and a protective-earth (PE) bar. There is no main switch in the lean build; the plug is the disconnect.

**Heater branch.** L1 → F1 (25 A fast) → contactor K1 pole 1 → heater SSR1 → TB2-H1 → both elements in parallel → TB2-H2 → K1 pole 2 → F2 (25 A fast) → L2. A 275 VAC MOV across the two fuse outputs clamps line surges. SSR1 switches L1 only; K1 opens both legs, which matters because an SSR also leaks a few milliamps when off and the element would otherwise always be live from L2.

The heater SSR is **zero-cross**: it only turns on as the AC voltage passes through zero, so it switches whole half-cycles with almost no electrical noise. The firmware runs it **burst-fire**: within each 1-second window (60 cycles) it is on for a fraction of the cycles and off for the rest, so 30% is about 0.3 s on and 0.7 s off. That suits a resistive element. Phase-angle control at 20 A would be a harmonic and interference source with no benefit, and half-cycle-by-half-cycle switching at low duty would flicker the house lights at a rate close to where eyes are most sensitive. A 20 A step once a second may still be visible on lights sharing the circuit; if it is, set `HEAT_WINDOW_MS` to 2000.

**Blower branch.** L1 → F3 (15 A time-delay) → blower SSR2 → TB3-M → blower → N. A 150 VAC MOV across SSR2 and an RC snubber (Quencharc) across the motor. SSR2 is **instant-on** (also called random turn-on): it turns on the moment it is told to, at any point in the cycle. That is what **phase-angle control** needs: after each zero crossing the firmware waits a delay and then fires the SSR, which conducts for the rest of that half-cycle, so a longer delay means less power and a slower motor. A zero-cross SSR can't do this. The zero crossings come from an optocoupler on the 24 VAC transformer, which is on the same L1–N leg as the blower, so no detector circuit touches the mains.

**Control power.** L1 → F4 (2 A time-delay) → the 40 VA Class 2 transformer (120 → 24 VAC), the 5 V DIN supply, and the Inkbird. **Class 2** is the NEC's power-limited category (Article 725) for circuits like thermostat wiring: 24 VAC from a transformer that can't deliver enough power to start a fire or give a dangerous shock. Keep its wiring physically separate from the mains wiring in the box.

**Earth.** A star from the PE bar: the cord ground (10 AWG), the heater pipe (10 AWG), the blower frame (14 AWG), the frame, chamber metalwork, DIN rail, heatsinks, transformer frame and the 5 V supply's ground terminal, and one 18 AWG wire to the low-voltage 0 V. Tri-clamp gaskets insulate, so strap across every clamped joint.

### Safety chain

[![24 VAC safety chain: transformer R through E-stop, Honeywell limit, 240 degree thermal fuse, Inkbird main relay, chamber microswitch and airflow switch, then the PERMIT tap, then K2 enable relay, then the contactor coil back to transformer C; opto taps to ESP32 GPIO 33, 34 and 35](/static/coffee-roasting/fluid-bed-roaster/roaster-safety-chain.svg)](/static/coffee-roasting/fluid-bed-roaster/roaster-safety-chain.svg)

From the transformer's R terminal, in series, in this order:

1. **E-stop**, normally closed, twist to release.
2. **Honeywell 2455RM** manual-reset 120 °C limit thermostat on the heater pipe. Once tripped it stays open until you press its reset button.
3. **240 °C thermal fuse** beside it: one-shot, the backup if the thermostat welds.
4. **Inkbird ITC-100RH main relay.** Set it to ON/OFF mode (CtrL = 0), heater action (CF = 2), SV = 330 °C **(est.)**, with a large dF (hysteresis). Its contact is closed below the setpoint and open above it, and also open whenever the Inkbird has no power, so it fails safe. It has its own probe in the elbow and shares nothing with the ESP32. This covers the most likely serious failure, a shorted heater SSR with the firmware unaware. It resets itself when ET falls, so the latching comes from the firmware (below).
5. **Chamber-seated microswitch**: no chamber, no heat.
6. **Dwyer ADPS airflow switch** across the orifice meter: no proven airflow, no heat. Start its setpoint at 0.15–0.20″ WC, about 15–17 SCFM **(derived)**.
7. **PERMIT tap**: an H11AA1 optocoupler here tells the ESP32 that everything above is closed (GPIO 35).
8. **K2**, a small 5 V relay held in only while the ESP32's software keeps toggling a pin (GPIO 26) into a 74HC123 one-shot. If the program hangs, or the pin sticks high or low, the pulses stop and K2 drops within about 0.45 s **(est.)**. It has to be a software-toggled pin; a hardware PWM output would keep toggling through a crash.
9. **K1 contactor coil**, back to the transformer's C terminal. A second optocoupler across the coil tells the ESP32 whether the contactor is energized (GPIO 33).

**Why this order.** The airflow switch is rated only 0.4 A inductive, and the contactor coil draws about 1.25 A for a moment when it pulls in (30 VA at 24 V) **(derived)**. With K2 last, everything upstream closes onto an open circuit and K2 makes the inrush; the airflow switch only ever breaks the 0.27 A holding current, and only in a fault. The third optocoupler (GPIO 34), across the transformer upstream of the chain, gives the zero crossings for the blower.

### Wire gauges

| Run | Gauge | Insulation |
|---|---|---|
| Cord to TB1 and the fuses | 10 AWG | 10/4 SRDT cord; inside the box, 90 °C MTW/THHN or 105 °C UL1015 |
| Heater circuit inside the box | 10 AWG | 90–105 °C |
| Box to roaster, heater | 10/3 SJOOW (H1, H2, ground) | 90 °C cord |
| Last 30 cm at the elements | 14 AWG MG (mica-glass), one pair per element (about 10 A each) | 250–450 °C; ceramic terminal block, non-insulated rings, fiberglass sleeving |
| Box to roaster, blower | 14 AWG; 14/3 SJOOW | 90 °C |
| 24 VAC chain and control primaries | 18 AWG | 90 °C; MG with sleeving for the limit and thermal-fuse leads |

Put ferrules on all stranded wire in screw clamps. The heater circuit is 10 AWG throughout because it sits behind 25 A fuses: general wiring rules cap 12 AWG at 20 A of overcurrent protection, and the pair of elements can draw 19.6 A. Have the electrician confirm.

### ESP32 pins

These match `firmware/fluid-bed-roaster/include/config.h`; change both together. Strapping pins 5 and 15 are used only as chip selects, which sit high at boot anyway.

| From | To | ESP32 GPIO / pin |
|---|---|---|
| MAX31856 #1 (ET, inlet air) CS | 10 kΩ pull-up to 3V3 | 4 |
| MAX31856 #2 (BT) CS | 10 kΩ pull-up (strapping pin; high at boot is its correct level) | 5 |
| MAX31856 #3 (exhaust, optional upgrade) CS | 10 kΩ pull-up (strapping pin) | 15 |
| All MAX31856 SCK | shared SPI clock | 18 |
| All MAX31856 SDO | 10 kΩ pull-up to 3V3, so a missing board reads as a fault, not 0 °C | 19 |
| All MAX31856 SDI | shared SPI data in | 23 |
| MAX31856 VIN / GND | | 3V3 / GND |
| Q1 (PN2222A) base via 1 kΩ, 10 kΩ base to GND; collector to heater SSR1 input −, SSR1 input + to 5 V | heater SSR, off when the pin floats | 25 |
| 74HC123 1B (1A to GND, 1CLR to 3V3, 100 kΩ / 10 µF timing); 1Q via 1 kΩ to Q3 base; Q3 collector to the K2 coil (5 V, 1N4148 flyback) | heater-enable pulse train | 26 |
| Q2 (PN2222A) base via 1 kΩ, 10 kΩ base to 3V3; collector to blower SSR2 input −, SSR2 input + to 5 V | blower SSR, full on when the pin floats | 27 |
| FAULT LED via 330 Ω | on while a fault is latched | 32 |
| H11AA1 across the K1 coil, output with 10 kΩ to 3V3 and 1 µF to GND | LOW = contactor energized | 33 |
| H11AA1 across the 24 VAC supply (zero cross), output with 10 kΩ to 3V3, no capacitor | HIGH pulse at each zero crossing | 34 (input only) |
| H11AA1 at the PERMIT tap, output with 10 kΩ to 3V3 and 1 µF to GND | LOW = chain closed through the airflow switch | 35 (input only) |
| FTDI Friend TX / RX / GND | Artisan link; DTR, RTS and VBUS not wired | 16 (RX2) / 17 (TX2) / GND |
| HDR-15-5 +V through a 1N5819 Schottky diode; −V to GND, bonded to PE once | | 5V / GND |

Each H11AA1 input has a 3.3 kΩ ½ W series resistor (about 10 mA peak). The 5 V rail feeds the SSR inputs, K2, and the ESP32, well under 0.5 A. The heater pin is pulled down and the blower pin pulled **up**, so whenever the ESP32 is resetting, flashing or crashed, the heater is off and the blower runs at full speed. Expect the blower to blip on at every power-up.

## Firmware

Code: [`firmware/fluid-bed-roaster/`](https://github.com/tommyorndorff/extra-ransom/tree/main/firmware/fluid-bed-roaster) (PlatformIO, Arduino framework, pinned to Arduino-ESP32 2.0.14). With the roaster's mains **unplugged** (the blower SSR input floats on while flashing), `pio run -t upload` builds and flashes; `pio device monitor` opens the USB debug console at 115200 baud. Artisan talks on the second serial port through the FTDI Friend, so the console stays free.

Every 250 ms it reads both thermocouples (median of three, with single wild jumps held back until confirmed), runs the safety checks and the state machine, runs the PID if it is on, and sets the outputs. A 100 µs timer interrupt does the burst-firing and phase-firing.

### States

| State | Heater | Blower | Leaves when |
|---|---|---|---|
| IDLE | locked off | as commanded, 0 allowed | `ARM` → PREHEAT. Goes to COOL by itself if anything is still hot. |
| PREHEAT | allowed, under the cap | at least `FAN_MIN` | `CHARGE` → ROAST; `COOL` or `IDLE` → COOL; 20 minutes → COOL |
| ROAST | allowed, under the cap | at least `FAN_MIN` | `COOL` or `IDLE` → COOL; 30 minutes → COOL |
| COOL | off | at least `FAN_COOL` | inlet below 60 °C, BT below 50 °C, and at least 2 minutes since it was last hot → IDLE |
| FAULT | off, K2 released | at least `FAN_COOL` while hot | `RESET`, which clears only faults whose cause has gone |

`FAN_MIN` is 30%, `FAN_MAX` 75% and `FAN_COOL` 60%, all **(est.)**; every fan command is clamped to 30–75% or 0. The soft start raises the fan by at most 25% a second; drops are immediate. `ARM` is refused unless PERMIT is closed, no fault is latched, zero crossings are arriving and both thermocouples are reading. If Artisan goes silent for 10 s while heating, the roaster goes to COOL.

**The heater cap.** The heat actually fired is the lowest of what Artisan or the PID asks for, the fan interlock, and an ET soft limit. The fan interlock allows no heat at or below 40% fan, rising linearly to full heat at 70% (`FAN_MIN_FOR_HEAT` and `FAN_FULL_HEAT`, both **(est.)**). The ET soft limit ramps the cap from 100% at 300 °C to 0 at 330 °C.

**That interlock will need re-setting.** With these numbers the cap is 33% at 50% fan, 50% at 55%, 67% at 60%, 83% at 65% and 100% at 70% **(derived)**. So in the 55–65% band the heater can only reach 50–83% of its power. Worse, the fan-law estimates in [Sizing](#sizing) put the 20–45 SCFM running range at about 27–60% of full speed; if the fan command tracked speed one for one, the cap there would be 0–67%, and below 40% the heater would get nothing. The real relationship between fan command, speed and SCFM comes from the commissioning airflow sweep, and these two numbers must be re-set from it before the first roast.

### Faults

Each latches, turns the heater off that instant and releases K2. All thresholds are **(est.)** starting points in `config.h`.

| Fault | Trips when |
|---|---|
| `TC_INLET`, `TC_BT` (`TC_EXH` if fitted) | three bad readings in a row (0.75 s): open probe, chip fault, outside −20 to 600 °C, or erratic |
| `INLET_OVER` | ET at or above 330 °C |
| `BT_OVER` | BT at or above 250 °C |
| `EXH_OVER` | exhaust at or above 260 °C (only with the third probe) |
| `PERMIT` | the chain opens while heating |
| `K1_NOPULL`, `K1_STUCK` | the contactor disagrees with K2 for more than 1.5 s |
| `SSR_SHORT` | heater at 0 for 30 s with the contactor in, yet ET has risen 20 °C |
| `NO_RISE` | heater at 50% or more for 60 s, yet ET is under 100 °C and has risen less than 30 °C (probe out of the airstream, or an element open) |
| `RESET` | the ESP32 restarted from a watchdog (3 s), crash or brownout |

### Commands

Artisan sends the standard TC4 commands: `READ`, `CHAN`, `UNITS`, `FILT`, `OT1` (heater %, ignored while the firmware PID is on), `OT2`, `IO3` or `DCFAN` (fan %), and `PID;ON`, `PID;OFF`, `PID;SV`, `PID;T` (gains), `PID;CT` (cycle time), `PID;CHAN` and `PID;LIMIT`. The roaster adds `ARM`, `CHARGE`, `COOL`, `IDLE`, `RESET` and `STATUS`. Nothing but replies goes out on the Artisan port, because Artisan reads the next line after `READ` as data.

The reply to `READ` is ambient (the inlet board's cold junction, which is really the enclosure temperature), ET, BT, heater %, fan % and SV, in Artisan's current units:

```
24.8,212.4,151.3,62,55,0.0
```

A reading of `-1` means no trustworthy value.

The USB console takes the same commands plus `help`, `status`, `raw` (raw readings and input pins), `zc` (zero-cross period and pulse width), `heat n`, `fan n`, `pid kp ki kd`, `sv C`, `log on` and `log off` (one CSV line a second), `save` (stores the PID gains; IDLE only, because flash writes pause the interrupts) and `wdtest` (hangs the program on purpose to prove the watchdog; only when cold, in IDLE, or in PREHEAT with no heat asked for).

### Artisan setup

This is the TC4 path, not the Phidget path in [Artisan on Headless Linux](/docs/coffee-roasting/artisan-linux-setup/). The Mac plugs into the FTDI Friend directly, so it sits next to the roaster.

1. **Config → Port → ET/BT tab:** the FTDI Friend's port, `/dev/cu.usbserial-XXXX` (the `cu` one, not `tty`), 115200, 8, N, 1, timeout 0.8.
2. **Config → Device → ET/BT tab:** choose **TC4**. In the Arduino TC4 group set ET Channel 1, BT Channel 2, AT Channel None. Tick **PID Firmware** and **Control**. Filter 10/10/10/10 (this only smooths what Artisan displays; the safety logic doesn't use it).
3. **Config → Device → Extra Devices:** add `+ArduinoTC4_56` (heater and fan curves) and `+ArduinoTC4_78` (SV and ambient). Add `+ArduinoTC4_34` only if you fit the exhaust probe.
4. **Config → Sampling:** 1 s.
5. **Config → Events → Config tab:** rename "Burner" to Heater and "Air" to Fan. In the default-button actions, set each to Serial Command: CHARGE sends `CHARGE`, DROP sends `COOL`, COOL END sends `IDLE`, OFF sends `COOL`.
6. **Events → Sliders tab:** Heater: action Serial Command, command `OT1;{}`, min 0, max 100. Fan: command `IO3;{}`, min 30, max 75 (the firmware's `FAN_MIN` and `FAN_MAX`; it clamps anything outside them). Never put `#` in a command: Artisan treats it as the start of a comment.
7. **Events → Buttons tab:** custom buttons ARM sending `ARM`, COOL sending `COOL`, RESET FLT sending `RESET`.
8. **Control (PID) dialog:** source BT (channel 2) or ET (channel 1); gains, a 1000 ms cycle and the duty limits are sent to the firmware. The SV can be manual, ramp/soak, or follow a background profile with about 10 s of lookahead **(est.)**. The PID's SV is clamped to 300 °C.

A roast then goes: ARM (preheat with the heater slider or PID), CHARGE when the beans go in, DROP when they come out (the roaster drops into COOL), and COOL END once it has cooled. Mark the phase events and export the roast as described in [Logging Roasts to This Site](/docs/coffee-roasting/logging-roasts/). The exact place in Artisan's dialogs for the default-button actions (step 5) is from reading Artisan's source, not from trying it.

## Build steps

### 1. Check the supply

Have an electrician confirm that the outlet you'll use is a genuine four-wire NEMA 14-30R on a 30 A two-pole breaker with 10 AWG copper, whether it is or needs to be GFCI-protected, and that about 28 A on one leg is acceptable for a 15-minute load. If the only outlet is a three-wire 10-30, stop here.

### 2. Buy the uncertain parts first, and measure them

1. **Sight glass:** bore, wall, length, end-seal material, weight, and whether it has tie rods. The cone's top diameter, the hood and the Belleville washers all depend on it.
2. **Heater elements:** resistance (expect about 23–25 Ω each), outside diameter and length. The resistance decides the current and so the fuses and wire; the length decides whether the 18″ nipple can be shortened.
3. **Blower:** the rim discharge dimensions, so the collector shroud can be drawn.
4. **Blower SSR:** read its label and confirm it says instant-on (or random), not zero-cross.
5. **Probes:** check that every probe is ungrounded (sheath to each lead reads open) and how many you have.

### 3. Update the drawings and print the patterns

1. Put the measured numbers into the constants block of `generate_roaster_drawings.py` and re-run it. The flat-pattern radii follow from the cone and hood diameters.
2. Rebuild the tiled PDF with `print_tiles.py` (see [Files](#files)), print at 100% and check the scale bar.

[![Flat patterns at 1:1: the cone as a half-annulus of outer radius 97.3 mm and inner radius 47.5 mm with a 10 mm seam tab, the hood cone half-annulus of radii 97 and 51 mm, strips 315 × 100, 315 × 15 and 158 × 15 mm, the 47 mm screen disc and the 64/35 mm orifice ring, with 3.3 mm rivet holes](/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns.svg)](/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns.svg)

For a 60° cone the flat pattern is exactly a half-annulus: the slant radius equals the diameter. So the cone is a 180° sector with an outer radius of 97.3 mm and an inner radius of 47.5 mm plus a 10 mm seam tab, and the hood cone is 180° with radii of 97 and 51 mm **(derived)**. The strips are 315 × 100 mm (hood cylinder, rolls to 97 mm OD), 315 × 15 mm (cone-top collar) and 158 × 15 mm (cone-bottom collar, rolls to 47 mm OD), each with about 10 mm of lap. The 47 mm screen disc and the 64 mm × 35 mm orifice ring complete the set. Rivet holes are 3.3 mm (a #30 drill for 1/8″ rivets) at about 30 mm pitch.

### 4. Cone module

1. Cut the cone sector from 24 ga 304, roll it, and close the seam with 1/8″ stainless-mandrel rivets at about 30 mm pitch, sealed with copper RTV.
2. Roll the two collars, rivet the 97 mm one inside the 4″ ferrule and the 47 mm one inside the 2″ ferrule, and rivet the cone between them.
3. Tab the 47 mm perforated disc into the bottom collar.
4. Fit the BT bulkhead 28 mm above the throat, square to the wall.

### 5. Hood module and cyclone

1. Roll and rivet the hood cylinder inside its 4″ ferrule, add the 2″ loading port at 45°, then the hood cone and the 51 mm exit collar.
2. Build the cyclone: a 2″ tube entering the can tangentially 45 mm below the lid, riveted with flared tabs and RTV, and a 2″ vortex finder through the middle of the lid reaching 110 mm down.

### 6. Heater

1. Degrease the black-iron nipple and elbow and burn them off outdoors.
2. Roll the stainless shim sleeve, fit the elements in their mica sleeves end to end from 90 mm inside the inlet face, and run the leads back through fiberglass sleeving to the ceramic bushings and the terminal box.
3. Clamp the limit thermostat 40 mm from the inlet face and fit the thermal fuse beside it, out of the airstream, with MG leads and non-insulated rings.
4. Tap the elbow twice for the ET and Inkbird probes and screw in the tri-clamp adapter.
5. Wrap in ceramic blanket (respirator on), then the aluminum jacket and foil tape.

### 7. Print the cold-side parts

Collector shroud and cradle in ASA; silencer, funnel body and cooler ducting in PETG; the orifice-meter spool in ASA with its orifice and taps as drawn.

### 8. Base

Plywood box, aluminum top plate and heat shields. Mount the blower in its cradle, the meter spool, the heater, the elbow and throat, the chamber microswitch where the cone module seats, the ADPS with its tubes to the meter taps, the heater terminal box and the cord.

### 9. Control box

1. DIN rail: fuse holders, contactor, transformer, 5 V supply, terminal blocks and PE bar. Heatsinks on the outside or on a vented wall, fins vertical, bonded to PE.
2. Perfboard: the three H11AA1 optos, the 74HC123 and K2, the transistors, and the ESP32 and MAX31856 boards. Keep Class 2 and low-voltage wiring apart from mains.
3. Wire it to the two drawings and label every terminal. Mount the E-stop in the lid and the Inkbird where you can read it.
4. Bond every metal section to PE and strap across each tri-clamp joint.

### 10. Glass and chamber

Replace the glass's end seals with graphite (or PTFE at the cooler hood end), fit the Belleville washers, and stack the chamber: graphite, orifice ring, graphite, cone module, graphite, glass, PTFE, hood.

### 11. Exhaust and cooler

Run the 3″ duct to a window, and build the cooling box with the perforated pan and the inline fan underneath.

### 12. Flash and connect

Flash the firmware with the mains unplugged, then set up Artisan as above. The first power-up should go straight to the checks below.

## Verify before trusting it

In this order. Each stage adds one source of energy, and nothing goes on to the next until the current one passes. Record the numbers; several thresholds in `config.h` are set from them.

**A. Unpowered checks**

1. **Bonding:** every metal section to the cord's ground pin under 0.1 Ω.
2. **Insulation:** heater leads to ground open (at least 1 MΩ if you have an insulation tester). Record both element resistances.
3. **Probes:** sheath to each lead open on every probe.

**B. Low voltage only (ESP32 on USB, roaster unplugged)**

4. `pio run` builds; flash it; `status` shows both channels.
5. **Thermocouples:** at room temperature all probes agree within 2 °C; in ice water they read 0 ± 2 °C. Unplug a probe: a fault within 1 s. Pull a board: a fault, not 0 °C.
6. **Reset behaviour,** with an LED or scope on each SSR input, over 20 reset, flash and power cycles: the heater input never goes high; the blower input is high whenever the ESP32 is held in reset.
7. **Artisan:** "TC4 initialized" appears, temperatures plot, and slider moves come back on the heater and fan curves.

**C. 24 VAC live, fuses F1–F3 pulled (no heater, no blower)**

8. `zc`: period 8333 ± 50 µs, pulse about 0.3–0.6 ms.
9. **The chain, one device at a time.** With the E-stop pressed or the airflow switch open, PERMIT reads open and `ARM` is refused. Now jumper the airflow switch (for stages C and D only; the blower isn't running yet): `ARM` pulls in K1. Then, with K1 in, each of these must drop it with no help from the ESP32: the E-stop; the limit thermostat warmed with a heat gun (and it must stay open until reset by hand); the Inkbird probe warmed past its setpoint; the Inkbird unplugged; the chamber lifted.
10. **Watchdog:** `ARM`, then `wdtest`. K2 drops within 0.6 s, the ESP32 resets within about 3 s, and it boots into FAULT `RESET`.
11. **Artisan link:** `ARM` from Artisan, then pull the FTDI cable. COOL within 10 s.

**D. Dummy loads** (elements disconnected at TB2, F2 out, F1 and F3 in, airflow switch still jumpered)

12. **Heater SSR:** a 120 V incandescent lamp from TB2-H1 to neutral, with H2 disconnected and taped. Command the fan to 70% so the interlock allows full heat. The lamp is off at boot and reset; 30% gives about 0.3 s on per second; it goes off at once on the E-stop or `COOL`; nothing lights without `ARM`.
13. **Blower SSR:** a 100 W incandescent lamp in place of the blower at TB3-M. It dims smoothly from 30% to 75%, goes to full brightness when the ESP32 is held in reset, and to full when the 24 VAC is removed (no zero crossings).

**E. Real blower, heater fuses out, airflow-switch jumper removed**

14. **Airflow sweep, no beans:** step the fan from 30% to the 75% cap. At each step log the orifice ΔP on a manometer and convert it to SCFM, plus the blower current and the sound level. Check every joint for leaks. This is the table that fixes the fan-to-heat interlock: re-set `FAN_MIN_FOR_HEAT` and `FAN_FULL_HEAT` so full heat needs comfortably more than the minimum loft airflow found in step 15, and confirm `FAN_MIN` is where the motor runs steadily.
15. **Minimum loft airflow, cold:** load 0.5 lb green. Raise the fan 2% every 10 s until the spout is stable (onset), then lower it until the spout collapses (minimum). Repeat three times, then with 1 lb, then with roasted beans. Set the working airflow floor at 1.15 × the collapse flow. With roasted beans, note the highest airflow before beans reach the hood; that is the late-roast fan cap.
16. **Airflow switch:** set it to open below about 15–17 SCFM (0.15–0.20″ ΔP, derived), and check that this is under about 60–70% of the ΔP at the lowest airflow you'll roast at, so it doesn't nuisance-trip. PERMIT must open with the blower off **and** with the exhaust blocked.
17. **Blower SSR heat:** after 30 minutes at 70%, its heatsink base plate is no hotter than 80 °C.

**F. Mains with the heater, interlocks tripped on purpose** (clamp meter on L1 and L2)

18. `ARM` is refused, and heater current stays at 0 A, with each of these in turn: E-stop pressed, blower off, airflow-switch tube pulled, limit thermostat open, chamber lifted.
19. **Heater at 20%, full air:** about 19–20 A in each burst on both legs and 0 A between (this is where the element resistance is confirmed). The E-stop drops K1 under load. Pull the Artisan cable while heating: heat stops within 10 s.
20. **Shorted-SSR test:** close a switch rated for at least 25 A across SSR1 with the heater commanded to 0. `SSR_SHORT` within about 30 s and K1 drops. Then also jumper K2 (as if welded), and confirm the Inkbird or the limit thermostat opens before the housing gets hotter than you're comfortable with.

**G. Full system, no beans** (first heat-up outdoors: binders in the insulation and on the elements burn off)

21. **Dry fire:** blower at about 40 SCFM; heater at 25%, then 50%, then 75%, three minutes each. Keep ET at or below 250 °C in the first session and 300 °C after that, and never run the heater below 18 SCFM. Hold 10 minutes at 250 °C, logging ET against duty and SCFM.
22. **Thirty-minute soak at 250 °C ET.** Pass criteria: both heatsink base plates 80 °C or less; enclosure 50 °C or less (the ambient value in `READ`); no terminal more than 30 °C above room temperature (IR thermometer); plug and cord barely warm; breaker holds; printed meter spool 50 °C or less. Check the jacket, glass and gaskets with the IR thermometer, and map the heater pipe's skin temperature at the limit thermostat: it has to stay well under 120 °C in normal running, and still trip when the airflow stops.
23. **Run-on:** stop the heater and confirm the blower keeps going until ET is below 60 °C and BT below 50 °C, and for at least 2 minutes.
24. **PID on ET:** step SV from 200 to 250 °C. Overshoot under 10 °C, settled within about 2 minutes. Then try a background-follow run.
25. **Over-temperature:** temporarily lower `INLET_TRIP_C` to 260 °C. The fault trips, the heater goes off and the fan holds at `FAN_COOL`. Put it back.

**H. First roasts** (attended, extinguisher in reach)

26. **0.5 lb first.** Preheat to ET 200 °C, rising no faster than about 40 °C/min to spare the glass. Targets **(est.)**: yellow at about 4:30, first crack at about 8:00, drop at BT 225 °C (437 °F) around 10:00. Step the airflow down through the roast following the [phase table](#airflow-and-how-it-falls-through-the-roast).
27. Afterwards inspect the glass, gaskets, cyclone and BT trace. Then step up to 0.75 lb, then 1 lb.

## Safety

This is a 240 V, 4.7 kW, 28 A appliance that heats a pound of combustible material in a glass tube with a blower behind it. It can start a fire, and none of it is listed equipment.

- **Never leave it unattended,** not even for a minute during cool-down. Keep an ABC extinguisher within reach, run it on a non-combustible surface away from cabinets and curtains, and empty the cyclone after every roast.
- **In a fire:** press the E-stop (it cuts the heater), then **pull the plug or switch off the breaker**. The E-stop does not stop the blower, and the firmware deliberately holds the blower at 60% or more while anything is hot, so pulling power is the only way to stop it feeding air to the fire. Leave the chamber closed; don't lift the glass or open the loading port. Know where the breaker is before the first roast; the optional main disconnect is the upgrade that makes this a switch instead of a plug.
- **Ventilation and smoke:** duct the exhaust outdoors. The whole air path is under positive pressure, so every leak blows smoke into the room; keep the joints sealed. A pound of coffee makes far more smoke than the SR800. Fit a CO alarm in the room.
- **Glass:** preheat no faster than about 40 °C/min, charge at ET 200 °C or less, tighten the clamps and tie rods evenly with the Belleville washers in place, and set the hot module down only on wood or ceramic fiber, never on metal, stone or anything wet. Keep a steel drip tray under the chamber and wear safety glasses. The glass runs near the 229 °C often quoted for annealed borosilicate, so treat it as a wear item and replace it if it chips or crazes.
- **Hot parts:** the lifted module (about 4 kg) is at roasting temperature, the elbow and jacket stay hot long after a roast, and the throat blows hot air while the blower runs on. Wear heat-resistant gloves when dumping and label the hot surfaces.
- **Electrical:** all mains terminals inside a grounded steel box, with the heater's ceramic block covered. Four-wire 14-30 only. Unplug before opening the box or reaching into the base: the plug is the only disconnect. Flash the firmware with the mains unplugged, because the blower runs at full while the ESP32 is being flashed.
- **The firmware is not the safety system.** The E-stop, limit thermostat, thermal fuse, Inkbird, chamber switch and airflow switch drop the contactor without it. The one residual case is a welded contactor **and** a shorted SSR together; only you and the plug catch that.
- **Ceramic fiber:** wear a respirator when cutting it and keep it encapsulated in foil.
- **Zinc:** black iron only in the heater path, never galvanized fittings.
- **Noise:** a vacuum motor is loud; wear hearing protection for long sessions.
- **Have an electrician check:** that the outlet is a real four-wire 14-30R on a 30 A two-pole breaker with 10 AWG copper; whether GFCI protection is required where you'll use it (if it is, don't add Y-capacitors or MOVs to ground; the SSR's leakage is line to line, so a GFCI won't see it); that about 28 A on L1 is acceptable for the roast's duration; the internal fusing and wire sizes, especially 12 AWG on the 25 A heater fuses; the separation of Class 2 and mains wiring; and the frame bonding. Fuses inside the unit protect its own wiring and don't replace the branch breaker. Check whether a home-built 240 V appliance matters for your homeowner's insurance.

## Open questions

- **Nothing is built.** Every fit, airflow, temperature and threshold on this page is calculated or estimated.
- **Sight glass:** bore, wall thickness, tie rods, seal material and true pressure rating (3 bar on one listing, 6–10 bar on another) are unconfirmed until it arrives. The cone top, hood and drawings assume a 97 mm bore and 9 mm wall.
- **Element resistance and size:** 24.4 Ω is inferred from a 220 V nameplate, not measured. It decides 4.7 kW at 19.6 A versus 3.96 kW at 16.5 A. Their length decides whether the heater pipe has to be 18″ (the drawings and BOM assume 100 mm per element and an 18″ nipple). Their pressure drop is unknown.
- **Spouted-bed theory versus coffee:** whether Mathur–Gishler and Wen–Yu hold for coffee in a 60° cone, how high the fountain really goes, and how wide the working airflow window is. Steps 14–15 of the checks settle this.
- **Fan-to-heat interlock:** `FAN_MIN_FOR_HEAT` 40% and `FAN_FULL_HEAT` 70% cap heat at about 50–83% at 55–65% fan, and at 0–67% across the 27–60% speed range the fan laws predict for this blower. They must be re-set from the airflow sweep. The fan command's mapping to motor speed is a linear firing-delay guess.
- **Hardware fail-safe versus `FAN_MAX`:** when the ESP32 resets or the zero crossings stop, the blower runs at 100%, not the 75% cap. At full speed it may blow a light, roasted bed into the hood or the cyclone. If the loft test shows that, fit the 4-mesh bean stop at the hood exit.
- **Airflow-switch pressure:** both of the ADPS's ports sit at blower pressure. If the exhaust is blocked with the blower at full, that pressure approaches the blower's 84″ sealed rating **(stated)**, above the 40″ maximum operating pressure given in the ADPS series datasheet. Check the ADPS-04's own limit when it arrives.
- **Blower during dumping:** COOL holds the blower at 60% (`FAN_COOL`) for at least two minutes and until things are cool, so with the chamber lifted the throat blows a strong jet of hot air. The mechanical design assumed about 30% while pouring. Either lower `FAN_COOL` once the run-on has been measured, or pour with the jet aimed away. Unplugging the BT lead during the pour will latch a `TC_BT` fault that needs `RESET` afterwards; a long enough lead avoids that.
- **Cyclone:** how much chaff a 1 gal can catches is untested. A stainless-scourer final filter may be needed.
- **PID gains and every trip threshold** (330 °C ET, 250 °C BT, 300 °C soft limit, the SSR-short and no-rise windows, the Inkbird's 330 °C setpoint, the 120 °C limit thermostat's placement) are guesses to be confirmed on the bench.
- **Artisan:** a TC4 main device together with Phidget extra devices is untested. So is whether the DevKit resets when Artisan opens its port (only matters in single-port mode), and the exact dialog where the default-button actions live.
- **Probes:** whether the existing probes are grounded, and how many there are. The equipment list names one; this needs two on the ESP32.
- **Parts to check on arrival:** the RM1B's label (instant-on, not zero-cross), the HS-60-10's fit on it, and whether the White-Rodgers 90-244S1 is still made.
- **Electrical values not confirmed:** the transformer's phase shift (`ZC_OFFSET_US`), the 74HC123 timing (about 0.45 s), the MAX31856's input protection and conversion time, the heatsinks' performance in your enclosure.
- **Wire sizing at 19.6 A:** see [Wire gauges](#wire-gauges).
- **Cooling times** for the tray and in the chamber are estimates.
- **Forum attributions** in the comparison table rest partly on search excerpts.

## Sources

- **Bean bed and fluidization:** green and roasted coffee densities from a SciELO paper and patent figures ([SciELO](https://www.scielo.br/j/aabc/a/F44XMrhpdQtMbjCySbg3pBM/?format=html)); minimum fluidization velocity in a 1 kg fluid-bed coffee roaster, AIP Conference Proceedings, doi 10.1063/1.5098287 ([library record](https://doi.org/10.1063/1.5098287)). The Wen–Yu, Mathur–Gishler and McNab correlations and Olazar's cone guidance are the standard ones from the fluidization and spouted-bed literature.
- **Small fluid-bed build with specific power:** Tije & Jan's "tiny cheap fluid bed roaster" ([blog](http://kostverlorenvaart.blogspot.com/2016/08/tiny-cheap-fluid-bed-roaster-by-tije.html) ([archive](https://web.archive.org/web/2024/http://kostverlorenvaart.blogspot.com/2016/08/tiny-cheap-fluid-bed-roaster-by-tije.html))).
- **Blower:** Ametek Lamb 116336-01 product bulletin ([PDF](http://www.electricmotorwarehouse.com/content/Ametek/116336-01.pdf) ([archive](https://web.archive.org/web/2024/http://www.electricmotorwarehouse.com/content/Ametek/116336-01.pdf))); 116472 bulletin for the upgrade blower ([PDF](https://cdn.shopify.com/s/files/1/0699/9733/0745/files/116472.pdf)).
- **Heater elements:** Master Appliance HG/VT-D product sheet ([PDF](https://images.toolsid.com/master-appliance/items/pdf/30083-product-information.pdf)) and VT-751D brochure ([PDF](https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/MasterVT-751D_Brochure.pdf)). Air-heater minimum airflow for comparison: Leister LHS 21L (product page ([archive](https://web.archive.org/web/2024/https://www.leister.com/en-us/product/LHS-21L-Premium))).
- **SSRs, contactor and limit:** Gefran GQ spec sheet ([PDF](https://cdn.automationdirect.com/static/specs/gqrelays.pdf) ([archive](https://web.archive.org/web/2024/https://cdn.automationdirect.com/static/specs/gqrelays.pdf))); Carlo Gavazzi RM1A/RM1B datasheet ([PDF](https://www.gavazziautomation.com/fileadmin/images/PIM/DATASHEET/ENG/RM1A.pdf) ([archive](https://web.archive.org/web/2024/https://www.gavazziautomation.com/fileadmin/images/PIM/DATASHEET/ENG/RM1A.pdf))); Emerson 90-244 to 90-249 contactor catalog (PDF); Inkbird ITC-100 manual ([PDF](https://cdn.shopify.com/s/files/1/0236/7897/files/Inkbird_ITC100_Manual.pdf) ([archive](https://web.archive.org/web/2024/https://cdn.shopify.com/s/files/1/0236/7897/files/Inkbird_ITC100_Manual.pdf))).
- **Sensors:** Dwyer ADPS series datasheet ([PDF](https://assets.rs-online.com/v1699058648/Datasheets/89fb7c2b55f67846bab4a42c6a613036.pdf)); AutomationDirect ProSense probe price and spec sheet ([PDF](https://cdn.automationdirect.com/static/specs/psthermoprobelwt.pdf) ([archive](https://web.archive.org/web/2024/https://cdn.automationdirect.com/static/specs/psthermoprobelwt.pdf))); PTFE ferrule temperature rating from Evolution Sensors ([product page](https://evosensors.com/products/ptfe-ferrule-for-1-8-diameter-rtd-and-thermocouple-probe-compression-fittings) ([archive](https://web.archive.org/web/2024/https://evosensors.com/products/ptfe-ferrule-for-1-8-diameter-rtd-and-thermocouple-probe-compression-fittings))).
- **Sight-glass wall:** a reviewer of a similar 4″ unit reported a wall "over 9 mm" ([product page](https://shop.distillery-equipment.com/products/4-tri-clamp-sight-glass-with-safer-protected-temp-resist-borosilicate-glass) ([archive](https://web.archive.org/web/2024/https://shop.distillery-equipment.com/products/4-tri-clamp-sight-glass-with-safer-protected-temp-resist-borosilicate-glass))).
- **Artisan and the TC4 protocol:** Artisan's device docs for the Arduino TC4 ([docs](https://docs.artisan.tools/desktop/devices/arduino)) and PID ([docs](https://docs.artisan.tools/desktop/devices/pid)); Artisan's PID control blog post ([post](https://artisan.tools/blog/2016-11-24-pid-control/)); the TC4 command list ([commands.txt](https://github.com/greencardigan/TC4-shield/blob/master/applications/Artisan/aArtisan/trunk/src/aArtisan/commands.txt) ([archive](https://web.archive.org/web/2024/https://github.com/greencardigan/TC4-shield/blob/master/applications/Artisan/aArtisan/trunk/src/aArtisan/commands.txt))); and Artisan's source ([GitHub](https://github.com/artisan-roaster-scope/artisan) ([archive](https://web.archive.org/web/2024/https://github.com/artisan-roaster-scope/artisan))), whose `comm.py`, `pid_control.py` and `devices.py` give the exact command strings, `READ` parsing and serial defaults that the docs don't spell out.
- **Comparison builds:** the forum threads, blog posts and news items linked in [How this compares with real builds](#how-this-compares-with-real-builds).
- **This site:** the [Honduras roast log](/docs/coffee-roasting/2026-07-05-honduras-finca-el-conejo-catuai-organic/) (SR800 batch size, timings, the chaff note) and the [equipment list](/docs/coffee-roasting/) (existing probe size and fittings).

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, derived, est.]
  generators:
    - public/static/coffee-roasting/fluid-bed-roaster/generate_roaster_drawings.py
  firmware:
    - firmware/fluid-bed-roaster/ (include/config.h holds every pin and threshold)
  print:
    - tools/woodworking/print_tiles.py public/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns.svg --ppi 76.2 --grid
  sources:
    - mechanical design report (airflow and thermal sizing, air path, probes, build sequence, commissioning, hazards), 2026-12
    - controller design report (Artisan TC4 setup, switching, sensors, safety architecture, wiring, verify checklist), 2026-12
    - verified bill of materials, prices checked 2026-12-09 (dagger = listing confirmed from search results only)
    - Ametek Lamb 116336-01 bulletin; Master Appliance 30084 product sheet; Gefran GQ, Carlo Gavazzi RM1A/RM1B, Emerson 90-244, Inkbird ITC-100 and Dwyer ADPS documents (see Sources)
  notes: |
    (stated) = from a source or a part's datasheet. (derived) = calculated here or by the generator from its constants.
    (est.) = judgement, or a placeholder until the part is in hand and measured.
    Lean build: 116336-01 blower in a printed shroud capped at FAN_MAX 75%; two 30084 elements in parallel on 240 V (~24.4 ohm each, inferred);
    2 in sch-40 black-iron heater pipe with one 2 in NPT x tri-clamp adapter at the throat; Gefran GQ-50-60 heater SSR; Gavazzi RM1B23D25 blower SSR;
    one 24 VAC chain (E-stop, Honeywell 2455RM, 240 C fuse, Inkbird main relay, chamber switch, ADPS-04-2-N, PERMIT tap, K2, K1 coil).
    Pin numbers and thresholds must agree between this page, firmware/fluid-bed-roaster/include/config.h and the wiring/safety-chain SVGs.
-->
