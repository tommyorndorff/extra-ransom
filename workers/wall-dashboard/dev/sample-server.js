// Local preview with invented data and a fixed date, through the worker's real request handler:
//   npm run sample                  normal day
//   npm run sample -- busy          (or alert, bare, stale)
// It listens on this computer only. PORT changes the port.

import { createServer } from 'node:http';
import { handle } from '../src/index.js';
import { sha256 } from '../src/lib.js';
import { SETS, SAMPLE_NOW, SAMPLE_TOKEN, sampleKv, memoryKv } from './sample-data.js';

const set = process.argv[2] || 'normal';
if (!SETS.includes(set)) { console.error(`Unknown set "${set}". Use one of: ${SETS.join(', ')}`); process.exit(1); }
const port = Number(process.env.PORT) || 8790;
const { env, kv } = await sampleKv(set, SAMPLE_NOW, sha256);
env.WALL = memoryKv(kv);

createServer(async (req, res) => {
  try {
    const r = await handle(new Request(`http://localhost:${port}${req.url}`, { method: req.method, headers: { cookie: req.headers.cookie || '' } }), env, SAMPLE_NOW);
    res.writeHead(r.status, Object.fromEntries(r.headers));
    res.end(await r.text());
  } catch (e) { console.error(e); res.writeHead(500); res.end(); }
}).listen(port, '127.0.0.1', () => {
  console.log(`Sample "${set}": http://localhost:${port}/api/wall/open?t=${SAMPLE_TOKEN}`);
});
