# Countertop dashboard

> **On hold: don't deploy this as it is.** It needs a public iCloud calendar link and stores event titles on Cloudflare, and the owner wants neither. The plan is to move it to a home Linux server, reachable only from the home network, reading iCloud over CalDAV with an app-specific password.

Cloudflare Worker + KV behind the framed e-ink tablet: date, weather, family calendar for today and the next four days, and one stock. Every 15 minutes the worker fetches what is due and stores it. The page only reads what is stored, so when a source fails the last good data stays up with an "as of" time.

| Source | How often | Needs |
|---|---|---|
| Weather, [Open-Meteo](https://open-meteo.com) (CC BY 4.0, credited on the page) | 30 min | `LAT`, `LON` |
| Alerts, US National Weather Service (US only) | 15 min | `LAT`, `LON` |
| Calendars, iCloud public links (any ICS link works) | 15 min | `CALENDARS` |
| Stock, [Twelve Data](https://twelvedata.com) | once after each US close (4:30 pm New York), up to 8 tries | `TWELVE_DATA_KEY` |

## Look at it first, with invented data

Nothing to sign up for. This runs on your computer only:

```bash
cd workers/wall-dashboard
npm install
npm run sample            # or: npm run sample -- busy   (also alert, bare, stale)
```

Open the link it prints, and size the window to a 4:3 shape. Ctrl-C stops it. The sample data lives in `dev/`, which the deployed worker never loads.

## Set it up

You need the Cloudflare account that holds extra-ransom.net. Keep a terminal open in `workers/wall-dashboard`.

**1. Publish the calendar.** On an iPhone: Calendar app → **Calendars** → the **ⓘ** beside the calendar → turn on **Public Calendar** → **Share Link** → Copy. The link starts with `webcal://`.

> **Anyone who has this link can read the whole calendar**, including places and notes, without signing in. The worker keeps the link secret and stores only titles and times, but use a calendar with nothing sensitive in it. To cut off a leaked link, turn Public Calendar off.

**2. Sign in and make the store.**

```bash
npm install
npx wrangler login
npx wrangler kv namespace create WALL
```

If it offers to edit `wrangler.toml` for you, say no. Copy the `id` it prints over `REPLACE_WITH_ID_FROM_kv_namespace_create` in `wrangler.toml`. The id is not a secret.

**3. Choose the ticker.** In `wrangler.toml`, set `SYMBOL` (and `TZ`, if the tablet isn't on Eastern time).

**4. Make the access token.** This prints 64 random characters. Save them in your password manager.

```bash
openssl rand -hex 32
```

**5. Store the secrets.** Each command asks for a value: paste it and press Return. The first one may ask whether to create the worker: yes.

```bash
npx wrangler secret put WALL_TOKEN          # the 64 characters
npx wrangler secret put LAT                 # like 40.0    (3 decimals is plenty)
npx wrangler secret put LON                 # like -100.0  (west is negative)
npx wrangler secret put TWELVE_DATA_KEY     # from a free Twelve Data account; skip it for no stock
npx wrangler secret put CALENDARS           # see below
```

`CALENDARS` is one line listing up to six calendars:

```json
[{"label":"Family","color":"#c0392b","url":"webcal://..."},{"label":"Kids","color":"#1f5fbf","url":"webcal://..."}]
```

Keep labels short. Pick strong, clearly different colors, because color e-ink is muted.

Never put these values in a file in this folder: the repository is public.

**6. Deploy.**

```bash
npm run deploy
```

Data arrives at the next quarter hour. Until then the page says what is missing.

**7. Open it on the tablet, once:**

```
https://www.extra-ransom.net/api/wall/open?t=YOUR_TOKEN
```

The tablet gets a cookie and moves to `https://www.extra-ransom.net/api/wall/`. Use that clean address (with the last `/`) as the kiosk app's start page. The cookie lasts a year and is renewed each time the page loads, which it does daily. If the tablet's cookies are cleared, open the token link again.

## Change or revoke access

- **New token** (lost tablet, leaked link): repeat step 4, run `npx wrangler secret put WALL_TOKEN`, and open the new link on the tablet. Every old link and cookie stops working as soon as the change is live.
- **New calendar link:** turn Public Calendar off and on again if you want the old link dead, then run `npx wrangler secret put CALENDARS` again.

## If something looks wrong

- **"Not available."** No cookie, a wrong token, or `WALL_TOKEN` is missing or under 32 characters.
- **"as of ..."** That source has failed for over 2½ hours. Errors are in the Cloudflare dashboard under **Workers & Pages → wall-dashboard → Logs**. They never include links, keys or the token.
- **A day says "No data".** A calendar hasn't loaded, so the page won't claim the day is free.
- **Calendar stuck, and the logs mention exceeded CPU.** The free plan allows 10 ms of CPU per run, and a big calendar may need more. Publish a smaller calendar, or use the paid plan. Check this after the first day.

`npx wrangler tail` prints full web addresses, including the token if someone opens the token link while it runs. Leave `invocation_logs = false` in `wrangler.toml` for the same reason.

## Calendar details

- Repeating events, skipped dates, moved or cancelled occurrences, all-day and multi-day events, time zones and clock changes are handled.
- An event with no time shown lasts all day. "to 1 AM" means it began the day before.
- Not handled: events repeating hourly or faster (only the first is shown), and "this and all following" edits stored as `RANGE=THISANDFUTURE` (only that one occurrence changes; most calendar apps split the series instead).
- A yearly event on February 29 shows on March 1 in other years.
- Eight days ahead are stored, so the page stays complete for three days without a successful fetch.

## Develop

```bash
npm test            # unit tests
npm run bench       # time the calendar code on a 2,000-event file (your computer's time, not Cloudflare's)
npm run seed        # invented data, dated from today, into wrangler's local store, plus a dummy .dev.vars
npm run dev         # the real worker, locally; open the link that seed printed
```

Chrome and Firefox accept the page's `Secure` cookie on `http://localhost`. Safari doesn't, and neither does any browser on another device over plain http. To run the scheduled fetch by hand while `npm run dev` is going: `curl http://localhost:8787/cdn-cgi/handler/scheduled`. That makes real requests, so sample calendars fail.

| Route | Access | Reply |
|---|---|---|
| `GET /api/wall/open?t=TOKEN` | token | sets the cookie, redirects to the page |
| `GET /api/wall/` | cookie | the page |
| `GET /api/wall/data` | cookie | its content as JSON |

`src/lib.js` has the logic, `src/index.js` the fetching and routes, `src/page.js` the page.
