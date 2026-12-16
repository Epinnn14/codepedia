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
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { normalizeOutput, parseExam, parseLesson } from '../src/lib/lesson.ts';
import { closeRunners, kotlinReachable, run, shown } from './runners.mjs';

const root = new URL('..', import.meta.url).pathname;
const args = process.argv.slice(2);
const update = args.includes('--update');
const skipAt = args.indexOf('--skip');
const skip = new Set(skipAt >= 0 ? args[skipAt + 1].split(',') : []);
const [onlyLang, onlySlug] = args.filter((a, i) => !a.startsWith('--') && (skipAt < 0 || i !== skipAt + 1));
const LANGS = ['python', 'javascript', 'typescript', 'go', 'java', 'rust', 'c', 'cpp', 'csharp', 'kotlin', 'php', 'ruby'];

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
    const bugs = existsSync(join(dir, 'bugs.json')) ? JSON.parse(readFileSync(join(dir, 'bugs.json'), 'utf8')) : {};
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
        // the planted bug compiles and fails at least one test
        const slug = f.replace(/^\d\d-|\.(en|id)\.md$/g, '');
        const bug = f.endsWith('.en.md') ? bugs[slug] : null;
        const bugTask = bug && exam.tasks[bug.task];
        if (bugTask) {
          let caught = false;
          let broken = null;
          for (const test of bugTask.tests) {
            const r = await run(lang, bug.code, test.input, false);
            if (r.compileError) broken = r.compileError;
            if (broken || !r.ok || normalizeOutput(r.stdout) !== normalizeOutput(test.output)) {
              caught = true;
              break;
            }
          }
          if (caught && !broken) passed++;
          else fail(`${lang}/bugs.json ${slug}`, 'compiles and fails a test', broken ?? 'passes every test');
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

  // CS tracks: their runnable examples are SQL (SQLite) or Python
  const TRACKS = JSON.parse(readFileSync(join(root, 'content', 'tracks.json'), 'utf8')).map((tr) => tr.id);
  for (const track of TRACKS) {
    if (onlyLang && onlyLang !== track && onlyLang !== 'tracks') continue;
    const dir = join(root, 'content', track);
    if (!existsSync(dir)) continue;
    for (const f of readdirSync(dir).filter((x) => x.endsWith('.md') && (!onlySlug || x.includes(`-${onlySlug}.`))).sort()) {
      const lesson = parseLesson(readFileSync(join(dir, f), 'utf8'));
      let n = 0;
      for (const s of lesson.segments) {
        if (s.kind !== 'code' || !s.run) continue;
        n++;
        const got = shown(await run(s.lang, s.code, s.stdin));
        if (got === s.output) {
          passed++;
          continue;
        }
        fail(`${track}/${f} example ${n} (${s.code.split('\n').find((l) => l.trim()) ?? ''})`, s.output ?? '', got);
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
} finally {
  await closeRunners();
}

console.log(`\n${passed} check(s) pass${failed ? `, ${failed} do not` : ''}.`);
if (skipped.length) console.log(`skipped: ${skipped.join('; ')}`);
process.exit(failed ? 1 : 0);
