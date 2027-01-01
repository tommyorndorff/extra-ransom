// Invented data for local previews and tests. Nothing in src/ imports this file, so the deployed
// worker has no sample mode to switch on.

import { addDays, localParts, wallToMs, calendarRange, expectedBarDate } from '../src/lib.js';

export const SETS = ['normal', 'busy', 'alert', 'bare', 'stale'];
export const SAMPLE_TZ = 'America/New_York';
// Friday, January 9, 2026, 7:10 am. Any date would do; a fixed one keeps screenshots repeatable.
export const SAMPLE_NOW = new Date('2026-01-09T12:10:00Z');
export const SAMPLE_TOKEN = 'sample-token-for-local-preview-only-0000';

const CALENDARS = [
  { label: 'Family', color: '#c0392b', url: 'https://calendar.invalid/family.ics' },
  { label: 'Kids', color: '#1f5fbf', url: 'https://calendar.invalid/kids.ics' },
  { label: 'House', color: '#2e8b3d', url: 'https://calendar.invalid/house.ics' },
];

// [calendar, day, start 'HH:MM' | null for all day, hours (or days), title]
const NORMAL = [
  [2, 0, null, 1, 'Recycling day'],
  [0, 0, '09:00', 1, 'Dentist'],
  [1, 0, '15:30', 1.5, 'Swim practice'],
  [0, 0, '18:30', 2, 'Dinner with the neighbors'],
  [1, 1, '10:00', 1, 'Soccer game'],
  [0, 1, '17:00', 3, 'Board game night'],
  [0, 2, '11:00', 2, 'Brunch'],
  [1, 3, null, 1, 'School starts'],
  [0, 3, '19:00', 1, 'Book club'],
];
const BUSY = [
  ...NORMAL,
  [0, -1, null, 4, 'Grandparents visiting'],
  [0, 0, '06:00', 0.5, 'Early run'],
  [1, 0, '08:00', 0.5, 'Bus leaves early today'],
  [0, 0, '10:30', 1, 'Call the insurance company about the renewal and the new policy documents'],
  [0, 0, '12:30', 1, 'Lunch'],
  [2, 0, '13:00', 3, 'Furnace service'],
  [1, 0, '16:30', 1, 'Piano lesson'],
  [0, 0, '20:00', 1, 'Pack for the weekend'],
  [0, 0, '21:30', 3, 'Late movie'],
  [1, 1, '08:30', 1, 'Orthodontist appointment follow-up'],
  [0, 1, '12:00', 1, 'Farmers market'],
  [2, 1, '14:00', 2, 'Gutter cleaning'],
  [1, 1, '15:00', 2, 'Birthday party at the climbing gym'],
  [2, 2, null, 1, 'Change the air filters'],
  [1, 2, '15:00', 1, 'Practice'],
  [0, 3, '08:00', 1, 'Carpool'],
  [1, 3, '15:30', 1, 'Swim practice'],
  [0, 4, '07:30', 1, 'Breakfast meeting'],
  [1, 4, '16:00', 1, 'Parent-teacher conferences'],
  [2, 4, '17:30', 1, 'Plumber'],
];

// The worker's settings and KV records for one sample set, as if fetched at `now`.
export function sample(set, now = SAMPLE_NOW) {
  const tz = SAMPLE_TZ;
  const today = localParts(now, tz).date;
  const at = (day, hhmm) => wallToMs(Date.parse(`${addDays(today, day)}T${hhmm}:00Z`), tz);
  const fetchedAt = +now - (set === 'stale' ? 20 * 3600e3 : 5 * 60e3);
  const env = {
    WALL_TOKEN: SAMPLE_TOKEN, CALENDARS: JSON.stringify(CALENDARS), TWELVE_DATA_KEY: 'sample',
    LAT: '40.0', LON: '-100.0', SYMBOL: 'VTI', TZ: tz,
  };
  if (set === 'bare') return { env: { ...env, TWELVE_DATA_KEY: '' }, kv: weatherAndAlerts(), eventsFor: () => record([]), calendars: CALENDARS };

  const list = set === 'busy' ? BUSY : NORMAL;
  const kv = weatherAndAlerts();
  const closes = [0, 1.2, 0.7, 2.1, 1.6, 2.9, 3.4, 2.2, 1.1, 1.9, 3.3, 4.1, 3.8, 4.9, 5.6, 4.7, 5.2, 6.3, 6.1, 5.4, 4.4, 5.1, 6.4, 7.2, 7.9, 7.1, 7.6, 8.3, 8.0, 8.9].map((d) => 100 + d);
  kv.stock = { symbol: 'VTI', fetchedAt, tries: null, data: { date: expectedBarDate(now), closes } };
  return { env, kv, calendars: CALENDARS, eventsFor };

  function record(events) { return { fetchedAt, ...calendarRange(today), source: 'sample', events }; }
  function eventsFor(i) {
    return record(list.filter((e) => e[0] === i).map(([, day, start, len, title]) => (start
      ? { title, allDay: false, start: at(day, start), end: at(day, start) + len * 3600e3 }
      : { title, allDay: true, start: addDays(today, day), end: addDays(today, day + len) })));
  }
  function weatherAndAlerts() {
    const wx = [['partly', 'Partly cloudy', 41, 28, 10], ['rain', 'Rain', 44, 33, 80], ['snow', 'Snow', 35, 22, 70], ['cloudy', 'Cloudy', 38, 20, 20],
      ['clear', 'Clear', 45, 24, 0], ['fog', 'Fog', 47, 30, 10], ['storm', 'Thunderstorms', 52, 38, 60], ['drizzle', 'Drizzle', 50, 36, 40]];
    const days = {};
    wx.forEach(([icon, text, hi, lo, pop], i) => { days[addDays(today, i)] = { icon, text, hi, lo, pop, sunrise: 450 + i, sunset: 1028 + i }; });
    const alerts = set === 'busy' || set === 'alert'
      ? [{ title: 'Winter Storm Warning', ends: at(1, '18:00'), rank: 1 }, { title: 'Wind Advisory', ends: at(0, '22:00'), rank: 2 }] : [];
    return { weather: { fetchedAt, data: { now: { temp: 34, icon: 'partly', text: 'Partly cloudy' }, days } }, alerts: { fetchedAt, data: alerts } };
  }
}

// { key: value } exactly as the worker stores it.
export async function sampleKv(set, now, sha256) {
  const s = sample(set, now);
  const kv = { ...s.kv };
  for (let i = 0; i < s.calendars.length; i++) kv[`cal:${(await sha256(s.calendars[i].url)).slice(0, 24)}`] = s.eventsFor(i);
  return { env: s.env, kv };
}

export function memoryKv(initial = {}) {
  const m = new Map(Object.entries(initial).map(([k, v]) => [k, JSON.stringify(v)]));
  return {
    m, puts: 0,
    async get(k, type) { const v = m.get(k); return v === undefined ? null : type === 'json' ? JSON.parse(v) : v; },
    async put(k, v) { this.puts++; m.set(k, v); },
  };
}
