import test from 'node:test';
import assert from 'node:assert/strict';
import { parseIcs, mayMatter, prefilter, parseCalendars, normalizeCalendarUrl, calendarRange, cleanTitle, buildView, wallToMs } from '../src/lib.js';

const TZ = 'America/New_York';
const NY = `BEGIN:VTIMEZONE
TZID:America/New_York
BEGIN:DAYLIGHT
DTSTART:20070311T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU
TZOFFSETFROM:-0500
TZOFFSETTO:-0400
TZNAME:EDT
END:DAYLIGHT
BEGIN:STANDARD
DTSTART:20071104T020000
RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU
TZOFFSETFROM:-0400
TZOFFSETTO:-0500
TZNAME:EST
END:STANDARD
END:VTIMEZONE`;
let uid = 0;
const ev = (s) => `BEGIN:VEVENT\n${/^UID/m.test(s) ? '' : `UID:u${uid++}\n`}${/^SUMMARY/m.test(s) ? '' : 'SUMMARY:Event\n'}${s.trim()}\nEND:VEVENT`;
const ics = (...evs) => ['BEGIN:VCALENDAR', 'VERSION:2.0', NY, ...evs, 'END:VCALENDAR', ''].join('\n').replace(/\n/g, '\r\n');
// Range for a fetch on Friday 2026-01-09: 2026-01-08 to 2026-01-16.
const R = { ...calendarRange('2026-01-09'), tz: TZ };
const run = (text, r = R) => parseIcs(text, r).events;
const starts = (events) => events.map((e) => (e.allDay ? e.start : new Date(e.start).toISOString().slice(0, 16)));

test('calendarRange covers yesterday, the five days shown and three spare', () => {
  assert.deepEqual(calendarRange('2026-01-09'), { from: '2026-01-08', to: '2026-01-16' });
});

test('a plain timed event; only title and times are kept', () => {
  const [e, ...rest] = run(ics(ev(`SUMMARY:Dentist\\, again
DTSTART;TZID=America/New_York:20260109T090000
DTEND;TZID=America/New_York:20260109T100000
LOCATION:SECRET-PLACE
DESCRIPTION:SECRET-NOTE
ATTENDEE:mailto:someone@example.com
BEGIN:VALARM
TRIGGER:-PT15M
DURATION:PT5M
SUMMARY:SECRET-ALARM
END:VALARM`)));
  assert.equal(rest.length, 0);
  assert.deepEqual(e, { title: 'Dentist, again', allDay: false, start: Date.parse('2026-01-09T14:00Z'), end: Date.parse('2026-01-09T15:00Z') });
});

test('UTC, floating, IANA name without a VTIMEZONE, and unknown zone', () => {
  assert.deepEqual(starts(run(ics(ev('DTSTART:20260109T140000Z')))), ['2026-01-09T14:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART:20260109T090000')))), ['2026-01-09T14:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;TZID=Europe/Paris:20260109T150000')))), ['2026-01-09T14:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;TZID=Nowhere Time:20260109T090000')))), ['2026-01-09T14:00']);
});

test('a custom VTIMEZONE is honoured, and does not leak into another calendar', () => {
  const zone = 'BEGIN:VTIMEZONE\nTZID:House Time\nBEGIN:STANDARD\nDTSTART:19700101T000000\nTZOFFSETFROM:+0300\nTZOFFSETTO:+0300\nEND:STANDARD\nEND:VTIMEZONE';
  const e = ev('DTSTART;TZID=House Time:20260109T120000');
  assert.deepEqual(starts(run(ics(zone, e))), ['2026-01-09T09:00']);
  assert.deepEqual(starts(run(ics(e))), ['2026-01-09T17:00']);
});

test('a time the spring clock change skips uses the offset from before it', () => {
  const r = { ...calendarRange('2027-03-13'), tz: TZ };
  assert.deepEqual(starts(run(ics(ev(`DTSTART;TZID=America/New_York:20270314T023000
DTEND;TZID=America/New_York:20270314T033000`)), r)), ['2027-03-14T07:30']);
  const day = (h, m = 0) => Date.UTC(2027, 2, 14, h, m);
  assert.equal(wallToMs(day(1, 59), TZ), day(6, 59));
  assert.equal(wallToMs(day(2), TZ), day(7));
  assert.equal(wallToMs(day(3), TZ), day(7));
  assert.equal(wallToMs(Date.UTC(2027, 10, 7, 3), TZ), Date.UTC(2027, 10, 7, 8));
});

test('weekly across both clock changes keeps its wall-clock time', () => {
  const t = ics(ev('DTSTART;TZID=America/New_York:20260104T090000\nDURATION:PT1H\nRRULE:FREQ=WEEKLY'));
  assert.deepEqual(starts(run(t, { ...calendarRange('2026-03-02'), tz: TZ })), ['2026-03-01T14:00', '2026-03-08T13:00']);
  assert.deepEqual(starts(run(t, { ...calendarRange('2026-10-26'), tz: TZ })), ['2026-10-25T13:00', '2026-11-01T14:00']);
});

test('EXDATE, by instant, in UTC and by plain date', () => {
  const t = ics(ev(`DTSTART;TZID=America/New_York:20260105T090000
RRULE:FREQ=DAILY
EXDATE;TZID=America/New_York:20260109T090000,20260110T090000
EXDATE:20260111T140000Z
EXDATE;VALUE=DATE:20260112`));
  assert.deepEqual(starts(run(t)).map((s) => s.slice(8, 10)), ['08', '13', '14', '15', '16']);
});

test('overrides: moved, renamed, moved in from outside, moved out, cancelled', () => {
  const o = (rid, start, extra = '') => ev(`UID:series\nRECURRENCE-ID;TZID=America/New_York:${rid}\nDTSTART;TZID=America/New_York:${start}\n${extra}`);
  const t = ics(
    ev('UID:series\nSUMMARY:Class\nDTSTART;TZID=America/New_York:20251201T160000\nDURATION:PT1H\nRRULE:FREQ=DAILY;UNTIL=20260301T000000Z'),
    o('20260109T160000', '20260109T180000', 'SUMMARY:Class moved'),
    o('20260210T160000', '20260110T080000', 'SUMMARY:Class from February'),
    o('20260111T160000', '20260401T160000', 'SUMMARY:Class in April'),
    o('20260112T160000', '20260112T160000', 'STATUS:CANCELLED'),
  );
  assert.deepEqual(run(t).map((e) => `${new Date(e.start).toISOString().slice(8, 16)} ${e.title}`), [
    '08T21:00 Class', '09T23:00 Class moved', '10T13:00 Class from February', '10T21:00 Class',
    '13T21:00 Class', '14T21:00 Class', '15T21:00 Class', '16T21:00 Class']);
});

test('an override written in UTC still matches, and the newest SEQUENCE wins', () => {
  const t = ics(
    ev('UID:s\nDTSTART;TZID=America/New_York:20260109T160000\nRRULE:FREQ=DAILY;COUNT=1'),
    ev('UID:s\nSEQUENCE:3\nRECURRENCE-ID:20260109T210000Z\nDTSTART:20260109T230000Z'),
    ev('UID:s\nSEQUENCE:1\nRECURRENCE-ID:20260109T210000Z\nDTSTART:20260109T220000Z'));
  assert.deepEqual(starts(run(t)), ['2026-01-09T23:00']);
});

test('cancelled series and one-offs disappear', () => {
  assert.deepEqual(run(ics(ev('DTSTART:20260109T140000Z\nSTATUS:CANCELLED'), ev('DTSTART:20260101T140000Z\nRRULE:FREQ=DAILY\nSTATUS:CANCELLED'))), []);
});

test('RDATE adds dates, and EXDATE can remove one', () => {
  assert.deepEqual(starts(run(ics(ev('DTSTART:20200101T140000Z\nRDATE:20260109T140000Z,20260110T150000Z\nEXDATE:20260110T150000Z')))), ['2026-01-09T14:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;TZID=America/New_York:20200101T090000\nRDATE:20260109T140000Z')))), ['2026-01-09T14:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART:20200101T140000Z\nRDATE;VALUE=PERIOD:20260109T140000Z/PT1H')))), ['2026-01-09T14:00']);
});

test('all-day and multi-day events end the day before DTEND', () => {
  assert.deepEqual(run(ics(ev('DTSTART;VALUE=DATE:20260109\nDTEND;VALUE=DATE:20260112'))), [{ title: 'Event', allDay: true, start: '2026-01-09', end: '2026-01-12' }]);
  assert.deepEqual(run(ics(ev('DTSTART;VALUE=DATE:20260109'))), [{ title: 'Event', allDay: true, start: '2026-01-09', end: '2026-01-10' }]);
  assert.deepEqual(run(ics(ev('DTSTART;VALUE=DATE:20260105\nDTEND;VALUE=DATE:20260108'))), []);          // over by the 8th
  assert.equal(run(ics(ev('DTSTART;VALUE=DATE:20250901\nDTEND;VALUE=DATE:20260601'))).length, 1);        // spans the window
  assert.equal(run(ics(ev('DTSTART;VALUE=DATE:20250901\nDURATION:P40W'))).length, 1);
});

test('UNTIL: last occurrence included in a zone ahead of UTC; all-day UNTIL is inclusive', () => {
  assert.deepEqual(starts(run(ics(ev('DTSTART;TZID=Europe/Paris:20260101T090000\nRRULE:FREQ=DAILY;UNTIL=20260109T080000Z')))), ['2026-01-08T08:00', '2026-01-09T08:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;VALUE=DATE:20260101\nRRULE:FREQ=DAILY;UNTIL=20260109')))), ['2026-01-08', '2026-01-09']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;VALUE=DATE:20260101\nRRULE:FREQ=DAILY;UNTIL=20260110T045959Z')))), ['2026-01-08', '2026-01-09']);
});

test('old unbounded rules jump to the window without losing their phase', () => {
  const t0 = performance.now();
  assert.deepEqual(starts(run(ics(ev('DTSTART;TZID=America/New_York:19800102T090000\nRRULE:FREQ=DAILY;INTERVAL=3')))).length, 3);
  // Mondays and Thursdays every other week from Mon 2006-01-02: 2026-01-12 is 1,045 weeks on, an odd
  // number, so the week of the 5th is on and the week of the 12th is off.
  assert.deepEqual(starts(run(ics(ev('DTSTART;TZID=America/New_York:20060102T090000\nRRULE:FREQ=WEEKLY;INTERVAL=2;BYDAY=MO,TH')))), ['2026-01-08T14:00']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;VALUE=DATE:16040112\nRRULE:FREQ=YEARLY')))), ['2026-01-12']);   // Apple's "no year" birthday
  assert.deepEqual(starts(run(ics(ev('DTSTART:20150101T000000Z\nRRULE:FREQ=DAILY;COUNT=10')))), []);
  assert.ok(performance.now() - t0 < 500);
});

test('the jump agrees with counting from the start, for every kind of rule', () => {
  for (const rule of ['DAILY;INTERVAL=5', 'DAILY;BYDAY=MO,WE', 'WEEKLY;INTERVAL=3', 'WEEKLY;INTERVAL=2;BYDAY=SU,SA;WKST=SU', 'WEEKLY;INTERVAL=2;BYDAY=SU,SA;WKST=MO', 'WEEKLY;BYDAY=TU,FR',
    'MONTHLY', 'MONTHLY;INTERVAL=5', 'MONTHLY;BYDAY=2TU', 'MONTHLY;BYDAY=-1FR', 'MONTHLY;BYMONTHDAY=-1,10', 'MONTHLY;INTERVAL=2;BYDAY=MO,TU,WE,TH,FR;BYSETPOS=-1', 'YEARLY;BYMONTH=1;BYDAY=2MO', 'YEARLY', 'YEARLY;INTERVAL=2;BYMONTH=1,3,6;BYMONTHDAY=9,20']) {
    const e = (c) => ics(ev(`DTSTART;TZID=America/New_York:20240214T090000\nRRULE:FREQ=${rule}${c}`));
    for (const day of ['2026-01-09', '2026-03-05', '2026-06-20']) {
      const r = { ...calendarRange(day), tz: TZ };
      assert.deepEqual(run(e(''), r), run(e(';COUNT=5000'), r), `${rule} ${day}`);
    }
  }
});

test('monthly and yearly rules', () => {
  assert.deepEqual(starts(run(ics(ev('DTSTART;VALUE=DATE:20200114\nRRULE:FREQ=MONTHLY;BYDAY=2WE')))), ['2026-01-14']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;VALUE=DATE:20200130\nRRULE:FREQ=MONTHLY;BYDAY=MO,TU,WE,TH,FR;BYSETPOS=7')))), ['2026-01-09']);
  assert.deepEqual(starts(run(ics(ev('DTSTART;VALUE=DATE:20100110\nRRULE:FREQ=YEARLY')))), ['2026-01-10']);
});

test('rules that can never match, or make no sense, return instead of hanging', () => {
  const t0 = performance.now();
  for (const r of ['FREQ=DAILY;BYMONTH=2;BYMONTHDAY=30', 'FREQ=DAILY;INTERVAL=7;BYDAY=TU', 'FREQ=MONTHLY;BYMONTH=2;BYMONTHDAY=30', 'FREQ=MONTHLY;BYDAY=MO;BYSETPOS=9',
    'FREQ=SECONDLY;BYMONTH=3', 'FREQ=HOURLY', 'FREQ=DAILY;COUNT=999999999', 'FREQ=YEARLY;BYWEEKNO=53;BYMONTH=6', 'FREQ=WEEKLY;BYMONTH=13', 'FREQ=NEVER']) {
    run(ics(ev(`DTSTART:20200106T090000Z\nRRULE:${r}`)));
  }
  assert.ok(performance.now() - t0 < 2000);
});

test('one broken event does not lose the calendar', () => {
  const good = ev('SUMMARY:Good\nDTSTART:20260109T140000Z');
  for (const bad of [ev('SUMMARY:No start'), ev('DTSTART:banana'), ev('DTSTART:20261399T990000Z'), ev('DTSTART:20260109T140000Z\nRRULE:FREQ=SOMETIMES'),
    ev('DTSTART:20260109T140000Z\nRRULE'), 'BEGIN:VEVENT\nDTSTART:20260109T140000Z\nSUMMARY:Never closed']) {
    assert.ok(run(ics(bad, good)).some((e) => e.title === 'Good'), bad);
    assert.ok(run(ics(good, bad)).some((e) => e.title === 'Good'), bad);
  }
  assert.ok(parseIcs(ics(ev('DTSTART:banana'), good), R).skipped >= 1);
});

test('folded lines, LF endings and a title that looks like calendar syntax', () => {
  const t = ics(ev('SUMMARY:Lunch with the whole\n  team\nDTSTART;TZID=America/New_\n York:20260109T120000'), ev('SUMMARY:BEGIN:VEVENT RRULE:x\nDTSTART:20260109T190000Z'));
  for (const x of [t, t.replace(/\r/g, '')]) assert.deepEqual(run(x).map((e) => e.title), ['Lunch with the whole team', 'BEGIN:VEVENT RRULE:x']);
});

test('a page that is not a calendar, or is cut off, is an error and not an empty calendar', () => {
  assert.throws(() => run('<html>Sign in</html>'), /complete calendar/);
  assert.throws(() => run(ics(ev('DTSTART:20260109T140000Z')).slice(0, -30)), /complete calendar/);
  assert.deepEqual(run(ics()), []);
});

test('prefilter drops only one-off events well outside the range', () => {
  const keep = (s) => mayMatter(`\n${s}`, R.from, R.to);
  assert.equal(keep('DTSTART:20200101T090000Z\nDTEND:20200101T100000Z'), false);
  assert.equal(keep('DTSTART;TZID=America/New_York:20270101T090000'), false);
  assert.equal(keep('DTSTART:20200101T090000Z\nDURATION:PT1H'), false);
  for (const s of ['DTSTART:20000101T090000Z\nRRULE:FREQ=YEARLY', 'DTSTART:20000101T090000Z\nRDATE:20260109T090000Z', 'DTSTART:20300101T090000Z\nRECURRENCE-ID:20260109T090000Z',
    'DTSTART;VALUE=DATE:20200101\nDTEND;VALUE=DATE:20300101', 'DTSTART;VALUE=DATE:20200101\nDURATION:P900W', 'DTSTART:garbage', 'SUMMARY:x', 'DTSTART:20200101T090000Z\nDTEND:garbage',
    'DTSTART:20260107T235959Z', 'DTSTART:20260118T000000Z', 'rrule:FREQ=DAILY\nDTSTART:20000101T090000Z']) assert.equal(keep(s), true, s);
});

test('prefilter never changes the result: random one-offs with and without it', () => {
  let seed = 7;
  const rnd = (n) => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % n; };
  const stamp = (ms, day) => new Date(ms).toISOString().replace(/[-:]|\.\d+/g, '').slice(0, day ? 8 : 16);
  const evs = [];
  for (let i = 0; i < 400; i++) {
    const a = Date.parse('2026-01-12T00:00Z') + (rnd(60 * 24) - 30 * 24) * 3600e3, b = a + rnd(i % 5 ? 30 : 900) * 3600e3, day = i % 3 === 0;
    evs.push(ev(`SUMMARY:E${i}\n${day ? 'DTSTART;VALUE=DATE' : 'DTSTART'}:${stamp(a, day)}\n${day ? 'DTEND;VALUE=DATE' : 'DTEND'}:${stamp(b, day)}`));
  }
  const plain = run(ics(...evs));
  const forced = run(ics(...evs.map((e) => e.replace('END:VEVENT', 'RDATE:19990101T000000Z\nEND:VEVENT'))));   // RDATE defeats the filter
  const key = (l) => l.map((e) => JSON.stringify(e)).sort();
  assert.ok(plain.length > 50);
  assert.deepEqual(key(plain), key(forced));
  assert.ok(prefilter(ics(...evs), R.from, R.to).kept.length < 300);
});

test('titles are cleaned and capped, and events are capped', () => {
  assert.equal(cleanTitle('  a\u0000\n b\u202e '), 'a b');
  assert.equal([...cleanTitle('😀'.repeat(300))].length, 120);
  assert.equal(run(ics(ev('SUMMARY: \nDTSTART:20260109T140000Z')))[0].title, 'Busy');
  const r = parseIcs(ics(...Array.from({ length: 450 }, () => ev('DTSTART:20260109T140000Z'))), R);
  assert.equal(r.events.length, 400);
  assert.equal(r.capped, true);
});

test('CALENDARS: webcal becomes https, and errors never quote the secret', () => {
  assert.equal(normalizeCalendarUrl('webcal://calendar.example/abc'), 'https://calendar.example/abc');
  assert.equal(normalizeCalendarUrl('http://calendar.example/abc'), 'https://calendar.example/abc');
  for (const bad of ['file:///etc/passwd', 'nonsense', '', null]) assert.equal(normalizeCalendarUrl(bad), null);
  assert.deepEqual(parseCalendars('[{"label":"Family","color":"#c0392b","url":"webcal://calendar.example/a"},{"color":"red;x","url":"https://calendar.example/b"}]'),
    [{ label: 'Family', color: '#c0392b', url: 'https://calendar.example/a' }, { label: 'Calendar 2', color: '#000000', url: 'https://calendar.example/b' }]);
  assert.deepEqual(parseCalendars(''), []);
  for (const bad of ['{"SECRET', '{"url":"SECRET"}', '[{"url":"SECRET"}]', JSON.stringify(Array(7).fill({ url: 'https://SECRET.example' }))]) {
    assert.throws(() => parseCalendars(bad), (e) => !e.message.includes('SECRET'));
  }
});

// ---------- The view ----------

const view = (now, events, extra = {}) => buildView({
  now: new Date(now), tz: TZ, weather: null, alerts: null, hasPoint: false, stock: null, symbol: 'VTI', hasStockKey: false, calendarError: false,
  calendars: [{ label: 'Family', color: '#000', rec: { fetchedAt: Date.parse('2026-01-09T12:00Z'), ...calendarRange('2026-01-09'), events } }], ...extra,
});
const at = (s) => wallToMs(Date.parse(`${s}:00Z`), TZ);

test('midnight: today moves on without a new fetch', () => {
  const events = [{ title: 'A', allDay: false, start: at('2026-01-09T09:00'), end: at('2026-01-09T10:00') }, { title: 'B', allDay: true, start: '2026-01-10', end: '2026-01-11' }];
  const before = view('2026-01-10T04:59:00Z', events), after = view('2026-01-10T05:00:00Z', events);
  assert.equal(before.content.date.iso, '2026-01-09');
  assert.deepEqual([before.content.days[0].events[0].title, before.content.days[1].events[0].title], ['A', 'B']);
  assert.equal(before.next_day_s, 60);
  assert.equal(after.content.date.weekday, 'Saturday');
  assert.deepEqual(after.content.days[0].events.map((e) => e.title), ['B']);
  assert.equal(after.next_day_s, 86400);
  assert.equal(after.content.days.length, 5);
  assert.ok(after.content.days.every((d) => d.known));
});

test('days beyond the stored range are unknown, not empty', () => {
  const v = view('2026-01-14T15:00:00Z', []);
  assert.deepEqual(v.content.days.map((d) => d.known), [true, true, true, false, false]);
  assert.deepEqual(v.content.notes.filter((n) => /alendar/.test(n)), ['Family calendar as of Fri 7 AM']);
  const none = view('2026-01-09T15:00:00Z', [], { calendars: [{ label: 'Family', color: '#000', rec: null }] });
  assert.equal(none.content.days[0].known, false);
});

test('multi-day and past-midnight events appear on each day they touch', () => {
  const v = view('2026-01-09T12:00:00Z', [
    { title: 'Trip', allDay: true, start: '2026-01-08', end: '2026-01-11' },
    { title: 'Party', allDay: false, start: at('2026-01-09T21:00'), end: at('2026-01-10T01:00') },
    { title: 'To midnight', allDay: false, start: at('2026-01-09T22:00'), end: at('2026-01-10T00:00') },
    { title: 'Long', allDay: false, start: at('2026-01-10T12:00'), end: at('2026-01-12T12:30') },
  ]);
  const text = v.content.days.map((d) => d.events.map((e) => `${e.time || '-'} ${e.title}`));
  assert.deepEqual(text, [['- Trip', '9 PM Party', '10 PM To midnight'], ['- Trip', 'to 1 AM Party', '12 PM Long'], ['- Long'], ['to 12:30 PM Long'], []]);
});

test('a 23-hour day (clocks go forward) still sorts its events right', () => {
  const v = view('2026-03-08T04:30:00Z', [
    { title: 'Late', allDay: false, start: at('2026-03-08T23:30'), end: at('2026-03-08T23:45') },
    { title: 'Next', allDay: false, start: at('2026-03-09T00:00'), end: at('2026-03-09T01:00') }]);
  assert.deepEqual(v.content.days.slice(1, 3).map((d) => d.events.map((e) => `${e.time} ${e.title}`)), [['11:30 PM Late'], ['12 AM Next']]);
});

test('finished events are marked, today only', () => {
  const e = [{ title: 'A', allDay: false, start: at('2026-01-09T09:00'), end: at('2026-01-09T10:00') }, { title: 'R', allDay: false, start: at('2026-01-09T09:45'), end: at('2026-01-09T09:45') }];
  assert.deepEqual(view(at('2026-01-09T10:00'), e).content.days[0].events.map((x) => x.ended), [true, false]);
});

test('the view holds nothing that changes from one minute to the next', () => {
  const a = view('2026-01-09T15:01:00Z', []), b = view('2026-01-09T15:16:00Z', []);
  assert.deepEqual(a.content, b.content);
});
