// Countertop dashboard: Cloudflare Worker + KV.
//
//   GET /api/wall/open?t=TOKEN   right token -> cookie, then redirect to /api/wall/
//   GET /api/wall/               the page                 (cookie)
//   GET /api/wall/data           what it shows, as JSON   (cookie)
//   cron, every 15 min           fetch what is due -> KV
//
// Requests only read KV, so a failed fetch leaves the last good data on the screen.

import {
  SafeError, safeMessage, localParts, validTz, parsePoint, weatherUrl, parseWeather, alertsUrl, parseAlerts,
  stockUrl, stockDue, expectedBarDate, parseStock, parseCalendars, calendarRange, parseIcs, buildView,
  safeEqual, sha256, cookieValue, readCookie,
} from './lib.js';
import { PAGE_HTML } from './page.js';

const BASE = '/api/wall';
const COOKIE = 'wall';
const COOKIE_MAX_AGE = 365 * 86400;      // browsers cap cookies at 400 days; each page load renews it
const MIN_TOKEN = 32;
const SLOT_MS = 30 * 60e3;               // weather cadence
const TOUCH_MS = 50 * 60e3;              // rewrite unchanged data this often, to move its "as of" time
const KEEP_S = 30 * 86400;               // KV drops data nobody has refreshed (say, a removed calendar)
const MAX_ICS_CHARS = 10e6;
const PARSER_VERSION = 1;                // raise when parseIcs changes what it stores
const UA = 'wall-dashboard (personal weather display)';

const log = (...a) => console.error('wall:', ...a);
const secret = (v) => (typeof v === 'string' ? v.trim() : '');

function zone(env) {
  if (validTz(env.TZ)) return env.TZ;
  log('TZ is not a valid time zone name; using America/New_York');
  return 'America/New_York';
}

// ---------- Cron ----------

async function get(fetcher, url, headers, what) {
  const r = await fetcher(url, { headers: { 'user-agent': UA, ...headers }, signal: AbortSignal.timeout(10e3) });
  if (!r.ok) throw new SafeError(`${what} answered ${r.status}`);
  return r;
}

const load = (env, key) => env.WALL.get(key, 'json');
const save = (env, key, rec) => env.WALL.put(key, JSON.stringify(rec), { expirationTtl: KEEP_S });

async function guard(name, fn) {
  try { await fn(); } catch (e) { log(`${name} failed:`, safeMessage(e)); }
}

async function refreshWeather(env, now, fetcher, tz, point) {
  const rec = await load(env, 'weather');
  if (rec && Math.floor(+now / SLOT_MS) === Math.floor(rec.fetchedAt / SLOT_MS)) return;
  const data = parseWeather(await (await get(fetcher, weatherUrl(point, tz), {}, 'weather')).json());
  await save(env, 'weather', { fetchedAt: +now, data });
}

async function refreshAlerts(env, now, fetcher, point) {
  const rec = await load(env, 'alerts');
  const data = parseAlerts(await (await get(fetcher, alertsUrl(point), { accept: 'application/geo+json' }, 'alerts')).json());
  if (rec && JSON.stringify(rec.data) === JSON.stringify(data) && +now - rec.fetchedAt < TOUCH_MS) return;
  await save(env, 'alerts', { fetchedAt: +now, data });
}

async function refreshStock(env, now, fetcher) {
  const key = secret(env.TWELVE_DATA_KEY), symbol = secret(env.SYMBOL);
  if (!key || !symbol) return;
  let rec = await load(env, 'stock');
  if (!stockDue(rec, symbol, now)) return;
  if (!rec || rec.symbol !== symbol) rec = { symbol, data: null, fetchedAt: null, tries: null };
  const want = expectedBarDate(now);
  const n = rec.tries && rec.tries.want === want ? rec.tries.n + 1 : 1;
  const next = { ...rec, tries: { want, n, last: +now } };
  try {
    const r = await get(fetcher, stockUrl(symbol), { authorization: `apikey ${key}` }, 'stock');
    next.data = parseStock(await r.json(), want);
    next.fetchedAt = +now;
  } finally {
    await save(env, 'stock', next);      // also counts a failed try
  }
}

const calendarKey = async (url) => `cal:${(await sha256(url)).slice(0, 24)}`;

async function refreshCalendar(env, now, fetcher, tz, cal) {
  const key = await calendarKey(cal.url);
  const rec = await load(env, key);
  const r = await get(fetcher, cal.url, { accept: 'text/calendar' }, 'calendar');
  const text = await r.text();
  if (text.length > MAX_ICS_CHARS) throw new SafeError('calendar is too large');
  const range = calendarRange(localParts(now, tz).date);
  // Same text, same day: nothing to work out again.
  const source = await sha256(`${PARSER_VERSION}|${tz}|${range.from}|${text}`);
  let events = rec && rec.events;
  if (!rec || rec.source !== source) {
    const parsed = parseIcs(text, { ...range, tz });
    events = parsed.events;
    if (parsed.skipped) log(`calendar "${cal.n}": ${parsed.skipped} unreadable event(s) left out`);
    if (parsed.capped) log(`calendar "${cal.n}": too many events, the last ones were left out`);
  }
  const same = rec && rec.from === range.from && JSON.stringify(rec.events) === JSON.stringify(events);
  if (same && +now - rec.fetchedAt < TOUCH_MS) return;
  await save(env, key, { fetchedAt: +now, ...range, source, events });
}

export async function refresh(env, now = new Date(), fetcher = fetch) {
  const tz = zone(env);
  const point = parsePoint(env.LAT, env.LON);
  if (!point) log('LAT and LON are missing or not numbers');
  await Promise.all([
    point && guard('weather', () => refreshWeather(env, now, fetcher, tz, point)),
    point && guard('alerts', () => refreshAlerts(env, now, fetcher, point)),
    guard('stock', () => refreshStock(env, now, fetcher)),
  ]);
  // Calendars last and one at a time, because parsing is where the CPU goes: if the free plan's
  // limit stops this run, everything before is already saved. The order rotates so that the same
  // calendar doesn't always come last.
  let cals = [];
  await guard('calendar settings', () => { cals = parseCalendars(env.CALENDARS).map((c, i) => ({ ...c, n: i + 1 })); });
  const turn = cals.length ? Math.floor(+now / (15 * 60e3)) % cals.length : 0;
  for (const cal of [...cals.slice(turn), ...cals.slice(0, turn)]) {
    await guard(`calendar ${cal.n}`, () => refreshCalendar(env, now, fetcher, tz, cal));
  }
}

// ---------- Requests ----------

const HEADERS = {
  'cache-control': 'no-store',
  'x-robots-tag': 'noindex, nofollow, noarchive',
  'referrer-policy': 'no-referrer',
  'x-content-type-options': 'nosniff',
  'x-frame-options': 'DENY',
};
const SHUT = "default-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'";

function reply(body, status, type, extra = {}) {
  return new Response(body, { status, headers: { 'content-type': `${type}; charset=utf-8`, 'content-security-policy': SHUT, ...HEADERS, ...extra } });
}
const json = (body, status = 200) => reply(JSON.stringify(body), status, 'application/json');
const denied = () => reply('<!doctype html><html lang="en"><meta charset="utf-8"><title>Not available</title><p>Not available.</p></html>', 401, 'text/html');

const setCookie = (value) => `${COOKIE}=${value}; Path=${BASE}; Max-Age=${COOKIE_MAX_AGE}; HttpOnly; Secure; SameSite=Lax`;

async function view(env, now) {
  const tz = zone(env);
  let calendars = [], calendarError = false;
  try { calendars = parseCalendars(env.CALENDARS); } catch (e) { calendarError = true; log(safeMessage(e)); }
  const [weather, alerts, stock, recs] = await Promise.all([
    load(env, 'weather'), load(env, 'alerts'), load(env, 'stock'),
    Promise.all(calendars.map(async (c) => load(env, await calendarKey(c.url)))),
  ]);
  return buildView({
    now, tz, weather, alerts, stock, calendarError,
    hasPoint: Boolean(parsePoint(env.LAT, env.LON)),
    symbol: secret(env.SYMBOL), hasStockKey: Boolean(secret(env.TWELVE_DATA_KEY)),
    calendars: calendars.map(({ label, color }, i) => ({ label, color, rec: recs[i] })),
  });
}

export async function handle(request, env, now = new Date()) {
  const url = new URL(request.url);
  const path = url.pathname.startsWith(`${BASE}/`) ? url.pathname.slice(BASE.length) : '';
  const token = secret(env.WALL_TOKEN);
  if (token.length < MIN_TOKEN) {
    log(`WALL_TOKEN is not set or is shorter than ${MIN_TOKEN} characters; refusing every request`);
    return denied();
  }
  if (request.method !== 'GET') return reply('', 405, 'text/plain', { allow: 'GET' });

  const expected = await cookieValue(token);
  if (path === '/open') {
    if (!safeEqual(url.searchParams.get('t') || '', token)) return denied();
    return reply('', 302, 'text/plain', { location: `${BASE}/`, 'set-cookie': setCookie(expected) });
  }
  if (!safeEqual(readCookie(request.headers.get('cookie'), COOKIE), expected)) return denied();

  if (path === '/') {
    const nonce = crypto.randomUUID().replace(/-/g, '');
    return reply(PAGE_HTML.replaceAll('__NONCE__', nonce), 200, 'text/html', {
      'content-security-policy': `default-src 'none'; script-src 'nonce-${nonce}'; style-src 'nonce-${nonce}'; connect-src 'self'; img-src data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'`,
      'set-cookie': setCookie(expected),
    });
  }
  if (path === '/data') return json(await view(env, now));
  return reply('Not found', 404, 'text/plain');
}

export default {
  async fetch(request, env) {
    try {
      return await handle(request, env);
    } catch (e) {
      log('request failed:', safeMessage(e));
      return json({ error: 'server error' }, 500);
    }
  },
  async scheduled(event, env) {
    await refresh(env, new Date(event.scheduledTime));
  },
};
