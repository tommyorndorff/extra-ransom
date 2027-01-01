import test from 'node:test';
import assert from 'node:assert/strict';
import worker, { handle, refresh } from '../src/index.js';
import { stockDue, expectedBarDate, parseStock, parseWeather, parseAlerts, parsePoint, localParts, wallToMs } from '../src/lib.js';
import { memoryKv, sampleKv, SETS, SAMPLE_NOW, SAMPLE_TOKEN } from '../dev/sample-data.js';
import { sha256 } from '../src/lib.js';

const CAL_URL = 'https://calendar.example/SECRET-PATH';
const ICS = 'BEGIN:VCALENDAR\r\nBEGIN:VEVENT\r\nUID:1\r\nSUMMARY:Dentist\r\nDTSTART:20260109T140000Z\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n';
const env = (o = {}) => ({
  WALL: memoryKv(), WALL_TOKEN: SAMPLE_TOKEN, TZ: 'America/New_York', SYMBOL: 'VTI', TWELVE_DATA_KEY: 'SECRET-KEY', LAT: '40.0', LON: '-100.0',
  CALENDARS: JSON.stringify([{ label: 'Family', color: '#c0392b', url: CAL_URL.replace('https', 'webcal') }]), ...o,
});
const METEO = {
  current: { temperature_2m: 34.6, weather_code: 0, is_day: 0 },
  daily: { time: ['2026-01-09', '2026-01-10'], weather_code: [3, 71], temperature_2m_max: [41.2, 30], temperature_2m_min: [-0.2, 20], precipitation_probability_max: [10, null], sunrise: ['2026-01-09T07:38'], sunset: ['2026-01-09T17:27'] },
};
const ALERTS = { features: [
  { properties: { event: 'Wind Advisory', severity: 'Moderate', status: 'Actual', ends: '2026-01-09T20:00:00-05:00' } },
  { properties: { event: 'Winter Storm Warning', severity: 'Severe', status: 'Actual', ends: null, expires: '2026-01-10T18:00:00-05:00' } },
  { properties: { event: 'Test Message', severity: 'Severe', status: 'Test' } }] };
const bars = (...d) => ({ status: 'ok', values: d.map(([datetime, close]) => ({ datetime, close: String(close) })) });
const BARS = bars(['2026-01-08', 101], ['2026-01-07', 100]);

// A fetch that answers from a table of host -> body | status | Error, and records the calls.
function net(table = {}) {
  const t = { 'api.open-meteo.com': METEO, 'api.weather.gov': ALERTS, 'api.twelvedata.com': BARS, 'calendar.example': ICS, ...table };
  const calls = [];
  const f = async (url, init) => {
    const host = new URL(url).host, a = t[host];
    calls.push({ host, url, headers: init.headers });
    if (a instanceof Error) throw a;
    if (typeof a === 'number') return new Response('no', { status: a });
    return new Response(typeof a === 'string' ? a : JSON.stringify(a));
  };
  return Object.assign(f, { calls, hosts: () => calls.map((c) => c.host).sort() });
}
async function quietly(fn) {
  const real = console.error, lines = [];
  console.error = (...a) => lines.push(a.join(' '));
  try { await fn(); } finally { console.error = real; }
  return lines;
}
const req = (path, o = {}) => new Request(`https://www.extra-ransom.net${path}`, o);
const T0 = new Date('2026-01-09T13:00:00Z');    // Friday 8:00 am
const later = (min) => new Date(+T0 + min * 60e3);
async function cookieFor(e) { return (await handle(req(`/api/wall/open?t=${e.WALL_TOKEN}`), e)).headers.get('set-cookie').split(';')[0]; }
const data = async (e, now) => (await handle(req('/api/wall/data', { headers: { cookie: await cookieFor(e) } }), e, now)).json();

test('token -> cookie -> page and data', async () => {
  const e = env();
  const r = await handle(req(`/api/wall/open?t=${SAMPLE_TOKEN}`), e);
  assert.equal(r.status, 302);
  assert.equal(r.headers.get('location'), '/api/wall/');
  const c = r.headers.get('set-cookie');
  for (const a of ['HttpOnly', 'Secure', 'SameSite=Lax', 'Path=/api/wall', 'Max-Age=31536000']) assert.ok(c.split('; ').includes(a), a);
  assert.ok(!c.includes(SAMPLE_TOKEN));
  const page = await handle(req('/api/wall/', { headers: { cookie: `x=1; ${c.split(';')[0]}` } }), e);
  assert.equal(page.status, 200);
  assert.equal(page.headers.get('set-cookie'), c);               // renewed on every load
  const nonce = /script-src 'nonce-(\w+)'/.exec(page.headers.get('content-security-policy'))[1];
  const html = await page.text();
  assert.equal(html.split(`nonce="${nonce}"`).length, 3);
  assert.ok(!html.includes('__NONCE__'));
  assert.equal((await data(e, T0)).v, 1);
});

test('nothing without the right token or cookie, and nothing revealed', async () => {
  const e = env(), good = await cookieFor(e);
  const tries = [req('/api/wall/'), req('/api/wall/data'), req('/api/wall/nope'), req('/api/wall/open'), req('/api/wall/open?t=wrong'), req(`/api/wall/?t=${SAMPLE_TOKEN}`),
    req('/api/wall/data', { headers: { cookie: `wall=${SAMPLE_TOKEN}` } }), req('/api/wall/data', { headers: { cookie: `${good}0` } }), req('/api/wall/data', { headers: { cookie: 'wall=' } })];
  for (const q of tries) {
    const r = await handle(q, e);
    assert.equal(r.status, 401, q.url);
    assert.equal(r.headers.get('set-cookie'), null);
    assert.match(await r.text(), /<p>Not available\.<\/p>/);
  }
  assert.equal((await handle(req('/api/wall/nope', { headers: { cookie: good } }), e)).status, 404);
  assert.equal((await handle(req('/api/wall/data', { method: 'POST', headers: { cookie: good } }), e)).status, 405);
});

test('a new WALL_TOKEN voids old cookies', async () => {
  const old = await cookieFor(env());
  assert.equal((await handle(req('/api/wall/data', { headers: { cookie: old } }), env({ WALL_TOKEN: 'x'.repeat(40) }))).status, 401);
});

test('a missing or short WALL_TOKEN shuts everything', async () => {
  for (const WALL_TOKEN of [undefined, '', 'tiny-token', 'x'.repeat(31)]) {
    const lines = await quietly(async () => {
      for (const p of ['/api/wall/', '/api/wall/data', `/api/wall/open?t=${WALL_TOKEN || ''}`]) assert.equal((await handle(req(p), env({ WALL_TOKEN }))).status, 401);
    });
    assert.ok(lines.every((l) => !WALL_TOKEN || !l.includes(WALL_TOKEN)));
  }
});

test('privacy headers on every kind of reply', async () => {
  const e = env(), cookie = await cookieFor(e);
  for (const q of [req('/api/wall/'), req(`/api/wall/open?t=${SAMPLE_TOKEN}`), req('/api/wall/', { headers: { cookie } }), req('/api/wall/data', { headers: { cookie } }), req('/api/wall/x', { headers: { cookie } })]) {
    const h = (await handle(q, e)).headers;
    assert.equal(h.get('cache-control'), 'no-store');
    assert.match(h.get('x-robots-tag'), /noindex/);
    assert.equal(h.get('referrer-policy'), 'no-referrer');
    assert.equal(h.get('x-content-type-options'), 'nosniff');
    assert.match(h.get('content-security-policy'), /frame-ancestors 'none'/);
  }
});

test('an unexpected error gives a bare 500', async () => {
  const e = env(), cookie = await cookieFor(e);
  e.WALL = { get: async () => { throw new Error('boom SECRET'); } };
  let r;
  const lines = await quietly(async () => { r = await worker.fetch(req('/api/wall/data', { headers: { cookie } }), e); });
  assert.equal(r.status, 500);
  assert.ok(!(await r.text()).includes('boom') && !lines.join().includes('SECRET'));
});

test('a first run fetches everything; the page then shows it', async () => {
  const e = env(), f = net();
  assert.deepEqual(await quietly(() => refresh(e, T0, f)), []);
  assert.deepEqual(f.hosts(), ['api.open-meteo.com', 'api.twelvedata.com', 'api.weather.gov', 'calendar.example']);
  const c = (await data(e, T0)).content;
  assert.deepEqual(c.weather, { now: { temp: 35, icon: 'night', text: 'Clear' }, day: { icon: 'cloudy', text: 'Cloudy', hi: 41, lo: 0, pop: 10 }, sunrise: '7:38 AM', sunset: '5:27 PM', asOf: null });
  assert.deepEqual(c.alerts, [{ title: 'Winter Storm Warning', until: 'Sat 6 PM' }, { title: 'Wind Advisory', until: '8 PM' }]);
  assert.deepEqual(c.days[0].events, [{ time: '9 AM', title: 'Dentist', label: 'Family', color: '#c0392b', ended: false }]);
  assert.equal(c.days[1].wx.pop, null);
  assert.deepEqual({ ...c.stock, spark: 0 }, { symbol: 'VTI', price: '101.00', dir: 1, change: '1.00', pct: '1.0%', date: 'Thu, Jan 8', spark: 0 });
  assert.deepEqual(c.notes, []);
});

test('secrets stay out of KV, the payload, the logs and the wrong hosts', async () => {
  const e = env(), f = net();
  await refresh(e, T0, f);
  const leak = new TypeError(`fetch failed: ${CAL_URL} SECRET-KEY`);
  const lines = await quietly(() => refresh(env(), T0, net({ 'calendar.example': leak, 'api.twelvedata.com': leak, 'api.open-meteo.com': leak, 'api.weather.gov': 503 })));
  assert.equal(lines.length, 4);
  for (const s of [...e.WALL.m.keys(), ...e.WALL.m.values(), JSON.stringify(await data(e, T0)), ...lines]) assert.ok(!/SECRET|calendar\.example|-100/.test(s), s);
  for (const c of f.calls) {
    assert.equal(JSON.stringify(c).includes('SECRET-KEY'), c.host === 'api.twelvedata.com');
    assert.ok(!c.url.includes('SECRET-KEY'));
    assert.ok(!/@|https?:/.test(c.headers['user-agent']));
  }
});

test('a failing source leaves the others and the last good data alone', async () => {
  for (const host of ['api.open-meteo.com', 'api.weather.gov', 'calendar.example', 'api.twelvedata.com']) {
    for (const how of [500, new TypeError('x'), '<html>not what you wanted</html>']) {
      const e = env();
      await refresh(e, T0, net());
      const good = (await data(e, T0)).content;
      const lines = await quietly(() => refresh(e, later(60 * 24), net({ [host]: how, ...(host === 'api.twelvedata.com' ? {} : { 'api.twelvedata.com': BARS }) })));
      assert.ok(lines.length >= 1 || host === 'api.twelvedata.com', `${host} ${how}`);
      assert.deepEqual((await data(e, T0)).content.days[0].events, good.days[0].events);
      assert.deepEqual((await data(e, T0)).content.stock, good.stock);
    }
  }
});

test('stale data says so', async () => {
  const e = env();
  await refresh(e, T0, net());
  await quietly(() => refresh(e, later(180), net({ 'api.open-meteo.com': 500, 'api.weather.gov': 500, 'calendar.example': 500 })));
  const c = (await data(e, later(180))).content;
  assert.equal(c.weather.asOf, 'as of 8 AM');
  assert.deepEqual(c.notes, ['Family calendar as of 8 AM', 'Weather alerts as of 8 AM']);
  const next = (await data(e, later(60 * 24))).content;
  assert.equal(next.weather.now, null);                         // yesterday's temperature is not "now"
  assert.equal(next.weather.day.hi, 30);                        // but the forecast still covers today
  assert.deepEqual(next.alerts, [{ title: 'Winter Storm Warning', until: '6 PM' }]);   // the other has ended
});

test('a day of runs stays far below 1,000 KV writes, even with six calendars', async () => {
  const e = env({ CALENDARS: JSON.stringify([1, 2, 3, 4, 5, 6].map((n) => ({ label: `C${n}`, url: `https://calendar.example/${n}` }))) });
  const f = net();
  for (let m = 0; m < 1440; m += 15) await refresh(e, later(m), f);
  assert.ok(e.WALL.puts < 300, String(e.WALL.puts));
  assert.equal(f.hosts().filter((h) => h === 'api.open-meteo.com').length, 48);
  assert.deepEqual((await data(e, later(1439))).content.notes, []);
});

test('a changed calendar shows at the next run; a setting mistake is reported', async () => {
  const e = env();
  await refresh(e, T0, net());
  await refresh(e, later(15), net({ 'calendar.example': ICS.replace('Dentist', 'Doctor') }));
  assert.equal((await data(e, later(15))).content.days[0].events[0].title, 'Doctor');
  const bad = env({ CALENDARS: '[{"label"' });
  await quietly(async () => {
    await refresh(bad, T0, net());
    const c = (await data(bad, T0)).content;
    assert.ok(c.notes.includes('The calendar settings have a mistake') && !c.days[0].known && c.weather);
  });
});

test('missing settings: no stock key, no point, no calendars', async () => {
  const e = env({ TWELVE_DATA_KEY: undefined, LAT: undefined, CALENDARS: undefined }), f = net();
  await quietly(() => refresh(e, T0, f));
  assert.deepEqual(f.calls, []);
  await quietly(async () => {
    const c = (await data(e, T0)).content;
    assert.equal(c.stock, null);
    assert.equal(c.weather, null);
    assert.deepEqual(c.notes, ['No calendar is set up', 'Weather is not set up']);
  });
  assert.equal(parsePoint('', ''), null);
  assert.equal(parsePoint('91', '0'), null);
  assert.deepEqual(parsePoint(' 40.00004\n', '-100'), { lat: 40, lon: -100 });
});

test('stock: due half an hour after the New York close, in winter and summer time', () => {
  const rec = (date) => ({ symbol: 'VTI', data: { date } });
  assert.equal(stockDue(rec('2026-01-08'), 'VTI', new Date('2026-01-09T21:29Z')), false);
  assert.equal(stockDue(rec('2026-01-08'), 'VTI', new Date('2026-01-09T21:30Z')), true);
  assert.equal(stockDue(rec('2026-07-08'), 'VTI', new Date('2026-07-09T20:29Z')), false);
  assert.equal(stockDue(rec('2026-07-08'), 'VTI', new Date('2026-07-09T20:30Z')), true);
  assert.equal(stockDue(rec('2026-01-09'), 'VTI', new Date('2026-01-11T18:00Z')), false);    // Sunday
  assert.equal(stockDue(rec('2026-01-09'), 'OTHER', new Date('2026-01-11T18:00Z')), true);   // ticker changed
  assert.equal(expectedBarDate(new Date('2026-01-12T15:00Z')), '2026-01-09');                // Monday morning -> Friday
});

test('stock: once a day when it works; bounded tries on a holiday; then the next day', async () => {
  const e = env({ CALENDARS: '' });
  const calls = async (from, hours, table) => {
    const f = net(table);
    await quietly(async () => { for (let m = 0; m < hours * 60; m += 15) await refresh(e, new Date(Date.parse(from) + m * 60e3), f); });
    return f.calls.filter((c) => c.host === 'api.twelvedata.com').length;
  };
  assert.equal(await calls('2026-01-09T13:00Z', 8, {}), 1);                                                    // first ever run: yesterday's close
  const fri = { 'api.twelvedata.com': bars(['2026-01-09', 102], ['2026-01-08', 101]) };
  assert.equal(await calls('2026-01-09T21:00Z', 72, fri), 1);                                                  // Friday's close, quiet weekend
  const holiday = await calls('2026-01-12T21:15Z', 24, fri);                                                   // no bar for Monday
  assert.equal(holiday, 8);
  assert.equal(JSON.parse(e.WALL.m.get('stock')).data.date, '2026-01-09');
  assert.equal(await calls('2026-01-13T21:30Z', 1, { 'api.twelvedata.com': 500 }), 3);                         // Tuesday: fails ...
  assert.equal(await calls('2026-01-13T22:45Z', 20, { 'api.twelvedata.com': bars(['2026-01-13', 103], ['2026-01-12', 102]) }), 1);   // ... then works
  assert.equal(JSON.parse(e.WALL.m.get('stock')).data.date, '2026-01-13');
});

test('stock: unfinished and broken bars are ignored, in either order', () => {
  assert.deepEqual(parseStock(bars(['2026-01-09', 5], ['2026-01-08', 2], ['2026-01-07', 1]), '2026-01-08'), { date: '2026-01-08', closes: [1, 2] });
  assert.deepEqual(parseStock(bars(['2026-01-07', 1], ['2026-01-08', 2], ['x', 3]), '2026-01-08').closes, [1, 2]);
  assert.throws(() => parseStock({ status: 'error', code: 401, message: 'SECRET' }, '2026-01-08'), (e) => /401/.test(e.message) && !/SECRET/.test(e.message));
  assert.throws(() => parseStock({ values: [] }, '2026-01-08'));
});

test('odd weather and alert replies are refused, not stored', () => {
  for (const x of [null, {}, { daily: {} }, { daily: { time: ['2026-01-09'], temperature_2m_max: [null] } }]) assert.throws(() => parseWeather(x));
  assert.throws(() => parseAlerts({ title: 'Problem' }));
  assert.deepEqual(parseAlerts({ features: [] }), []);
});

test('local time helpers', () => {
  assert.equal(localParts(new Date('2026-01-09T05:00Z'), 'America/New_York').minutes, 0);
  assert.equal(new Date(wallToMs(Date.parse('2026-07-01T00:00Z'), 'America/New_York')).toISOString(), '2026-07-01T04:00:00.000Z');
});

test('sample data serves through the real handler, and src/ never imports it', async () => {
  for (const set of SETS) {
    const { env: e, kv } = await sampleKv(set, SAMPLE_NOW, sha256);
    e.WALL = memoryKv(kv);
    const d = await data(e, SAMPLE_NOW);
    assert.equal(d.content.date.weekday, 'Friday');
    assert.equal(d.content.days.length, 5);
  }
  const { readFileSync } = await import('node:fs');
  for (const f of ['index', 'lib', 'page']) assert.ok(!/\bdev\/|sample/i.test(readFileSync(new URL(`../src/${f}.js`, import.meta.url), 'utf8')));
});
