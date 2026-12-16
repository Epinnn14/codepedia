// Copies the in-browser compilers and interpreters from node_modules into public/rt/
// (not in git: they come from npm). Run by predev / prebuild.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const nm = join(root, 'node_modules');
const rt = join(root, 'public', 'rt');
const stamp = join(rt, '.stamp');
const wheels = join(root, '.cache', 'pyodide-packages');
const wheelList = existsSync(wheels) ? readdirSync(wheels).filter((f) => f.endsWith('.whl')).sort() : [];
const want = JSON.stringify(JSON.parse(readFileSync(join(root, 'package-lock.json'), 'utf8')).packages['']) + wheelList.join(',');
if (existsSync(stamp) && readFileSync(stamp, 'utf8') === want && !process.argv.includes('--force')) {
  console.log('runtimes: up to date');
  process.exit(0);
}
rmSync(rt, { recursive: true, force: true });
mkdirSync(rt, { recursive: true });
const copy = (from, to) => {
  mkdirSync(dirname(join(rt, to)), { recursive: true });
  cpSync(join(nm, from), join(rt, to), { recursive: true });
};

// Go, Rust, C, C++, Java: real compilers built to WebAssembly (WASM-OJ)
for (const t of ['go', 'rust', 'clang', 'java']) {
  for (const f of readdirSync(join(nm, `@wasm-oj/toolchain-${t}/assets`))) copy(`@wasm-oj/toolchain-${t}/assets/${f}`, `toolchains/${f}`);
}

// Python: Pyodide (CPython)
for (const f of ['pyodide.mjs', 'pyodide.asm.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json']) copy(`pyodide/${f}`, `pyodide/${f}`);
// NumPy, pandas and matplotlib for the Python data chapters (npm run python-packages fetches them)
for (const f of wheelList) cpSync(join(wheels, f), join(rt, 'pyodide', f));
if (!wheelList.length) console.warn('runtimes: no Python data packages; run `npm run python-packages` for the NumPy, pandas and matplotlib chapters');

// SQL: SQLite built to WebAssembly (sql.js), for the SQL track
copy('sql.js/dist/sql-wasm.wasm', 'sql/sql-wasm.wasm');

// Ruby: ruby.wasm with the standard library
copy('@ruby/3.4-wasm-wasi/dist/ruby+stdlib.wasm', 'ruby/ruby+stdlib.wasm');

// TypeScript: the lib .d.ts files the type checker needs
const tsLib = join(nm, 'typescript/lib');
for (const f of readdirSync(tsLib)) {
  if (/^lib\.(es5|es20\d\d.*|esnext.*|decorators.*|webworker\.importscripts|scripthost)\.d\.ts$/.test(f)) copy(`typescript/lib/${f}`, `ts/${f}`);
}

// C#: Roslyn + .NET on WebAssembly (WasmSharp). Its files expect a bundler; make them plain ES modules.
copy('@wasmsharp/core', 'csharp');
cpSync(join(nm, 'comlink/dist/esm/comlink.mjs'), join(rt, 'csharp/comlink.mjs'));
for (const f of readdirSync(join(rt, 'csharp'))) {
  const p = join(rt, 'csharp', f);
  if (!f.endsWith('.js') || !statSync(p).isFile()) continue;
  let s = readFileSync(p, 'utf8');
  s = s.replaceAll('https://unpkg.com/comlink/dist/esm/comlink.mjs', './comlink.mjs');
  s = s.replace(/from "(\.\/[A-Za-z/]+)"/g, 'from "$1.js"');
  s = s.replace(/^import ([A-Za-z0-9_]+) from "(\.\/[^"]+\.(?:dll|dat|wasm|pdb|json))";$/gm, 'const $1 = new URL("$2", import.meta.url).href;');
  s = s.replace(/\/\/# sourceMappingURL=data:[^\n]*/g, '');
  writeFileSync(p, s);
}
for (const f of ['README.md', 'package.json']) rmSync(join(rt, 'csharp', f), { force: true });

writeFileSync(stamp, want);
let size = 0;
const walk = (d) => readdirSync(d).forEach((f) => { const p = join(d, f); statSync(p).isDirectory() ? walk(p) : (size += statSync(p).size); });
walk(rt);
console.log(`runtimes: copied to public/rt (${(size / 1e6).toFixed(0)} MB)`);
