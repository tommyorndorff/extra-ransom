// Time the calendar path on an invented 2,000-event file: npm run bench
// The result is this computer's time, not Cloudflare CPU time.

import { parseIcs, calendarRange } from '../src/lib.js';

const DAY = 86400e3;
const today = '2026-01-09', tz = 'America/New_York';
const stamp = (ms) => new Date(ms).toISOString().replace(/[-:]|\.\d+/g, '').slice(0, 15);
const filler = 'Notes that the worker throws away, folded over several lines as real exports do. '.repeat(4).replace(/(.{70})/g, '$1\r\n ');
const ev = (i, start, extra = '') => `BEGIN:VEVENT\r\nUID:${i}@bench\r\nDTSTAMP:20260101T000000Z\r\nSUMMARY:Event ${i}\r\nDTSTART;TZID=${tz}:${stamp(start)}\r\nDTEND;TZID=${tz}:${stamp(start + 3600e3)}\r\n${extra}DESCRIPTION:${filler}\r\nBEGIN:VALARM\r\nTRIGGER:-PT15M\r\nACTION:DISPLAY\r\nEND:VALARM\r\nEND:VEVENT\r\n`;
const RULES = ['FREQ=WEEKLY', 'FREQ=DAILY', 'FREQ=WEEKLY;INTERVAL=2;BYDAY=MO,WE', 'FREQ=MONTHLY;BYDAY=2TU', 'FREQ=YEARLY'];
const base = Date.parse('2026-01-09T14:00:00Z');
let body = '';
for (let i = 0; i < 1950; i++) body += ev(i, base + ((i * 37) % 2920 - 2800) * DAY);
for (let i = 0; i < 50; i++) body += ev(5000 + i, base - (200 + i * 70) * DAY, `RRULE:${RULES[i % 5]}\r\n`);
const zone = `BEGIN:VTIMEZONE\r\nTZID:${tz}\r\nBEGIN:DAYLIGHT\r\nDTSTART:20070311T020000\r\nRRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU\r\nTZOFFSETFROM:-0500\r\nTZOFFSETTO:-0400\r\nEND:DAYLIGHT\r\nBEGIN:STANDARD\r\nDTSTART:20071104T020000\r\nRRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU\r\nTZOFFSETFROM:-0400\r\nTZOFFSETTO:-0500\r\nEND:STANDARD\r\nEND:VTIMEZONE\r\n`;
const text = `BEGIN:VCALENDAR\r\nVERSION:2.0\r\n${zone}${body}END:VCALENDAR\r\n`;

const times = [];
let found = 0;
for (let i = 0; i < 41; i++) {
  const t = performance.now();
  found = parseIcs(text, { ...calendarRange(today), tz }).events.length;
  times.push(performance.now() - t);
}
const warm = times.slice(1).sort((a, b) => a - b);
console.log(`${(text.length / 1e6).toFixed(1)} MB, 2,000 events (50 repeating), ${found} in range`);
console.log(`first run ${times[0].toFixed(1)} ms, median of the next 40 ${warm[20].toFixed(1)} ms (this computer, not Cloudflare CPU time)`);
