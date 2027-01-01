// Pure helpers for the dashboard: no KV, no fetch. Unit-tested in test/.

import ICAL from 'ical.js';

export const DAYS_SHOWN = 5;          // today + 4
const SPARE_DAYS = 3;                 // stored beyond that, so a failed fetch survives midnight
const MARGIN_DAYS = 2;                // slack in the date-only comparisons (time zones are up to 14 h apart)
const MAX_TITLE = 120;
const MAX_EVENTS_PER_CALENDAR = 400;
const MAX_EVENTS_PER_DAY = 30;
const MAX_CALENDARS = 6;              // keeps KV writes under the free 1,000 a day
const MAX_ITERATIONS = 10000;         // per recurrence rule
const DAY_MS = 86400e3;
const STALE_MS = 2.5 * 3600e3;
const NOW_TEMP_MAX_AGE_MS = 12 * 3600e3;
const NY = 'America/New_York';

// An error whose message is safe to log. Anything else is logged by name only, because a
// runtime's own message may quote the URL, and calendar URLs are secrets.
export class SafeError extends Error {}
export const safeMessage = (e) => (e instanceof SafeError ? e.message : (e && e.name) || 'Error');

// ---------- Dates ----------

const formatters = new Map();
function formatter(tz, kind) {
  const key = `${kind}|${tz}`;
  let f = formatters.get(key);
  if (!f) {
    const opts = {
      parts: { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23' },
    }[kind];
    f = new Intl.DateTimeFormat('en-US', { timeZone: tz, ...opts });
    formatters.set(key, f);
  }
  return f;
}

const pad = (n) => String(n).padStart(2, '0');

// { date: 'YYYY-MM-DD', minutes, asUtc } for an instant, on the wall clock of tz.
export function localParts(now, tz) {
  const p = {};
  for (const x of formatter(tz, 'parts').formatToParts(now)) p[x.type] = x.value;
  return {
    date: `${p.year.padStart(4, '0')}-${p.month}-${p.day}`,
    minutes: Number(p.hour) * 60 + Number(p.minute),
    asUtc: Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second),
  };
}

export function validTz(tz) {
  if (typeof tz !== 'string' || !tz || tz.length > 64) return false;
  try { new Intl.DateTimeFormat('en-US', { timeZone: tz }); return true; } catch { return false; }
}

// Wall-clock time in tz (given as Date.UTC of its fields) -> epoch ms.
export function wallToMs(wall, tz) {
  const first = wall - zoneOffset(wall, tz);
  const ms = wall - zoneOffset(first, tz);
  if (ms + zoneOffset(ms, tz) === wall) return ms;
  // The clocks skipped this time. Calendars then use the offset from before the change (RFC 5545).
  return wall - zoneOffset(wall - DAY_MS, tz);
}

// Offset changes fall on quarter hours, so one lookup serves the whole quarter.
const offsets = new Map();
function zoneOffset(ms, tz) {
  const quarter = Math.floor(ms / 900e3);
  const key = `${tz}|${quarter}`;
  let v = offsets.get(key);
  if (v === undefined) {
    if (offsets.size > 5000) offsets.clear();
    v = localParts(quarter * 900e3, tz).asUtc - quarter * 900e3;
    offsets.set(key, v);
  }
  return v;
}

const isoToUtc = (iso) => Date.parse(`${iso}T00:00:00Z`);
const utcToIso = (ms) => new Date(ms).toISOString().slice(0, 10);
export const addDays = (iso, n) => utcToIso(isoToUtc(iso) + n * DAY_MS);
const weekday = (iso) => new Date(isoToUtc(iso)).getUTCDay();

const fmtUtc = (iso, opts) => new Intl.DateTimeFormat('en-US', { timeZone: 'UTC', ...opts }).format(isoToUtc(iso));
const WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

export function clock(minutes) {
  const h = Math.floor(minutes / 60) % 24;
  const m = minutes % 60;
  return `${h % 12 || 12}${m ? `:${pad(m)}` : ''} ${h < 12 ? 'AM' : 'PM'}`;
}

// "3:15 PM" today, "Thu 3:15 PM" this week, "Dec 3" before that.
export function whenLabel(ms, now, tz) {
  const t = localParts(ms, tz);
  const today = localParts(now, tz).date;
  if (t.date === today) return clock(t.minutes);
  if (Math.abs(isoToUtc(t.date) - isoToUtc(today)) < 7 * DAY_MS) return `${WD[weekday(t.date)]} ${clock(t.minutes)}`;
  return fmtUtc(t.date, { month: 'short', day: 'numeric' });
}

// ---------- Weather (Open-Meteo) ----------

const WMO = [
  [[0], 'clear', 'Clear'], [[1], 'clear', 'Mostly clear'], [[2], 'partly', 'Partly cloudy'], [[3], 'cloudy', 'Cloudy'],
  [[45, 48], 'fog', 'Fog'],
  [[51, 53, 55, 56, 57], 'drizzle', 'Drizzle'],
  [[61, 63, 66, 80, 81], 'rain', 'Rain'], [[65, 67, 82], 'rain', 'Heavy rain'],
  [[71, 73, 77, 85], 'snow', 'Snow'], [[75, 86], 'snow', 'Heavy snow'],
  [[95, 96, 99], 'storm', 'Thunderstorms'],
];
export function wmo(code) {
  for (const [codes, icon, text] of WMO) if (codes.includes(code)) return { icon, text };
  return { icon: 'cloudy', text: '' };
}

// "40.0", "-100.0" -> { lat, lon } rounded to about 100 m, or null.
export function parsePoint(lat, lon) {
  const num = (v, lim) => {
    const s = String(v ?? '').trim();
    const n = Number(s);
    return s && Number.isFinite(n) && Math.abs(n) <= lim ? Math.round(n * 1e3) / 1e3 : null;
  };
  const a = num(lat, 90), b = num(lon, 180);
  return a === null || b === null ? null : { lat: a, lon: b };
}

export function weatherUrl(point, tz) {
  return `https://api.open-meteo.com/v1/forecast?${new URLSearchParams({
    latitude: String(point.lat), longitude: String(point.lon),
    current: 'temperature_2m,weather_code,is_day',
    daily: 'weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,sunrise,sunset',
    temperature_unit: 'fahrenheit', timezone: tz, forecast_days: String(DAYS_SHOWN + SPARE_DAYS),
  })}`;
}

const isoMinutes = (s) => {
  const m = /T(\d\d):(\d\d)/.exec(s || '');
  return m ? Number(m[1]) * 60 + Number(m[2]) : null;
};
const round = (n) => (typeof n === 'number' && Number.isFinite(n) ? Math.round(n) + 0 : null);

export function parseWeather(om) {
  const d = om && om.daily;
  if (!d || !Array.isArray(d.time) || !Array.isArray(d.temperature_2m_max)) throw new SafeError('unexpected weather reply');
  const days = {};
  d.time.forEach((iso, i) => {
    const hi = round(d.temperature_2m_max[i]), lo = round(d.temperature_2m_min?.[i]);
    if (hi === null || lo === null) return;
    days[iso] = {
      ...wmo(d.weather_code?.[i]), hi, lo, pop: round(d.precipitation_probability_max?.[i]),
      sunrise: isoMinutes(d.sunrise?.[i]), sunset: isoMinutes(d.sunset?.[i]),
    };
  });
  if (!Object.keys(days).length) throw new SafeError('weather reply had no usable days');
  const c = om.current;
  let now = null;
  if (round(c?.temperature_2m) !== null) {
    now = { temp: round(c.temperature_2m), ...wmo(c.weather_code) };
    if (c.is_day === 0 && now.icon === 'clear') now.icon = 'night';
  }
  return { now, days };
}

// ---------- Alerts (US National Weather Service) ----------

export const alertsUrl = (point) => `https://api.weather.gov/alerts/active?point=${point.lat},${point.lon}`;

const SEVERITY = { Extreme: 0, Severe: 1, Moderate: 2, Minor: 3 };
export function parseAlerts(geo) {
  if (!geo || !Array.isArray(geo.features)) throw new SafeError('unexpected alerts reply');
  const seen = new Set();
  return geo.features.map((f) => f && f.properties)
    .filter((p) => p && typeof p.event === 'string' && (p.status ?? 'Actual') === 'Actual' && p.messageType !== 'Cancel')
    .map((p) => ({ title: cleanTitle(p.event), ends: Date.parse(p.ends || p.expires) || null, rank: SEVERITY[p.severity] ?? 4 }))
    .sort((a, b) => a.rank - b.rank || (a.ends ?? Infinity) - (b.ends ?? Infinity))
    .filter((a) => !seen.has(a.title) && seen.add(a.title))
    .slice(0, 5);
}

// ---------- Stock (Twelve Data) ----------

export const CLOSE_READY_MIN = 16 * 60 + 30;   // 4:30 pm in New York: half an hour after the close
// Minutes to wait before try 2, 3, ... for the same trading day. When these run out (a market
// holiday, or a day-long outage) the worker waits for the next trading day.
const RETRY_GAPS_MIN = [14, 14, 29, 59, 119, 359, 719];

export function stockUrl(symbol) {
  return `https://api.twelvedata.com/time_series?${new URLSearchParams({ symbol, interval: '1day', outputsize: '30' })}`;
}

// The newest weekday whose close should be available. Holidays are not known here.
export function expectedBarDate(now) {
  const ny = localParts(now, NY);
  const isWeekday = (iso) => weekday(iso) % 6 !== 0;
  let d = ny.minutes >= CLOSE_READY_MIN ? ny.date : addDays(ny.date, -1);
  while (!isWeekday(d)) d = addDays(d, -1);
  return d;
}

export function stockDue(rec, symbol, now) {
  const want = expectedBarDate(now);
  if (!rec || rec.symbol !== symbol) return true;
  if (rec.data && rec.data.date >= want) return false;
  const t = rec.tries;
  if (!t || t.want !== want) return true;
  if (t.n > RETRY_GAPS_MIN.length) return false;
  return +now - t.last >= RETRY_GAPS_MIN[t.n - 1] * 60e3;
}

// Values may be in either order. Bars newer than `want` are dropped: during the trading day the
// newest bar is unfinished.
export function parseStock(j, want) {
  if (!j || j.status === 'error' || !Array.isArray(j.values)) {
    throw new SafeError(`stock reply had no data (code ${Number(j && j.code) || 'none'})`);
  }
  const bars = j.values
    .map((v) => ({ date: String(v && v.datetime).slice(0, 10), close: Number(v && v.close) }))
    .filter((b) => /^\d{4}-\d\d-\d\d$/.test(b.date) && b.date <= want && Number.isFinite(b.close) && b.close > 0)
    .sort((a, b) => (a.date < b.date ? -1 : 1));
  if (!bars.length) throw new SafeError('stock reply had no finished trading day');
  return { date: bars[bars.length - 1].date, closes: bars.slice(-30).map((b) => b.close) };
}

// ---------- Calendar ----------

// The CALENDARS secret -> [{ label, color, url }]. Throws a SafeError that never quotes the input.
export function parseCalendars(secret) {
  if (!secret || !secret.trim()) return [];
  let list;
  try { list = JSON.parse(secret); } catch { throw new SafeError('CALENDARS is not valid JSON'); }
  if (!Array.isArray(list)) throw new SafeError('CALENDARS must be a JSON list');
  if (list.length > MAX_CALENDARS) throw new SafeError(`CALENDARS has more than ${MAX_CALENDARS} entries`);
  return list.map((c, i) => {
    const url = normalizeCalendarUrl(c && c.url);
    if (!url) throw new SafeError(`CALENDARS entry ${i + 1} has no usable url`);
    const color = typeof c.color === 'string' && /^(#[0-9a-f]{3}|#[0-9a-f]{6}|[a-z]{3,20})$/i.test(c.color.trim()) ? c.color.trim() : '#000000';
    return { label: cleanTitle(c.label).slice(0, 20) || `Calendar ${i + 1}`, color, url };
  });
}

export function normalizeCalendarUrl(u) {
  if (typeof u !== 'string') return null;
  try {
    const url = new URL(u.trim().replace(/^(webcals?|http):\/\//i, 'https://'));
    return url.protocol === 'https:' ? url.href : null;
  } catch { return null; }
}

export function cleanTitle(s) {
  const t = String(s ?? '').replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]+/g, ' ').replace(/\s+/g, ' ').trim();
  const chars = [...t];
  return chars.length > MAX_TITLE ? `${chars.slice(0, MAX_TITLE - 1).join('')}…` : t;
}

// The dates to keep for a fetch made "today": one day back, and enough ahead that the page is
// still complete if fetches fail for SPARE_DAYS days.
export const calendarRange = (today) => ({ from: addDays(today, -1), to: addDays(today, DAYS_SHOWN - 1 + SPARE_DAYS) });

const KEEP_PROPS = /^(UID|SUMMARY|DTSTART|DTEND|DURATION|RRULE|RDATE|EXDATE|RECURRENCE-ID|STATUS|SEQUENCE)[;:]/i;

function durationDays(s) {
  const m = /(?:(\d+)W)?(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?$/.exec(s);
  if (!m) return Infinity;
  return Math.ceil((+(m[1] || 0)) * 7 + (+(m[2] || 0)) + (+(m[3] || 0)) / 24 + (+(m[4] || 0)) / 1440 + (+(m[5] || 0)) / 86400);
}

// Could this VEVENT (unfolded text) touch the range? Plain text tests on dates only, generous by
// MARGIN_DAYS. Anything that repeats, overrides a repeat, or can't be read is kept.
export function mayMatter(block, from, to) {
  return maybe(block, addDays(from, -MARGIN_DAYS), addDays(to, MARGIN_DAYS));
}

function maybe(block, first, last) {
  if (/\n(?:RRULE|RDATE|RECURRENCE-ID)[;:]/i.test(block)) return true;
  const start = /\nDTSTART(?:;[^\n]*?)?:(\d{4})(\d\d)(\d\d)/i.exec(block);
  if (!start) return true;
  const s = `${start[1]}-${start[2]}-${start[3]}`;
  if (s > last) return false;
  if (s >= first) return true;
  const end = /\nDTEND(?:;[^\n]*?)?:(\d{4})(\d\d)(\d\d)/i.exec(block);
  if (end) return `${end[1]}-${end[2]}-${end[3]}` >= first;
  if (/\nDTEND/i.test(block)) return true;
  let days = 0;                                   // longest DURATION; an alarm's own one does no harm
  for (const m of block.matchAll(/\nDURATION[^:\n]*:\+?P([^\r\n]*)/gi)) days = Math.max(days, durationDays(m[1]));
  return !Number.isFinite(days) || addDays(s, Math.min(days, 36500)) >= first;
}

// ICS text -> { kept: [VEVENT text reduced to the properties used here], zones: [VTIMEZONE text], total }
export function prefilter(text, from, to) {
  const t = `\n${text.replace(/\r?\n[ \t]/g, '')}`;
  const cut = (name, fn) => {
    const open = `\nBEGIN:${name}`, close = `\nEND:${name}`;
    let n = 0;
    for (let i = t.indexOf(open); i >= 0; n++) {
      const next = t.indexOf(open, i + open.length);
      const end = t.indexOf(close, i);
      // No END before the next BEGIN: this one is broken; carry on with the next.
      if (end >= 0 && (next < 0 || end < next)) fn(t.slice(i, end));
      i = next;
    }
    return n;
  };
  const kept = [], zones = [], first = addDays(from, -MARGIN_DAYS), last = addDays(to, MARGIN_DAYS);
  const total = cut('VEVENT', (b) => { if (maybe(b, first, last)) kept.push(slim(b)); });
  if (kept.length) cut('VTIMEZONE', (b) => zones.push(`${b.slice(1)}\nEND:VTIMEZONE`));
  return { kept, zones, total };
}

// Keep only the needed properties, and nothing from nested parts such as alarms.
function slim(block) {
  const out = ['BEGIN:VEVENT'];
  let depth = 0;
  for (const raw of block.split('\n')) {
    const line = raw.trimEnd();
    if (/^BEGIN:/i.test(line)) depth++;
    else if (/^END:/i.test(line)) depth--;
    else if (depth === 1 && KEEP_PROPS.test(line)) out.push(line);
  }
  out.push('END:VEVENT');
  return out.join('\r\n');
}

const wallOf = (t) => Date.UTC(t.year, t.month - 1, t.day, t.hour, t.minute, t.second);
const isoOf = (t) => `${String(t.year).padStart(4, '0')}-${pad(t.month)}-${pad(t.day)}`;

// ICS text -> { events, skipped, capped }.
//   all-day: { title, allDay: true, start: 'YYYY-MM-DD', end: 'YYYY-MM-DD' (exclusive) }
//   timed:   { title, allDay: false, start: ms, end: ms }
// Titles and times only: no location, notes, guests or UID leave this function.
export function parseIcs(text, { from, to, tz }) {
  // A cut-off download must not replace good data.
  if (!/^\uFEFF?\s*BEGIN:VCALENDAR/i.test(text) || !/END:VCALENDAR\s*$/i.test(text)) throw new SafeError('reply was not a complete calendar');
  const { kept, zones } = prefilter(text, from, to);

  // A standard zone name (America/New_York) uses the runtime's own rules, which are far quicker
  // than expanding the file's VTIMEZONE. Any other name needs the VTIMEZONE: those are registered
  // per calendar, not in ical.js's global service, so two calendars can define a name differently.
  const vtz = new Map();
  for (const z of zones) {
    try {
      if (validTz((/^TZID(?:;[^:\n]*)?:(.*)$/im.exec(z) || [])[1]?.trim())) continue;
      const comp = new ICAL.Component(ICAL.parse(z.replace(/\r?\n/g, '\r\n')));
      const id = comp.getFirstPropertyValue('tzid');
      if (comp.getFirstSubcomponent('standard') || comp.getFirstSubcomponent('daylight')) vtz.set(id, new ICAL.Timezone({ component: comp, tzid: id }));
    } catch { /* unknown name: treated as the household's zone below */ }
  }
  const ianaOk = new Map();
  const isIana = (id) => { if (!ianaOk.has(id)) ianaOk.set(id, validTz(id)); return ianaOk.get(id); };
  const epoch = (t, tzid) => {
    const wall = wallOf(t);
    if (t.zone === ICAL.Timezone.utcTimezone) return wall;
    if (tzid && vtz.has(tzid)) return wall - vtz.get(tzid).utcOffset(t) * 1000;
    return wallToMs(wall, tzid && isIana(tzid) ? tzid : tz);      // floating times use the household's zone
  };

  const ctx = { from, to, tz, epoch, lo: wallToMs(isoToUtc(from), tz), hi: wallToMs(isoToUtc(addDays(to, 1)), tz) };
  let skipped = 0;
  const groups = new Map();
  kept.forEach((block, i) => {
    try {
      const ev = readEvent(block, epoch);
      const key = ev.uid || `no-uid-${i}`;
      if (!groups.has(key)) groups.set(key, { master: null, overrides: new Map() });
      const g = groups.get(key);
      if (ev.recurId === null) { if (!g.master || ev.seq >= g.master.seq) g.master = ev; }
      else if (!g.overrides.has(ev.recurId) || ev.seq >= g.overrides.get(ev.recurId).seq) g.overrides.set(ev.recurId, ev);
    } catch { skipped++; }
  });

  const events = [];
  for (const { master, overrides } of groups.values()) {
    if (master && !master.cancelled) {
      try { events.push(...expand(master, overrides, ctx)); } catch { skipped++; }
    }
    if (master && master.cancelled) continue;
    for (const o of overrides.values()) if (!o.cancelled) pushIfInRange(events, o, o.startT, ctx);
  }
  events.sort((a, b) => startMs(a) - startMs(b) || (a.title < b.title ? -1 : 1));
  return { events: events.slice(0, MAX_EVENTS_PER_CALENDAR), skipped, capped: events.length > MAX_EVENTS_PER_CALENDAR };
}

const startMs = (e) => (e.allDay ? isoToUtc(e.start) : e.start);

function readEvent(block, epoch) {
  const comp = new ICAL.Component(ICAL.parse(block));
  const prop = comp.getFirstProperty('dtstart');
  const startT = prop && prop.getFirstValue();
  if (!startT || !(startT instanceof ICAL.Time) || !Number.isFinite(wallOf(startT)) || !startT.month || !startT.day) throw new Error('no start');
  const tzid = prop.getParameter('tzid') || null;
  const allDay = startT.isDate;
  const ev = {
    comp, startT, tzid, allDay,
    uid: comp.getFirstPropertyValue('uid'),
    title: cleanTitle(comp.getFirstPropertyValue('summary')) || 'Busy',
    seq: Number(comp.getFirstPropertyValue('sequence')) || 0,
    cancelled: String(comp.getFirstPropertyValue('status') || '').toUpperCase() === 'CANCELLED',
    recurId: null,
    len: allDay ? 1 : 0,           // days if all-day, else ms
  };
  const endProp = comp.getFirstProperty('dtend');
  const dur = comp.getFirstPropertyValue('duration');
  if (endProp) {
    const endT = endProp.getFirstValue();
    ev.len = allDay ? Math.round((isoToUtc(isoOf(endT)) - isoToUtc(isoOf(startT))) / DAY_MS)
      : epoch(endT, endProp.getParameter('tzid')) - epoch(startT, tzid);
  } else if (dur) {
    ev.len = allDay ? Math.ceil(dur.toSeconds() / 86400) : dur.toSeconds() * 1000;
  }
  if (!Number.isFinite(ev.len)) throw new Error('bad end');
  ev.len = Math.max(ev.len, allDay ? 1 : 0);
  const rid = comp.getFirstProperty('recurrence-id');
  if (rid) ev.recurId = occurrenceKey(rid.getFirstValue(), rid.getParameter('tzid'), epoch);
  return ev;
}

// Dates compare as dates, timed occurrences as instants, whatever zone each was written in.
const occurrenceKey = (t, tzid, epoch) => (t.isDate ? isoOf(t) : epoch(t, tzid));

function pushIfInRange(out, ev, t, ctx) {
  if (ev.allDay) {
    const start = isoOf(t), end = addDays(start, ev.len);
    if (start <= ctx.to && end > ctx.from) out.push({ title: ev.title, allDay: true, start, end });
  } else {
    const start = ctx.epoch(t, ev.tzid), end = start + ev.len;
    if (start < ctx.hi && (end > ctx.lo || start >= ctx.lo)) out.push({ title: ev.title, allDay: false, start, end });
  }
}

function expand(ev, overrides, ctx) {
  const out = [];
  const gone = new Set(overrides.keys());
  for (const p of ev.comp.getAllProperties('exdate')) {
    for (const v of p.getValues()) gone.add(ev.allDay ? isoOf(v) : occurrenceKey(v, p.getParameter('tzid'), ctx.epoch));
  }
  const seen = new Set();
  const add = (t) => {
    const key = ev.allDay ? isoOf(t) : ctx.epoch(t, ev.tzid);
    if (seen.has(key)) return;
    seen.add(key);
    // A timed event may also be excluded or overridden by plain date.
    if (gone.has(key) || (!ev.allDay && gone.has(isoOf(t)))) return;
    pushIfInRange(out, ev, t, ctx);
  };

  add(ev.startT);
  for (const p of ev.comp.getAllProperties('rdate')) {
    const ptz = p.getParameter('tzid');
    for (const v of p.getValues()) {
      const t = v instanceof ICAL.Period ? v.start : v;
      // An RDATE may be written in another zone than DTSTART: bring it to the event's own.
      if (!ev.allDay && (ptz || null) !== ev.tzid) {
        const key = ctx.epoch(t, ptz);
        if (!seen.has(key) && !gone.has(key)) {
          seen.add(key);
          if (key < ctx.hi && (key + ev.len > ctx.lo || key >= ctx.lo)) out.push({ title: ev.title, allDay: false, start: key, end: key + ev.len });
        }
      } else add(t);
    }
  }
  const lenDays = ev.allDay ? ev.len : Math.ceil(ev.len / DAY_MS);
  const lo = isoToUtc(ctx.from) - (lenDays + MARGIN_DAYS) * DAY_MS;
  const hi = isoToUtc(ctx.to) + MARGIN_DAYS * DAY_MS;
  for (const rule of ev.comp.getAllProperties('rrule').map((p) => p.getFirstValue())) {
    const last = untilTest(rule, ev, ctx);
    for (const t of occurrences(rule, ev.startT, lo, hi)) {
      if (!last(t)) break;
      add(t);
    }
  }
  return out;
}

// UNTIL is checked here rather than by ical.js, which compares a UTC UNTIL with the wall clock.
function untilTest(rule, ev, ctx) {
  const u = rule.until;
  rule.until = null;
  if (!u) return () => true;
  if (u.isDate) { const d = isoOf(u); return (t) => isoOf(t) <= d; }
  if (ev.allDay) {
    const utcMidnight = !u.hour && !u.minute && !u.second;
    const d = utcMidnight ? isoOf(u) : localParts(ctx.epoch(u, ev.tzid), ctx.tz).date;
    return (t) => isoOf(t) <= d;
  }
  const end = ctx.epoch(u, ev.tzid);
  return (t) => ctx.epoch(t, ev.tzid) <= end;
}

// Yields occurrence start times (wall clock) between lo and hi. Work is bounded: rules without
// a COUNT jump straight to the window, and no rule runs past MAX_ITERATIONS.
function occurrences(rule, startT, lo, hi) {
  if (rule.freq === 'DAILY' || rule.freq === 'WEEKLY') return byDays(rule, startT, lo, hi);
  if (rule.freq === 'MONTHLY' || rule.freq === 'YEARLY') return byIcal(rule, startT, lo, hi);
  return [];                                      // hourly and finer: first time only
}

// Move a start time on by whole periods, to one or more periods before lo, landing in a month that
// has its day (the 31st, February 29).
function jumpMonths(startT, months, lo) {
  const until = new Date(lo);
  const m0 = startT.year * 12 + startT.month - 1;
  const gap = until.getUTCFullYear() * 12 + until.getUTCMonth() - m0;
  for (let k = Math.floor(gap / months) - 1; k > 0; k--) {
    const m = m0 + k * months;
    const year = Math.floor(m / 12), month = (m % 12) + 1;
    if (startT.day > ICAL.Time.daysInMonth(month, year)) continue;
    const t = startT.clone();
    t.day = 1; t.year = year; t.month = month; t.day = startT.day;
    return t;
  }
  return startT;
}

function* byIcal(rule, startT, lo, hi) {
  const it = rule.iterator(rule.count ? startT : jumpMonths(startT, (rule.freq === 'YEARLY' ? 12 : 1) * Math.max(1, rule.interval || 1), lo));
  for (let i = 0; i < MAX_ITERATIONS; i++) {
    const t = it.next();
    if (!t || wallOf(t) > hi) return;
    if (wallOf(t) >= lo && wallOf(t) >= wallOf(startT)) yield t.clone();
  }
}

// Daily and weekly rules, worked out here on plain day numbers: ical.js can't start part-way, and
// it never returns from some rules whose BY parts can't all match.
const ICAL_DAYS = ['SU', 'MO', 'TU', 'WE', 'TH', 'FR', 'SA'];
function* byDays(rule, startT, lo, hi) {
  const by = rule.parts || {};
  const interval = Math.max(1, rule.interval || 1);
  const start = wallOf(startT);
  const day0 = Math.floor(start / DAY_MS);
  const wd = (day) => (((day + 4) % 7) + 7) % 7;             // day 0 was a Thursday
  const days = by.BYDAY && new Set(by.BYDAY.map((d) => ICAL_DAYS.indexOf(String(d).slice(-2))));
  const times = (by.BYHOUR || [startT.hour]).flatMap((h) => (by.BYMINUTE || [startT.minute]).map((m) => [Number(h), Number(m)]))
    .sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const ok = (day) => {
    const d = new Date(day * DAY_MS);
    if (by.BYMONTH && !by.BYMONTH.some((m) => Number(m) === d.getUTCMonth() + 1)) return false;
    if (rule.freq === 'WEEKLY') return true;
    if (days && !days.has(d.getUTCDay())) return false;
    const left = d.getUTCDate() - new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate() - 1;
    return !by.BYMONTHDAY || by.BYMONTHDAY.some((n) => Number(n) === d.getUTCDate() || Number(n) === left);
  };
  // One period is a day, or a week beginning on WKST.
  const weekly = rule.freq === 'WEEKLY';
  const wkst = ((rule.wkst || ICAL.Time.MONDAY) - 1) % 7;
  const first = weekly ? day0 - ((wd(day0) - wkst + 7) % 7) : day0;
  const step = interval * (weekly ? 7 : 1);
  const offsets = !weekly ? [0] : [0, 1, 2, 3, 4, 5, 6].filter((n) => (days ? days.has((wkst + n) % 7) : (wkst + n) % 7 === wd(day0)));

  let k = rule.count ? 0 : Math.max(0, Math.floor((lo / DAY_MS - first) / step) - 1);
  let n = 0;
  for (let i = 0; i < MAX_ITERATIONS; i++, k++) {
    const day = first + k * step;
    if (day * DAY_MS > hi) return;
    let set = offsets.map((o) => day + o).filter(ok)
      .flatMap((d) => times.map(([h, m]) => d * DAY_MS + h * 3600e3 + m * 60e3 + startT.second * 1000));
    if (by.BYSETPOS) set = set.filter((_, x) => by.BYSETPOS.some((p) => Number(p) === x + 1 || Number(p) === x - set.length));
    for (const ms of set) {
      if (ms < start) continue;
      if (rule.count && ++n > rule.count) return;
      if (ms < lo) continue;
      const d = new Date(ms);
      const t = startT.clone();
      t.year = d.getUTCFullYear(); t.month = d.getUTCMonth() + 1; t.day = d.getUTCDate();
      t.hour = d.getUTCHours(); t.minute = d.getUTCMinutes();
      yield t;
    }
  }
}

// ---------- What the page shows ----------

// Worked out when the page asks, so "today" is right after midnight even if no fetch has succeeded.
export function buildView({ now, tz, weather, alerts, hasPoint, stock, symbol, hasStockKey, calendars, calendarError }) {
  const ms = +now;
  const local = localParts(now, tz);
  const today = local.date;
  const notes = [];
  const old = (rec) => ms - rec.fetchedAt > STALE_MS;
  const asOf = (rec) => `as of ${whenLabel(rec.fetchedAt, now, tz)}`;

  const wxDays = (weather && weather.data.days) || {};
  const wt = wxDays[today];
  const wxNow = weather && ms - weather.fetchedAt < NOW_TEMP_MAX_AGE_MS ? weather.data.now : null;
  const wx = wt || wxNow ? {
    now: wxNow,
    day: wt ? { icon: wt.icon, text: wt.text, hi: wt.hi, lo: wt.lo, pop: wt.pop } : null,
    sunrise: wt && wt.sunrise !== null ? clock(wt.sunrise) : null,
    sunset: wt && wt.sunset !== null ? clock(wt.sunset) : null,
    asOf: old(weather) ? asOf(weather) : null,
  } : null;
  if (calendarError) notes.push('The calendar settings have a mistake');
  else if (!calendars.length) notes.push('No calendar is set up');
  for (const c of calendars) if (!c.rec) notes.push(`${c.label}: no calendar data yet`);
  const late = calendars.filter((c) => c.rec && old(c.rec));
  if (late.length === 1) notes.push(`${late[0].label} calendar ${asOf(late[0].rec)}`);
  else if (late.length) notes.push(`Calendars ${asOf(late.map((c) => c.rec).sort((a, b) => a.fetchedAt - b.fetchedAt)[0])}`);
  if (!hasPoint) notes.push('Weather is not set up');
  else if (!wx) notes.push('No weather yet');
  if (hasPoint && !alerts) notes.push('No weather alerts yet');
  else if (hasPoint && old(alerts)) notes.push(`Weather alerts ${asOf(alerts)}`);
  const liveAlerts = ((alerts && alerts.data) || []).filter((a) => !a.ends || a.ends > ms)
    .map((a) => ({ title: a.title, until: a.ends ? whenLabel(a.ends, now, tz) : null }));

  const days = [];
  for (let i = 0; i < DAYS_SHOWN; i++) {
    const iso = addDays(today, i);
    const w = wxDays[iso];
    const all = eventsOn(iso, calendars, { ms, tz, isToday: i === 0 });
    days.push({
      iso, name: i ? WD[weekday(iso)] : 'Today', num: Number(iso.slice(8)),
      wx: w ? { icon: w.icon, text: w.text, hi: w.hi, lo: w.lo, pop: w.pop } : null,
      // False when some calendar has no data for this day: the page must not say "Nothing planned" then.
      known: !calendarError && calendars.length > 0 && calendars.every((c) => c.rec && c.rec.from <= iso && iso <= c.rec.to),
      events: all.slice(0, MAX_EVENTS_PER_DAY), more: Math.max(0, all.length - MAX_EVENTS_PER_DAY),
    });
  }

  return {
    v: 1,
    served: `${WD[weekday(today)]} ${clock(local.minutes)}`,
    next_day_s: Math.max(60, Math.round((wallToMs(isoToUtc(addDays(today, 1)), tz) - ms) / 1000)),
    content: {
      date: { iso: today, weekday: fmtUtc(today, { weekday: 'long' }), label: fmtUtc(today, { month: 'long', day: 'numeric' }) },
      weather: wx, alerts: liveAlerts, days,
      calendars: calendars.map((c) => ({ label: c.label, color: c.color })),
      stock: hasStockKey ? stockView(stock, symbol) : null,
      notes,
    },
  };
}

function eventsOn(iso, calendars, { ms, tz, isToday }) {
  const lo = wallToMs(isoToUtc(iso), tz), hi = wallToMs(isoToUtc(addDays(iso, 1)), tz);
  const out = [];
  for (const c of calendars) {
    for (const e of (c.rec && c.rec.events) || []) {
      let time, order;
      if (e.allDay) {
        if (!(e.start <= iso && iso < e.end)) continue;
        time = null; order = -2;
      } else {
        if (!(e.start < hi && (e.end > lo || e.start >= lo))) continue;
        if (e.start >= lo) { time = clock(localParts(e.start, tz).minutes); order = e.start; }
        else if (e.end >= hi) { time = null; order = -2; }
        else { time = `to ${clock(localParts(e.end, tz).minutes)}`; order = -1; }
      }
      // A zero-length entry (a reminder) counts as over half an hour after its time.
      const ended = isToday && !e.allDay && Math.max(e.end, e.start + 1800e3) <= ms;
      out.push({ order, time, title: e.title, label: c.label, color: c.color, ended });
    }
  }
  out.sort((a, b) => a.order - b.order);
  return out.map(({ order, ...e }) => e);
}

function stockView(rec, symbol) {
  if (!rec || !rec.data || rec.symbol !== symbol) return null;
  const { closes, date } = rec.data;
  const last = closes[closes.length - 1], prev = closes[closes.length - 2];
  const diff = prev ? Math.round((last - prev) * 100) / 100 : null;
  const money = (n) => n.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  return {
    symbol, price: money(last),
    dir: diff === null ? null : Math.sign(diff),
    change: diff === null ? null : money(Math.abs(diff)),
    pct: diff === null ? null : `${Math.abs(((last - prev) / prev) * 100).toFixed(1)}%`,
    date: fmtUtc(date, { weekday: 'short', month: 'short', day: 'numeric' }),
    spark: closes,
  };
}

// ---------- Access ----------

export function safeEqual(a, b) {
  const enc = new TextEncoder();
  const x = enc.encode(a), y = enc.encode(b);
  let diff = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) diff |= (x[i] ?? 0) ^ (y[i] ?? 0);
  return diff === 0;
}

const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');

export async function sha256(s) {
  return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
}

// The cookie holds an HMAC made with the token, never the token: changing WALL_TOKEN voids it.
export async function cookieValue(token) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(token), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode('wall-dashboard cookie v1')));
}

export function readCookie(header, name) {
  for (const part of (header || '').split(';')) {
    const i = part.indexOf('=');
    if (i > 0 && part.slice(0, i).trim() === name) return part.slice(i + 1).trim();
  }
  return '';
}
