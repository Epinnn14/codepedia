// Writes content/<lang>/bugs.json: for every chapter, one model solution from its exam with one
// small bug planted in it, for the "Fix the bug" part of the practice page. A bug is a single change
// on one line (a comparison, an off-by-one, and/or, == and !=, min and max) that still compiles and
// runs but prints a wrong answer for at least one test. Run from the repository root:
//   node tools/content/buggen.mjs [lang ...]
// Kotlin cannot be checked from here (JetBrains' server); with --dump it writes its candidates to
// /tmp/kotlin-bug-candidates.json for checking elsewhere.
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { normalizeOutput, parseExam } from '../../src/lib/lesson.ts';
// every language, Python included, runs in the browser: its runtimes stop a program that never ends
import { closeRunners, runInBrowser as run } from '../../scripts/runners.mjs';

const root = process.cwd();
const TOPICS = JSON.parse(readFileSync(join(root, 'content/topics.json'), 'utf8')).map((t) => t.slug);
const ALL = ['python', 'javascript', 'typescript', 'go', 'java', 'rust', 'c', 'cpp', 'csharp', 'kotlin', 'php', 'ruby'];
const argv = process.argv.slice(2);
const dump = argv.includes('--dump');
const langs = argv.filter((a) => !a.startsWith('--')).length ? argv.filter((a) => !a.startsWith('--')) : ALL;
const MAX_TRIES = 10;

// each rule: a pattern found outside string literals, and what it becomes
const RULES = [
  [/ <= /, ' < '],
  [/ >= /, ' > '],
  [/ < (?!-)/, ' <= '],
  [/ > /, ' >= '],
  [/ - 1\b/, ''],
  [/ \+ 1\b/, ''],
  [/ && /, ' || '],
  [/ \|\| /, ' && '],
  [/ and /, ' or '],
  [/ or /, ' and '],
  [/ == /, ' != '],
  [/ != /, ' == '],
  [/\bmax\(/, 'min('],
  [/\bmin\(/, 'max('],
  [/ \* /, ' + '],
  [/ - /, ' + '],
  [/ \+ /, ' - '],
  [/(?<![\w.])1(?![\w.])/, '2'],
  [/(?<![\w.])0(?![\w.])/, '1'],
  [/(?<![\w.])2(?![\w.])/, '3'],
];
const SKIP_LINE = /^\s*(\/\/|#|\*|\/\*|import |package |using |#include|use |require|namespace )/;

/** the line with string and char literals blanked out, so rules never match inside them */
const blank = (line) => line.replace(/"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`/g, (m) => ' '.repeat(m.length));

/** every single-change mutation of the code, in rule order, as [code, line number] */
function candidates(code) {
  const lines = code.split('\n');
  const out = [];
  for (const [re, to] of RULES) {
    for (const [i, line] of lines.entries()) {
      if (SKIP_LINE.test(line)) continue;
      const m = re.exec(blank(line));
      if (!m) continue;
      const changed = line.slice(0, m.index) + to + line.slice(m.index + m[0].length);
      out.push([[...lines.slice(0, i), changed, ...lines.slice(i + 1)].join('\n'), i + 1]);
    }
  }
  return out;
}

/** 'logic' when it compiles, runs and prints a wrong answer for some test; 'crash' when it fails by an error; null when every test passes or it does not compile */
async function judge(lang, code, tests) {
  let crash = false;
  for (const t of tests) {
    const r = await run(lang, code, t.input, false);
    if (r.compileError) return null;
    if (r.stopped) return 'crash'; // a program that never ends: no point running the other tests
    if (!r.ok) crash = true;
    else if (normalizeOutput(r.stdout) !== normalizeOutput(t.output)) return 'logic';
  }
  return crash ? 'crash' : null;
}

const examOf = (lang, slug, loc) => {
  const n = String(TOPICS.indexOf(slug) + 1).padStart(2, '0');
  const f = join(root, `content/${lang}/exams/${n}-${slug}.${loc}.md`);
  return existsSync(f) ? parseExam(readFileSync(f, 'utf8')) : null;
};

const kotlin = {};
try {
  for (const lang of langs) {
    const bugs = {};
    for (const slug of TOPICS) {
      const en = examOf(lang, slug, 'en');
      const id = examOf(lang, slug, 'id');
      if (!en || !id) continue;
      let chosen = null;
      let fallback = null;
      let tries = 0;
      for (const [k, task] of en.tasks.entries()) {
        if (id.tasks[k]?.solution !== task.solution) continue; // the bug must fit both languages
        const list = candidates(task.solution);
        if (lang === 'kotlin') {
          (kotlin[slug] ??= []).push(...list.slice(0, MAX_TRIES).map(([code, line]) => ({ task: k, code, line, tests: task.tests })));
          continue;
        }
        for (const [code, line] of list) {
          if (++tries > MAX_TRIES * en.tasks.length) break;
          const verdict = await judge(lang, code, task.tests);
          if (verdict === 'logic') {
            chosen = { task: k, line, code };
            break;
          }
          if (verdict === 'crash' && !fallback) fallback = { task: k, line, code };
        }
        if (chosen) break;
      }
      const bug = chosen ?? fallback;
      if (bug) bugs[slug] = bug;
      if (lang !== 'kotlin') console.log(`${bug ? (chosen ? '✓' : '~') : '✗'} ${lang}/${slug}${bug ? ` task ${bug.task + 1} line ${bug.line}` : ''}`);
    }
    if (lang === 'kotlin') continue;
    writeFileSync(join(root, `content/${lang}/bugs.json`), JSON.stringify(bugs, null, 1) + '\n');
    console.log(`${lang}: ${Object.keys(bugs).length} bugs written`);
  }
} finally {
  await closeRunners();
}
if (dump && langs.includes('kotlin')) {
  writeFileSync('/tmp/kotlin-bug-candidates.json', JSON.stringify(kotlin));
  console.log('kotlin candidates written to /tmp/kotlin-bug-candidates.json');
}
