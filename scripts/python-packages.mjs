// The Python data chapters import NumPy, pandas and matplotlib. Their wheels are not in the pyodide
// npm package, so this takes them from the Pyodide release once and keeps them in .cache/:
//   npm run python-packages                       download the release (about 400 MB, once)
//   PYODIDE_TARBALL=path npm run python-packages  use a tarball you already have
// copy-runtimes then puts them next to Pyodide in public/rt/pyodide, and the example checks load
// them in Node from .cache/pyodide-node.
import { cpSync, createWriteStream, existsSync, mkdirSync, readdirSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { Readable } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const pkgDir = join(root, 'node_modules', 'pyodide');
const version = JSON.parse(readFileSync(join(pkgDir, 'package.json'), 'utf8')).version;
export const WANT = ['numpy', 'pandas', 'matplotlib'];
const cache = join(root, '.cache');
const out = join(cache, 'pyodide-packages');

const lock = JSON.parse(readFileSync(join(pkgDir, 'pyodide-lock.json'), 'utf8'));
const need = new Set();
const walk = (n) => {
  if (need.has(n)) return;
  need.add(n);
  for (const d of lock.packages[n].depends ?? []) walk(d);
};
WANT.forEach(walk);
const files = [...need].map((n) => lock.packages[n].file_name);

const have = existsSync(out) && files.every((f) => existsSync(join(out, f)));
if (!have) {
  let tarball = process.env.PYODIDE_TARBALL;
  if (!tarball) {
    mkdirSync(cache, { recursive: true });
    tarball = join(cache, `pyodide-${version}.tar.bz2`);
    if (!existsSync(tarball)) {
      const url = `https://github.com/pyodide/pyodide/releases/download/${version}/pyodide-${version}.tar.bz2`;
      console.log(`python-packages: downloading ${url} (about 400 MB, once)`);
      const res = await fetch(url);
      if (!res.ok) throw new Error(`download failed: ${res.status}`);
      await pipeline(Readable.fromWeb(res.body), createWriteStream(tarball + '.part'));
      renameSync(tarball + '.part', tarball);
    }
  }
  const tmp = join(cache, 'extract');
  rmSync(tmp, { recursive: true, force: true });
  mkdirSync(tmp, { recursive: true });
  console.log(`python-packages: extracting ${files.length} wheels (${[...need].sort().join(', ')})`);
  execFileSync('tar', ['-xjf', tarball, '-C', tmp, ...files.map((f) => `pyodide/${f}`)], { stdio: 'inherit' });
  rmSync(out, { recursive: true, force: true });
  mkdirSync(out, { recursive: true });
  for (const f of readdirSync(join(tmp, 'pyodide'))) renameSync(join(tmp, 'pyodide', f), join(out, f));
  rmSync(tmp, { recursive: true, force: true });
}
// a full Pyodide folder for Node (the example checks): the npm files plus the wheels
const node = join(cache, 'pyodide-node');
rmSync(node, { recursive: true, force: true });
cpSync(pkgDir, node, { recursive: true });
for (const f of readdirSync(out)) cpSync(join(out, f), join(node, f));
writeFileSync(join(out, 'packages.json'), JSON.stringify({ version, packages: [...need].sort() }, null, 2));
console.log(`python-packages: ${files.length} wheels ready for Pyodide ${version}`);
