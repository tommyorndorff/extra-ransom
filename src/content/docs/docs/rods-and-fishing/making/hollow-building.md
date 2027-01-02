---
title: Hollow Building
sidebar:
  order: 40
---

Strategies, and eventually tools and jigs, for hollowing split-cane strips
before the glue-up: how thin the walls can go, where the cane has to stay
solid, and how to cut the cavity. It's written for the
[10′ tightline](/docs/rods-and-fishing/making/builds/004-bamboo-tightline-rod/)
and the [11′ trout spey](/docs/rods-and-fishing/making/builds/005-bamboo-trout-spey-rod/)
(since replaced by a [lighter 10′6″ rod](/docs/rods-and-fishing/making/builds/006-bamboo-2-3wt-trout-spey-rod/)),
the two spliced rods it was worked out for. The tapers themselves are developed
in [CaneDNA](https://canedna.extra-ransom.net/), not here.

> **Status: stub.** The wall geometry is worked out; the technique and
> tools are not written yet, and I haven't cut a hollow strip. Tags:
> **(derived)** worked out here; **(prototype)** from a machine-drafted
> starting design for the two rods; **(unverified)** an attribution I
> haven't opened.

## Wall geometry

Each of a hex rod's six strips has an equilateral-triangle section. Its
height is **h = F2F ÷ 2** (F2F is the rod's flat-to-flat diameter). If the
cavity is a smaller triangle with a **uniform wall *w*** on all three sides:

- the cavity's height is **h − 3*w***, so the wall has to stay under
  **h ÷ 3** or there is no cavity at all;
- the share of the cane removed is **(1 − 3*w* ÷ h)²**;
- to remove a share *f*, the wall is ***w* = (h ÷ 3)(1 − √*f*)**.

**(derived)**. If the cavity isn't a similar triangle (say a flat-bottomed
cut from the pith side, with a different wall on each face), the numbers
change, so fix the method before using them.

**Share of the cane removed, by wall and F2F:**

| Wall | 0.20″ | 0.25″ | 0.30″ | 0.35″ | 0.40″ | 0.45″ |
|---|---:|---:|---:|---:|---:|---:|
| 0.030″ | 1% | 8% | 16% | 24% | 30% | 36% |
| 0.040″ | none | 0% | 4% | 10% | 16% | 22% |
| 0.050″ | none | none | none | 2% | 6% | 11% |

**Wall that removes a given share:**

| Share removed | 0.20″ | 0.25″ | 0.30″ | 0.35″ | 0.40″ | 0.45″ |
|---|---:|---:|---:|---:|---:|---:|
| 10% | 0.023″ | 0.028″ | 0.034″ | 0.040″ | 0.046″ | 0.051″ |
| 20% | 0.018″ | 0.023″ | 0.028″ | 0.032″ | 0.037″ | 0.041″ |
| 30% | 0.015″ | 0.019″ | 0.023″ | 0.026″ | 0.030″ | 0.034″ |
| 40% | 0.012″ | 0.015″ | 0.018″ | 0.021″ | 0.025″ | 0.028″ |

(Column heads are F2F at the station.) Two things follow **(derived)**:

- **Hollowing only pays near the butt.** At 0.30″ F2F and a 0.040″ wall, only
  4% of the cane goes. A uniform wall under 0.030″ is what removes a
  quarter of it, which is thin for a spey rod.
- **The prototypes' walls leave no cavity.** The tightline's 0.048–0.052″
  walls at 0.174–0.226″ F2F (limit 0.029–0.038″), and the spey's
  0.060–0.075″ walls (limits 0.026–0.070″), exceed h ÷ 3 wherever they
  apply. Either "wall" means something else in that method, or the
  numbers must come down. The prototype's claim that hollowing takes
  25–30% off the blank's weight **(unverified)** can't be checked until
  that's settled.

## Where the cane stays solid

From the two prototypes, tagged **(prototype)** unless marked:

| Zone | Rule |
|---|---|
| Tips | Solid. Too thin to hollow safely (the tightline's is under 0.155″ F2F) |
| Splices | Solid under the whole bevel, with a dam beyond each end: **3.5″** or more on the tightline, **4–6″** on the spey (the spey's work out to 5.4″ and 5.8″ **(derived)**) |
| Grip and reel seat | Solid under both |
| Long hollow stretches | Scalloped dams every 3–4″ (Powell-style, in the spey's mid) |
| Minimum wall | Not under 0.055″ on the spey rod: the glue lines have to resist twist |
| The Bob Clay advice of 4–6″ of solid beyond a splice | **(unverified)** |

## Tools and jigs, to design

Nothing is designed yet. The process needs:

- a way to cut a cavity of **controlled depth** along a strip, tied to the
  station it's at, since the wall changes with the taper;
- a way to leave **dams** at set stations, and to scallop them;
- a **wall gauge**, to check a strip against the schedule before glue-up;
- a way to keep the hollowed strips **aligned** when they are glued, so the
  dams meet.

Open questions:

- What does "wall" mean: the uniform offset used above, or something else?
- Is a cavity cut once to a depth schedule, or stepped?
- Can the dams be cut with the same tool, or by hand?
- Do the hollow zones need a test strip each before good cane is cut?

Jigs that already exist: the [adjustable scarf jig](/docs/woodworking/shop/scarf-jig/)
and the [splice jig](/docs/woodworking/shop/splice-jig/) prototype, which
cut the splice bevels the dams protect.

## Related

- [Morgan Hand Mill](/docs/rods-and-fishing/making/morgan-hand-mill/): the
  planing side of the build.
- [Rod Tapers & Tools](/docs/rods-and-fishing/making/tapers/): taper
  libraries and design software.
