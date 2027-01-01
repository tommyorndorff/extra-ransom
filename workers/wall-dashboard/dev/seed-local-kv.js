// Put invented data, dated from today, into wrangler's LOCAL KV, for `npm run dev`:
//   npm run seed            (or: npm run seed -- busy)
// It also writes a .dev.vars with dummy settings, unless there is one already.

import { execFileSync } from 'node:child_process';
import { existsSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { sha256 } from '../src/lib.js';
import { SETS, sampleKv } from './sample-data.js';

const set = process.argv[2] || 'normal';
if (!SETS.includes(set)) { console.error(`Unknown set "${set}". Use one of: ${SETS.join(', ')}`); process.exit(1); }
const { env, kv } = await sampleKv(set, new Date(), sha256);
if (existsSync('.dev.vars')) console.log('Keeping your .dev.vars. The sample events show only if it has the sample CALENDARS.');
else writeFileSync('.dev.vars', ['WALL_TOKEN', 'CALENDARS', 'TWELVE_DATA_KEY', 'LAT', 'LON'].map((k) => `${k}='${env[k]}'\n`).join(''));
const dir = mkdtempSync(join(tmpdir(), 'wall-seed-'));
try {
  const file = join(dir, 'kv.json');
  writeFileSync(file, JSON.stringify(Object.entries(kv).map(([key, v]) => ({ key, value: JSON.stringify(v) }))));
  // --local is fixed here: this script can't write to the real store.
  execFileSync('npx', ['wrangler', 'kv', 'bulk', 'put', file, '--binding', 'WALL', '--local', '--persist-to', '.wrangler/state'], { stdio: 'inherit' });
} finally { rmSync(dir, { recursive: true }); }
console.log(`Now run "npm run dev" and open http://localhost:8787/api/wall/open?t=${env.WALL_TOKEN}`);
