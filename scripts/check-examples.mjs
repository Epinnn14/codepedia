// Runs every runnable lesson example, every exam's model solution against its tests, and each
// project, with the same runtimes the site uses, and reports anything that does not match.
//   npm run check                         every language
//   npm run check -- python               one language
//   npm run check -- go loops             one topic (lesson + exam) in one language
//   npm run check -- go mini              the mini projects of one language
//   npm run check -- go --update          write real lesson outputs into the files (review the diff!)
//   npm run check -- --skip kotlin,rust   leave languages out
// Python runs in Pyodide under Node. Every other language runs in a headless browser on the dev
// server, through the site's own runtimes (window.__codepediaRun, enabled by ?harness).
// Kotlin needs JetBrains' compiler service and is skipped when it cannot be reached.
import { execFileSync, spawn } from 'node:child_process';
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { loadPyodide } from 'pyodide';
import { normalizeOutput, parseExam, parseLesson } from '../src/lib/lesson.ts';
import { PYTHON_PRELUDE, tidyTraceback } from '../src/runtimes/python-tidy.ts';

const root = new URL('..', import.meta.url).pathname;
const args = process.argv.slice(2);
const update = args.includes('--update');
const skipAt = args.indexOf('--skip');
const skip = new Set(skipAt >= 0 ? args[skipAt + 1].split(',') : []);
const [onlyLang, onlySlug] = args.filter((a, i) => !a.startsWith('--') && (skipAt < 0 || i !== skipAt + 1));
const LANGS = ['python', 'javascript', 'typescript', 'go', 'java', 'rust', 'c', 'cpp', 'csharp', 'kotlin', 'php', 'ruby'];

// ---------- Python in Node
let py;
async function runPython(code, stdin, echo = true) {
  py ??= await loadPyodide({ stdout: () => {}, stderr: () => {} });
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
async function runInBrowser(lang, code, stdin, echo = true) {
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
async function kotlinReachable() {
  try {
    return (await fetch('https://api.kotlinlang.org/versions', { signal: AbortSignal.timeout(8000) })).ok;
  } catch {
    return false;
  }
}

const run = (lang, code, stdin, echo) => (lang === 'python' ? runPython(code, stdin, echo) : runInBrowser(lang, code, stdin, echo));
/** what a lesson's ```output block shows: stdout, then stderr or the compile error */
const shown = (r) => (r.stdout + (r.compileError ? r.compileError.replace(/\n?$/, '\n') : r.stderr) + (r.stopped ? `[stopped: ${r.stopped}]\n` : '')).replace(/([^\n])$/, '$1\n');

let failed = 0;
let passed = 0;
const skipped = [];
const show = (s) => s.replace(/\n$/, '').split('\n').map((l) => `      | ${l}`).join('\n');
const fail = (what, expected, got) => {
  failed++;
  console.log(`✗ ${what}\n    expected:\n${show(expected)}\n    got:\n${show(got)}`);
};

try {
  for (const lang of LANGS) {
    if ((onlyLang && lang !== onlyLang) || skip.has(lang)) continue;
    const dir = join(root, 'content', lang);
    if (!existsSync(dir)) continue;
    if (lang === 'kotlin' && !(await kotlinReachable())) {
      skipped.push('kotlin (JetBrains compiler service not reachable)');
      continue;
    }
    const wanted = (f) => !onlySlug || f.includes(`-${onlySlug}.`) || f.startsWith(`${onlySlug}.`);

    // lessons and project docs
    for (const f of readdirSync(dir).filter((x) => x.endsWith('.md') && wanted(x)).sort()) {
      const lesson = parseLesson(readFileSync(join(dir, f), 'utf8'));
      let n = 0;
      for (const s of lesson.segments) {
        if (s.kind !== 'code' || !s.run) continue;
        n++;
        const got = shown(await run(lang, s.code, s.stdin));
        if (got === s.output) {
          passed++;
          continue;
        }
        fail(`${lang}/${f} example ${n} (${s.code.split('\n').find((l) => l.trim()) ?? ''})`, s.output ?? '', got);
        if (update && s.output !== undefined) {
          const path = join(dir, f);
          const src = readFileSync(path, 'utf8');
          const block = s.code + '```\n```output\n' + s.output + '```';
          if (src.split(block).length === 2) {
            writeFileSync(path, src.replace(block, s.code + '```\n```output\n' + got + '```'));
            console.log('    updated');
          } else console.log('    could not update (block not unique)');
        }
      }
    }

    // exams: the model solution must pass every test; the starter must compile and run
    const exams = join(dir, 'exams');
    if (existsSync(exams)) {
      for (const f of readdirSync(exams).filter((x) => x.endsWith('.md') && wanted(x)).sort()) {
        const exam = parseExam(readFileSync(join(exams, f), 'utf8'));
        for (const [ti, task] of exam.tasks.entries()) {
          for (const [k, test] of task.tests.entries()) {
            const r = await run(lang, task.solution, test.input, false);
            if (r.ok && normalizeOutput(r.stdout) === normalizeOutput(test.output)) passed++;
            else fail(`${lang}/exams/${f} task ${ti + 1} "${task.title}" test ${k + 1}`, test.output, shown(r));
          }
          const s = await run(lang, task.starter, task.tests[0]?.input ?? '', false);
          if (s.compileError) fail(`${lang}/exams/${f} task ${ti + 1} starter compiles`, '(compiles)', s.compileError);
          else passed++;
        }
      }
    }

    // mini projects: the model solution passes every test; the starter compiles and runs
    const minis = join(dir, 'mini');
    if (existsSync(minis) && (!onlySlug || onlySlug === 'mini')) {
      for (const f of readdirSync(minis).filter((x) => x.endsWith('.en.md')).sort()) {
        const mini = parseExam(readFileSync(join(minis, f), 'utf8'));
        for (const task of mini.tasks) {
          for (const [k, test] of task.tests.entries()) {
            const r = await run(lang, task.solution, test.input, false);
            if (r.ok && normalizeOutput(r.stdout) === normalizeOutput(test.output)) passed++;
            else fail(`${lang}/mini/${f} test ${k + 1}`, test.output, shown(r));
          }
          const s = await run(lang, task.starter, task.tests[0]?.input ?? '', false);
          if (s.compileError) fail(`${lang}/mini/${f} starter compiles`, '(compiles)', s.compileError);
          else passed++;
        }
      }
    }

    // the project program
    const proj = join(dir, 'project');
    if (existsSync(proj) && (!onlySlug || onlySlug === 'project')) {
      const main = readdirSync(proj).find((x) => !x.endsWith('.md') && !x.endsWith('.txt'));
      const stdin = existsSync(join(proj, 'input.txt')) ? readFileSync(join(proj, 'input.txt'), 'utf8') : '';
      const expected = existsSync(join(proj, 'output.txt')) ? readFileSync(join(proj, 'output.txt'), 'utf8') : null;
      const got = shown(await run(lang, readFileSync(join(proj, main), 'utf8'), stdin));
      if (got === expected) passed++;
      else if (update) {
        writeFileSync(join(proj, 'output.txt'), got);
        console.log(`↻ ${lang}/project: output.txt written`);
        passed++;
      } else fail(`${lang}/project${expected === null ? ' has no output.txt (run with --update)' : ''}`, expected ?? '', got);
    }
  }
} finally {
  await browser?.close();
  server?.kill();
}

console.log(`\n${passed} check(s) pass${failed ? `, ${failed} do not` : ''}.`);
if (skipped.length) console.log(`skipped: ${skipped.join('; ')}`);
process.exit(failed ? 1 : 0);
