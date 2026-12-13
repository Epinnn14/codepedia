// Fails when the first download of the site grows past its budget, so pages that load on demand
// stay on demand. Run after `npm run build`; the numbers are gzip sizes.
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { gzipSync } from 'node:zlib';

const BUDGET_KB = { 'first JavaScript': 160, 'first CSS': 16 };
const dist = new URL('../dist/', import.meta.url).pathname;
const html = readFileSync(join(dist, 'index.html'), 'utf8');
const first = (ext) => [...html.matchAll(new RegExp(`(?:src|href)="[^"]*?(assets/[^"]+\\.${ext})"`, 'g'))].map((m) => m[1]);
const kb = (files) => files.reduce((sum, f) => sum + gzipSync(readFileSync(join(dist, f))).length, 0) / 1024;

let over = false;
for (const [what, files] of [['first JavaScript', first('js')], ['first CSS', first('css')]]) {
  const size = kb(files);
  const ok = size <= BUDGET_KB[what];
  over ||= !ok;
  console.log(`${ok ? '✓' : '✗'} ${what}: ${size.toFixed(1)} KB gzip (budget ${BUDGET_KB[what]} KB) ${files.join(', ')}`);
}
const js = readdirSync(join(dist, 'assets')).filter((f) => f.endsWith('.js'));
console.log(`  ${js.length} chunks load on demand`);
process.exit(over ? 1 : 0);
