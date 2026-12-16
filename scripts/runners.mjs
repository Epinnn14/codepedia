// The runtimes the checks use: Python in Pyodide under Node, every other language in a headless
// browser on the dev server through the site's own runtimes (window.__codepediaRun, enabled by ?harness).
import { execFileSync, spawn } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { loadPyodide } from 'pyodide';
import { PYTHON_PRELUDE, tidyTraceback } from '../src/runtimes/python-tidy.ts';

const root = new URL('..', import.meta.url).pathname;

// ---------- Python in Node
let py;
export async function runPython(code, stdin, echo = true) {
  // .cache/pyodide-node holds Pyodide plus the NumPy, pandas and matplotlib wheels (npm run python-packages)
  const full = join(root, '.cache', 'pyodide-node');
  py ??= await loadPyodide({ ...(existsSync(full) ? { indexURL: full + '/' } : {}), stdout: () => {}, stderr: () => {} });
  if (/^\s*(import|from)\s+(numpy|pandas|matplotlib)/m.test(code)) await py.loadPackagesFromImports(code, { messageCallback: () => {}, errorCallback: () => {} });
  py.runPython("import os; os.environ['MPLBACKEND'] = 'AGG'");
  let out = '';
  let err = '';
  const d1 = new TextDecoder();
  const d2 = new TextDecoder();
  py.setStdout({ write: (b) => ((out += d1.decode(b, { stream: true })), b.length) });
  py.setStderr({ write: (b) => ((err += d2.decode(b, { stream: true })), b.length) });
  const lines = stdin.split('\n');
  if (lines.at(-1) === '') lines.pop();
  let i = 0;
  py.setStdin({ stdin: () => (i < lines.length ? lines[i++] + '\n' : undefined) });
  py.FS.mkdirTree('/home/pyodide');
  py.FS.writeFile('/home/pyodide/main.py', code);
  const globals = py.globals.get('dict')();
  globals.set('__name__', '__main__');
  globals.set('__file__', '/home/pyodide/main.py');
  py.runPython('import linecache, os; linecache.checkcache(); os.chdir("/home/pyodide")', { globals });
  py.runPython(PYTHON_PRELUDE, { filename: '<codepedia>' });
  py.runPython(`import builtins; builtins.input.echo = ${echo ? 'True' : 'False'}`);
  let ok = true;
  try {
    py.runPython(code, { globals, filename: '/home/pyodide/main.py' });
    py.runPython('import sys; sys.stdout.flush(); sys.stderr.flush()');
  } catch (x) {
    ok = false;
    err += tidyTraceback(String(x.message ?? x)) + '\n';
  }
  return { stdout: out, stderr: err, ok };
}

// ---------- everything else in a browser
let browser;
let page;
let server;
async function browserPage() {
  if (page) return page;
  let base = process.env.BASE_URL;
  if (!base) {
    const port = 4391;
    // the dev server serves the compilers from public/rt/, which `npm run dev` fills through predev
    execFileSync(process.execPath, [join(root, 'scripts', 'copy-runtimes.mjs')], { stdio: 'inherit' });
    server = spawn('npx', ['vite', '--port', String(port), '--strictPort'], { cwd: root, stdio: 'ignore' });
    base = `http://localhost:${port}/`;
    for (let i = 0; i < 120; i++) {
      try {
        if ((await fetch(base)).ok) break;
      } catch {
        /* starting */
      }
      await new Promise((r) => setTimeout(r, 250));
    }
  }
  const { chromium } = await import('playwright');
  browser = await chromium.launch();
  page = await browser.newPage();
  await page.goto(base + '?harness');
  await page.waitForFunction(() => typeof window.__codepediaRun === 'function' && crossOriginIsolated, null, { timeout: 120_000 });
  return page;
}
let runs = 0;
async function freshPage() {
  await page?.close().catch(() => {});
  page = await browser.newPage();
  await page.goto(page.url() === 'about:blank' ? (process.env.BASE_URL ?? 'http://localhost:4391/') + '?harness' : page.url());
  await page.waitForFunction(() => typeof window.__codepediaRun === 'function' && crossOriginIsolated, null, { timeout: 120_000 });
  return page;
}
export async function runInBrowser(lang, code, stdin, echo = true) {
  let p = await browserPage();
  // compilers built to WebAssembly keep memory between runs; start a clean page now and then
  if (++runs % 60 === 0) p = await freshPage();
  for (let attempt = 0; ; attempt++) {
    try {
      return await p.evaluate(([l, c, s, e]) => window.__codepediaRun(l, c, s, { echoInput: e }), [lang, code, stdin, echo]);
    } catch (x) {
      if (attempt > 1) throw x;
      if (/crashed/i.test(String(x))) {
        p = await freshPage();
        continue;
      }
      // the dev server reloads the page once after it optimises dependencies on first use
      if (!/context was destroyed|navigation|__codepediaRun/.test(String(x))) throw x;
      await p.waitForFunction(() => typeof window.__codepediaRun === 'function' && crossOriginIsolated, null, { timeout: 120_000 });
    }
  }
}
export async function kotlinReachable() {
  try {
    return (await fetch('https://api.kotlinlang.org/versions', { signal: AbortSignal.timeout(8000) })).ok;
  } catch {
    return false;
  }
}

let sqlJs = null;
/** SQL runs in SQLite (sql.js) under Node, with the same sample shop and table format as the page. */
export async function runSqlCode(code) {
  const { default: initSqlJs } = await import('sql.js');
  const { runSql } = await import('../src/runtimes/sql-run.ts');
  sqlJs ??= await initSqlJs();
  const sample = readFileSync(new URL('../src/runtimes/sql-sample.sql', import.meta.url), 'utf8');
  return runSql(sqlJs, sample, code);
}

export const run = (lang, code, stdin, echo) => (lang === 'sql' ? runSqlCode(code) : lang === 'python' ? runPython(code, stdin, echo) : runInBrowser(lang, code, stdin, echo));
/** what a lesson's ```output block shows: stdout, then stderr or the compile error */
export const shown = (r) => (r.stdout + (r.compileError ? r.compileError.replace(/\n?$/, '\n') : r.stderr) + (r.stopped ? `[stopped: ${r.stopped}]\n` : '')).replace(/([^\n])$/, '$1\n');


/** Stops the browser and the dev server, if they were started. */
export async function closeRunners() {
  await browser?.close();
  server?.kill();
}
