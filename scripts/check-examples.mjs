// Runs every runnable example (and each project) with the same runtime the site uses, and
// compares what it prints with the lesson's ```output block. Python runs in Pyodide under Node.
//   npm run check                 all languages that have a checker
//   npm run check -- python       one language
//   npm run check -- python loops one lesson
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { loadPyodide } from 'pyodide';
import { parseLesson } from '../src/lib/lesson.ts';
import { PYTHON_PRELUDE, tidyTraceback } from '../src/runtimes/python-tidy.ts';

const root = new URL('..', import.meta.url).pathname;
const update = process.argv.includes('--update');
const [onlyLang, onlySlug] = process.argv.slice(2).filter((a) => a !== '--update');

let py;
async function runPython(code, stdin) {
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
  try {
    py.runPython(code, { globals, filename: '/home/pyodide/main.py' });
    py.runPython('import sys; sys.stdout.flush(); sys.stderr.flush()');
  } catch (x) {
    err += tidyTraceback(String(x.message ?? x)) + '\n';
  }
  return out + err;
}

const RUNNERS = { python: runPython };
let failed = 0;
let passed = 0;
const show = (s) => s.replace(/\n$/, '').split('\n').map((l) => `      | ${l}`).join('\n');

for (const lang of Object.keys(RUNNERS)) {
  if (onlyLang && lang !== onlyLang) continue;
  const dir = join(root, 'content', lang);
  if (!existsSync(dir)) continue;
  const files = readdirSync(dir).filter((f) => f.endsWith('.md') && (!onlySlug || f.includes(`-${onlySlug}.`) || f.startsWith(`${onlySlug}.`)));
  for (const f of files.sort()) {
    const lesson = parseLesson(readFileSync(join(dir, f), 'utf8'));
    let n = 0;
    for (const s of lesson.segments) {
      if (s.kind !== 'code' || !s.run) continue;
      n++;
      const got = await RUNNERS[lang](s.code, s.stdin);
      if (got === s.output) passed++;
      else {
        failed++;
        console.log(`✗ ${lang}/${f} example ${n} (${s.code.split('\n')[0]})\n    expected:\n${show(s.output ?? '')}\n    got:\n${show(got)}`);
        // --update: write what the program really prints into the lesson (review the diff!)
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
  }
  const proj = join(dir, 'project');
  if (existsSync(proj) && (!onlySlug || onlySlug === 'project')) {
    const main = readdirSync(proj).find((x) => !x.endsWith('.md') && !x.endsWith('.txt'));
    const stdin = existsSync(join(proj, 'input.txt')) ? readFileSync(join(proj, 'input.txt'), 'utf8') : '';
    const expected = existsSync(join(proj, 'output.txt')) ? readFileSync(join(proj, 'output.txt'), 'utf8') : null;
    const got = await RUNNERS[lang](readFileSync(join(proj, main), 'utf8'), stdin);
    if (got === expected) passed++;
    else if (update) {
      writeFileSync(join(proj, 'output.txt'), got);
      console.log(`↻ ${lang}/project: output.txt written`);
      passed++;
    } else {
      failed++;
      console.log(`✗ ${lang}/project${expected === null ? ' has no output.txt (run with --update)' : ''}\n    expected:\n${show(expected ?? '')}\n    got:\n${show(got)}`);
    }
  }
}
console.log(`\n${passed} example(s) print what their lesson says${failed ? `, ${failed} do not` : ''}.`);
process.exit(failed ? 1 : 0);
