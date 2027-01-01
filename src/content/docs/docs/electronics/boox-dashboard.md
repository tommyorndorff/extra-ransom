---
title: 'Boox Countertop Dashboard: Weather, Calendar and One Stock'
date: 2027-01-01T00:00:00.000Z
draft: true
sidebar:
  order: 7
---

A Boox Note Air 3 C, a 10.3″ color e-ink Android tablet, turned into a family display for the kitchen counter. It shows today's weather, the family calendar for today and the next four days, and one stock's last closing price. The tablet sits landscape in a small cherry frame that leans back on two feet, with the charging cord running out behind.

There are three parts: the tablet running a full-screen browser, a small Cloudflare Worker that gathers the data and serves the page, and the frame.

> **Status (2027-01-01):** designed, not yet built. The worker passes its tests and runs on my computer with invented data, and the frame's drawing script passes its fit checks. Nothing has run on the tablet, read a real calendar or been cut from wood. Do [the tablet tests](#test-the-tablet-first) before buying lumber. See [Open questions](#open-questions).

> **On hold, and the data setup will change.** I don't want calendar events reachable from the public internet, so don't turn on Public Calendar or deploy the Cloudflare Worker described below. The plan is to run the same dashboard on the home Linux server, reachable only from the home network, and have it read iCloud over CalDAV with an app-specific password. That version isn't written yet. The screen design, most of the calendar code and the frame carry over.

[![The dashboard on a normal day: large date, 34 degrees and partly cloudy at the top; four events today in a wide column; the next four days in narrow columns with weather icons and events; a stock price with a small line chart along the bottom](/static/electronics/boox-dashboard-normal.png)](/static/electronics/boox-dashboard-normal.png)

*Everything in the screenshots is invented: the weather, the events and the stock price.*

## How it works

1. Every 15 minutes the worker fetches whatever is due and stores it.
2. The tablet asks the worker for new data every 15 minutes and redraws only if something changed.
3. If a source fails, the last good data stays up with an "as of" time.

| Block | Source | Updated |
|---|---|---|
| Weather | [Open-Meteo](https://open-meteo.com/), no key needed | every 30 minutes |
| Weather alerts | US National Weather Service | every 15 minutes |
| Calendar | iCloud public calendar links, up to six | every 15 minutes |
| Stock | [Twelve Data](https://twelvedata.com/), free key | once, after the market closes |

There is no clock, because it would make the screen redraw every minute. The page flashes black and white every six hours to clear ghosting, the faint leftovers of earlier images.

Code: [`workers/wall-dashboard/`](https://github.com/tommyorndorff/extra-ransom/tree/main/workers/wall-dashboard).

## Test the tablet first

These four answers decide whether the project works and what size the frame is. None of them needs any wood.

1. **Can it stay awake?** Look in the power settings for a "Never" option under auto-sleep. Sources disagree: the [Glance](https://github.com/ype/Glance) dashboard, written for an older Boox, says to choose "Never", while one forum post reports a one-hour maximum. If "Never" is missing, try Android's "Stay awake" developer option, which works while charging. I haven't confirmed that Boox includes it.
2. **Does the browser come back?** Set up the [kiosk browser](#set-up-the-tablet), restart the tablet, and check that the page opens by itself without asking for the token link again. I found no report of anyone running this browser on a Boox.
3. **What are the real sizes?** Measure from the edge of the glass to the lit screen on all four sides, the position of the USB-C port and power button, and the charging plug.
4. **How fast does the battery drop?** Note the percentage, leave the dashboard up unplugged for a few hours, and note it again. That sets the [charging schedule](#power-and-battery).

## The screen

Today's events get the widest column and the largest type. The next four days are narrower, each with its own weather. Colored bars show which calendar an event came from, with a key at the bottom. Choose colors that also differ in darkness, because this screen's color is muted.

When a day is too full, the type shrinks, and then the rest becomes "+6 more". Events already over are dropped first. A weather alert appears as a black strip.

[![The same screen on a very busy day: a black Winter Storm Warning strip under the weather, today's events on single lines, and "+ more" counts where days overflow](/static/electronics/boox-dashboard-busy.png)](/static/electronics/boox-dashboard-busy.png)

By estimate, today's column should read from across a kitchen, but the smallest text in the narrow columns won't at 8 feet.

## The frame

Cherry, mitered, with two splines in each corner. There is no glass, since the tablet's own front is flat. The tablet sits with its wide bezel at the bottom, which puts the USB-C port at the bottom and the power button on the left, near the bottom.

**(stated)** is from Onyx, **(derived)** is calculated, **(chosen)** is mine, and **(est.)** is a guess until the tablet is measured.

[![Front of the frame: 12 by 9 15/16 inches overall with an 8 1/2 by 6 7/16 inch opening, standing on two feet](/static/electronics/boox-frame-front.svg?v=20270101)](/static/electronics/boox-frame-front.svg?v=20270101)

[![Side section of the frame leaning back 15 degrees on its foot, with enlarged details of the bottom rail at the plug and at a ledge block](/static/electronics/boox-frame-section.svg?v=20270101)](/static/electronics/boox-frame-section.svg?v=20270101)

### Numbers

| Item | Size | Tag |
|---|---|---|
| Tablet | 226 × 193 × 5.8 mm, 430 g | (stated) |
| Lit screen | 210 × 157.5 mm | (derived) from 2480 × 1860 pixels at 300 per inch |
| Bezels | 8 mm top and sides, 27.5 mm bottom | (est.) |
| Frame, outside | 12″ × 9 15/16″ × 1 1/16″ | (chosen) |
| Opening | 8½″ × 6 7/16″ | (chosen) |
| Bezel showing around the screen | about ⅛″ | (derived) |
| Lip over the tablet | 0.20″ at the sides and top, 0.96″ at the bottom | (derived) |
| Air gap behind the tablet | 0.29″ | (derived) |
| Lean | 15° | (chosen) |
| Standing height and depth | 10½″ × 8½″ | (derived), (chosen) |
| Weight with the tablet | 2.8 lb | (est.) |
| Push at the top edge that tips it | about 1.2 lb forward, 1.1 lb back | (derived) from the est. weights |

If the bezels are 2 mm off my guess, the wood still doesn't cover any of the lit screen, but the border looks uneven. At the sides that leaves only 0.026″ to spare, so cut the opening's width accurately.

### Cut list

| Qty | Part | Thick × wide × long | Stock |
|---|---|---|---|
| 2 | Rails (top, bottom) | 1 1/16″ × 1¾″ × 12″ long point | cherry |
| 2 | Stiles (sides) | 1 1/16″ × 1¾″ × 9 15/16″ long point | cherry |
| 2 | Feet | 1 1/16″ × 1⅜″ × 8½″ | cherry |
| 2 | Ledge blocks | 5/16″ × 9/16″ × 1½″ | cherry offcut |
| 4 | Turn buttons | ¼″ × ⅜″ × 1¼″ | cherry offcut |
| 8 | Splines | ⅛″ × 1⅛″ × 2¼″ triangle, trimmed flush later | walnut or cherry |
| 1 | Back panel | ¼″ × 9 7/16″ × 8 3/16″, two bottom corners notched ¼″ × 13/16″, then bevelled ¼″ | plywood |

One 5/4 cherry board, 6″ × 30″ (1.6 board feet), makes all the cherry parts.

[![Dimensioned parts: rail profiles, bottom rail pocket, foot, back panel, spline and turn button](/static/electronics/boox-frame-parts.svg?v=20270101)](/static/electronics/boox-frame-parts.svg?v=20270101)

[![Back of the frame: vented plywood panel held by four turn buttons, a finger hole at the lower right and the cord leaving at the bottom center](/static/electronics/boox-frame-back.svg?v=20270101)](/static/electronics/boox-frame-back.svg?v=20270101)

### Build steps

1. Measure the bezels, port, power button and plug. Put them in the constants at the top of [`boox_frame_drawings.py`](https://github.com/tommyorndorff/extra-ransom/blob/main/tools/woodworking/boox_frame_drawings.py) and run it again. It stops with a message if something no longer fits.
2. Mill the cherry to 1 1/16″ and cut both rabbets in all four frame pieces.
3. Miter and glue the frame. When it's dry, cut the corner slots and glue in the splines.
4. Lay the frame face down and fill the opening with a block level with its back, so the router can't tip. Using an edge guide, rout the pocket in the bottom rail in shallow passes with a ½″ bit, then the plug channel where your port is.
5. Cut the back panel to fit. Its bottom corners get a notch and then a ¼″ bevel, which clears the round corners the router leaves. With it in place, bore the 1¼″ finger hole through the panel and into the stile, stopping ¾″ below the back face. Try this in scrap first, and check that your finger reaches the button.
6. Drill the twelve ½″ vents and cut the cord notch.
7. Glue in the ledge blocks. They carry the tablet, so its weight never rests on the plug.
8. Saw the two feet, notches included. From below, drill each for one #8 × 1½″ brass screw, square to the notch: a counterbore ⅜″ wide and ¼″ deep, then a clearance hole. Drill a pilot hole in the frame too, because the screw crosses the glued miter.
9. Apply finish and let it cure fully. Stick 1 mm felt to the lip, the sides and the ledges, but not across the finger hole. Add the soft foam corner pads, the turn buttons (#6 × ¾″ brass screws) and non-slip dots under the feet.
10. Plug in the tablet, set it in from behind, and close the back.

Don't use magnets anywhere in the frame. The tablet has a magnetic sensor for its folio cover, so a magnet might put it to sleep.

## Set up the data

The worker's [README](https://github.com/tommyorndorff/extra-ransom/blob/main/workers/wall-dashboard/README.md) has every command. In short:

1. **See it first.** `npm install` and `npm run sample` in `workers/wall-dashboard/` show the page with invented data. This needs no accounts.
2. **Publish the calendar.** In the iPhone's Calendar app, turn on Public Calendar for the one you want and copy its link.
3. **Get a free Twelve Data key,** and put your ticker in `wrangler.toml`. `VTI` is a placeholder.
4. **Store the secrets and deploy.** The secrets are the calendar links, stock key, location and a long random access token.
5. **Open the token link once on the tablet.** The tablet gets a cookie that lets it in from then on. Anyone without it sees "Not available."

> **Anyone who has an iCloud public calendar's link can read that whole calendar,** including places and notes, without signing in. The worker keeps the link secret and stores only titles and times, but publish a calendar with nothing sensitive in it. Turning Public Calendar off stops the sharing.

## Set up the tablet

I haven't tried these on the tablet, and setting names may differ.

1. Set auto-sleep and auto power-off to "Never", if they allow it.
2. Install [Fully Kiosk Browser](https://www.fully-kiosk.com/en/) from Google Play. Its paid version is a one-time US$10.99 plus tax, as listed when I checked in January 2027. See whether the free one is enough first.
3. Open the token link in it once, then set the start page to `https://www.extra-ransom.net/api/wall/`.
4. Turn on its settings for keeping the screen on, starting after a reboot and full screen.
5. Turn off Boox's App Freeze for it, or the tablet may stop it in the background.
6. Lock the rotation to landscape with the USB-C port at the bottom.
7. Start with the clearest refresh mode, not the fastest.
8. Set the front light low. Without it, this color screen is noticeably darker than a black-and-white e-reader.

## Power and battery

Tablets left plugged in all the time have been known to swell after a year or two, and I found no setting on this Boox that limits charging. This routine is my judgment, not a published standard:

- Put the charger on a smart plug or timer and charge in short daytime windows, aiming to stay between about 40% and 80%.
- Don't charge it overnight or while nobody is home.
- Once a month, take off the back and look. If the tablet rocks on a flat table, or its back or screen is lifting, stop using and charging it, and take it to a battery recycler.
- Keep the vents clear, and keep the frame out of direct sun and away from the stove.

## Parts

| Part | Qty | Notes |
|---|---|---|
| Boox Note Air 3 C | 1 | Already have it. |
| 5/4 cherry, 6″ × 30″ | 1 | Planed to 1 1/16″. |
| ¼″ plywood, about 10″ × 9″ | 1 | Often runs thin. If so, shim the turn buttons. |
| Right-angle USB-C cable | 1 | The cord must leave straight back. The channel assumes a plug 12.5 mm wide that stands 10 mm below the tablet's edge. Buy and measure it before routing. |
| USB charger, 5 V, 3 A | 1 | |
| Smart plug or timer | 1 | |
| Adhesive felt, 1 mm | small sheet | |
| Very soft foam, ⅜″ thick | four 1″ squares | It must squash easily to 0.29″. Stiff foam would press on the tablet. |
| Brass screws, #8 × 1½″ | 2 | Feet. |
| Brass round-head screws, #6 × ¾″ | 4 | Turn buttons. |
| Non-slip dots | 4 | |

## Open questions

- **Will the tablet stay awake,** and will the browser restart by itself? If not, the project needs a different app.
- **Real bezels, port, button and plug.** The plug is the least certain fit.
- **Will a big calendar fit the free plan?** Cloudflare's free plan allows 10 ms of processor time per run. A made-up 2,000-event calendar took 5–6 ms on my computer, but about 25 ms on the first run. Check the logs after the first day.
- **A real iCloud calendar and a real stock key** haven't been tried.
- **Can a finger reach the power button** through the hole? Try it in scrap.
- **Is it steady enough?** A push of a little over 1 lb at the top tips it, and that ignores any pull from the cord. Longer feet would help.
- **Color and reading distance** on the real screen.

## Sources

- Tablet: [Onyx's specifications](https://onyxboox.com/boox_noteair3c) ([archive](https://web.archive.org/web/2024/https://onyxboox.com/boox_noteair3c)); reviews by [eWritable](https://ewritable.net/brands/boox/tablets/boox-note-air3-c/) ([archive](https://web.archive.org/web/2024/https://ewritable.net/brands/boox/tablets/boox-note-air3-c/)) (ports, button, bezels), [AndroidGuys](https://androidguys.com/reviews/boox-note-air-3c/) ([archive](https://web.archive.org/web/2024/https://androidguys.com/reviews/boox-note-air-3c/)) and [Notebookcheck](https://www.notebookcheck.net/Onyx-Boox-Note-Air-3-C-review-E-Ink-tablet-with-color-display-stylus-support-and-Android.770108.0.html) ([archive](https://web.archive.org/web/2024/https://www.notebookcheck.net/Onyx-Boox-Note-Air-3-C-review-E-Ink-tablet-with-color-display-stylus-support-and-Android.770108.0.html)) (color and front light); [Boox's screen care tips](https://shop.boox.com/blogs/news/protect-your-boox-e-ink-screen-care-tips) ([archive](https://web.archive.org/web/2024/https://shop.boox.com/blogs/news/protect-your-boox-e-ink-screen-care-tips)).
- Other dashboards: [Glance](https://github.com/ype/Glance) for a Boox, and [MagInkDash](https://github.com/speedyg0nz/MagInkDash) ([archive](https://web.archive.org/web/2024/https://github.com/speedyg0nz/MagInkDash)) for a Raspberry Pi and an e-ink panel.
- Battery swelling: [openHAB forum thread](https://community.openhab.org/t/bloated-battery-in-tablet-fire-hazard/145821) ([archive](https://web.archive.org/web/2024/https://community.openhab.org/t/bloated-battery-in-tablet-fire-hazard/145821)) about other brands of wall tablet.
- Data: [Open-Meteo terms](https://open-meteo.com/en/terms) ([archive](https://web.archive.org/web/2024/https://open-meteo.com/en/terms)), [National Weather Service API](https://www.weather.gov/documentation/services-web-api) ([archive](https://web.archive.org/web/2024/https://www.weather.gov/documentation/services-web-api)), [Twelve Data plans](https://twelvedata.com/pricing) ([archive](https://web.archive.org/web/2024/https://twelvedata.com/pricing)), [Apple on sharing a calendar](https://support.apple.com/guide/icloud/share-a-calendar-mm6b1a9479/icloud) ([archive](https://web.archive.org/web/2024/https://support.apple.com/guide/icloud/share-a-calendar-mm6b1a9479/icloud)), [Cloudflare Workers limits](https://developers.cloudflare.com/workers/platform/limits/) ([archive](https://web.archive.org/web/2024/https://developers.cloudflare.com/workers/platform/limits/)).
