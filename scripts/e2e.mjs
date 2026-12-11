// End-to-end checks in a real browser, against the production build (npm run build first).
//   npm run e2e                 everything except Kotlin (which needs JetBrains' server)
//   npm run e2e -- --online     also runs Kotlin
//   npm run e2e -- --quick      only the first example of each lesson
// Set BASE_URL to test a site that is already running; otherwise `vite preview` is started.
import { spawn } from 'node:child_process';
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { parseExam } from '../src/lib/lesson.ts';
import lz from 'lz-string';
import { chromium } from 'playwright';

const { compressToEncodedURIComponent } = lz;

const root = new URL('..', import.meta.url).pathname;
const online = process.argv.includes('--online');
const quick = process.argv.includes('--quick');
const GREETING = 'hello what can we build now?';
const LANGS = ['python', 'javascript', 'typescript', 'go', 'java', 'rust', 'c', 'cpp', 'csharp', 'kotlin', 'php', 'ruby'];

let server;
let base = process.env.BASE_URL;
if (!base) {
  const port = 4317;
  server = spawn('npx', ['vite', 'preview', '--port', String(port), '--strictPort'], { cwd: root, stdio: 'ignore' });
  base = `http://localhost:${port}/`;
  for (let i = 0; i < 60; i++) {
    try {
      if ((await fetch(base)).ok) break;
    } catch {
      /* not up yet */
    }
    await new Promise((r) => setTimeout(r, 250));
  }
}

const failures = [];
let checks = 0;
const ok = (cond, what) => {
  checks++;
  if (!cond) failures.push(what);
  console.log(`${cond ? '✓' : '✗'} ${what}`);
};

const browser = await chromium.launch();
const newPage = async (opts = {}, locale = 'en') => {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, ...opts });
  await ctx.addInitScript((l) => localStorage.setItem('codepedia:locale', l), locale);
  const page = await ctx.newPage();
  page.errors = [];
  page.on('pageerror', (e) => page.errors.push(e.message));
  page.on('console', (m) => m.type() === 'error' && page.errors.push(m.text().slice(0, 300)));
  return page;
};
const open = async (page, hash) => {
  await page.goto(base + hash);
  await page.waitForLoadState('networkidle');
};
/** What an output box shows, as stdout + stderr (the format of a lesson's expected output). */
const outputOf = (page, scope) =>
  page.evaluate((el) => {
    const box = el.querySelector('.output');
    const pres = [...box.querySelectorAll('.out-text')];
    if (box.classList.contains('is-empty')) return '';
    return pres.map((p) => p.textContent).join('');
  }, scope);
const waitDone = (scope, ms) => scope.locator('.output.is-ok, .output.is-error').first().waitFor({ timeout: ms });

try {
  // ---------- home
  {
    const page = await newPage();
    await open(page, '#/');
    ok((await page.locator('.shelf .spine').count()) === 12, 'home shows twelve languages');
    ok(await page.evaluate(() => crossOriginIsolated), 'the page is cross-origin isolated (needed by the compilers)');
    const run = page.locator('section.try .btn.run');
    await run.click();
    await waitDone(page.locator('section.try'), 60_000);
    ok((await outputOf(page, await page.$('section.try'))).includes(GREETING), 'home: the try-it box prints the greeting');
    ok(page.errors.length === 0, `home: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- every Python lesson example in the browser matches its expected output
  {
    const page = await newPage();
    const slugs = readdirSync(join(root, 'content/python'))
      .filter((f) => /^\d\d-.+\.en\.md$/.test(f))
      .map((f) => f.slice(3, -6));
    for (const slug of slugs) {
      await open(page, `#/python/${slug}`);
      await page.waitForSelector('.example');
      const examples = await page.$$('figure.example');
      ok(examples.length > 0 && (await page.$('.quiz')) !== null, `python/${slug}: examples and a quiz are shown`);
      const todo = quick ? examples.slice(0, 1) : examples;
      let same = 0;
      const wrong = [];
      for (const [i, ex] of todo.entries()) {
        const expected = await outputOf(page, ex);
        const btn = await ex.$('.btn.run');
        if (!btn) continue;
        await btn.click();
        await ex.waitForSelector('.output.is-ok, .output.is-error', { timeout: 60_000 });
        const got = await outputOf(page, ex);
        if (got.trimEnd() === expected.trimEnd()) same++;
        else wrong.push(`#${i + 1}\n--- expected\n${expected}\n--- got\n${got}`);
      }
      ok(same === todo.length, `python/${slug}: ${same}/${todo.length} examples print what the lesson says${wrong.length ? '\n' + wrong.join('\n') : ''}`);
    }
    await open(page, '#/project/python');
    const full = page.locator('figure.example').last();
    await full.locator('.btn.run').click();
    await waitDone(full, 60_000);
    const expected = readFileSync(join(root, 'content/python/project/output.txt'), 'utf8');
    ok((await outputOf(page, await full.elementHandle())).trimEnd() === expected.trimEnd(), 'project: Task Notes prints its expected output');
    ok(page.errors.length === 0, `lessons: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- a chapter exam: wrong answers are explained, 100% passes and is remembered
  {
    const page = await newPage();
    const exam = parseExam(readFileSync(join(root, 'content/python/exams/07-loops.en.md'), 'utf8'));
    await open(page, '#/python/loops');
    await page.locator('.exam-card a').click();
    await page.waitForSelector('.exam-questions');
    const qs = page.locator('.exam-questions > li');
    // first a wrong answer everywhere: every question still shows its explanation
    for (const [i, q] of exam.questions.entries()) await qs.nth(i).locator('label').nth(q.options.findIndex((o) => !o.correct)).click();
    await page.locator('.exam-part .btn', { hasText: 'Check answers' }).click();
    ok((await page.locator('.exam-questions .explain.no').count()) === exam.questions.length, 'exam: every wrong answer gets an explanation');
    await page.locator('.exam-part .btn', { hasText: 'Answer again' }).click();
    for (const [i, q] of exam.questions.entries()) await qs.nth(i).locator('label').nth(q.options.findIndex((o) => o.correct)).click();
    await page.locator('.exam-part .btn', { hasText: 'Check answers' }).click();
    ok((await page.locator('.exam-questions .explain.ok').count()) === exam.questions.length, 'exam: right answers are explained too');
    for (const [i, task] of exam.tasks.entries()) {
      const box = page.locator('section.task').nth(i);
      await box.locator('.btn.run').click(); // the starter fails, with explanation
      await box.locator('.test-results').waitFor({ timeout: 60_000 });
      if (i === 0) ok((await box.locator('.task-explain').count()) === 1, 'exam: a failed task shows the explanation');
      await box.locator('.cm-content').click();
      await page.keyboard.press('Control+A');
      await page.keyboard.press('Delete');
      await page.keyboard.insertText(task.solution);
      await box.locator('.btn.run').click();
      await box.locator('.test-results.is-ok').waitFor({ timeout: 60_000 });
    }
    ok((await page.locator('.exam-status.is-passed').count()) > 0, 'exam: all right gives "Passed with 100%"');
    await open(page, '#/python');
    ok((await page.locator('.toc-levels').innerText()).includes('exam passed'), 'exam: the language page shows the chapter as passed');
    ok(page.errors.length === 0, `exam: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- the IDE runs the template in every language
  {
    const page = await newPage();
    for (const lang of LANGS) {
      if (lang === 'kotlin' && !online) continue;
      await open(page, `#/ide?lang=${lang}`);
      await page.locator('.ide .btn.run').click();
      await waitDone(page.locator('.ide'), 180_000);
      const out = await outputOf(page, await page.$('.ide'));
      ok(out.includes(GREETING), `ide/${lang}: the template prints the greeting${out.includes(GREETING) ? '' : `, got: ${out.slice(0, 300)}`}`);
    }
    // stop an endless loop, then run again
    const loop = compressToEncodedURIComponent('while True:\n    pass\n');
    await open(page, `#/ide?lang=python&code=${loop}`);
    await page.locator('.ide .btn.run').click();
    await page.waitForTimeout(1500);
    await page.locator('.ide .btn.stop').click();
    await waitDone(page.locator('.ide'), 20_000);
    ok((await page.locator('.ide .out-foot').innerText()).length > 0, 'ide: Stop ends an endless loop');
    await open(page, `#/ide?lang=python&code=${compressToEncodedURIComponent('print(6 * 7)\n')}`);
    await page.locator('.ide .btn.run').click();
    await waitDone(page.locator('.ide'), 60_000);
    ok((await outputOf(page, await page.$('.ide'))).trim() === '42', 'ide: Python works again after a stop');
    ok(page.errors.length === 0, `ide: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- search, language switch, phone layout
  {
    const page = await newPage();
    await open(page, '#/python');
    await page.keyboard.press('/');
    await page.locator('.dialog.search input').fill('dictionary');
    await page.waitForTimeout(200);
    const hrefs = await page.locator('.dialog.search .hits a').evaluateAll((as) => as.map((a) => a.getAttribute('href')));
    ok(hrefs.slice(0, 3).includes('#/python/maps-sets'), `search: "dictionary" lists the dictionaries lesson near the top (${hrefs.slice(0, 3).join(', ')})`);
    await page.keyboard.press('Enter');
    await page.waitForTimeout(300);
    ok(page.url().endsWith(hrefs[0]), 'search: Enter opens the first hit');
    await open(page, '#/python/maps-sets');
    const en = await page.locator('h1').first().innerText();
    await page.locator('.seg button', { hasText: 'ID' }).click();
    await page.waitForTimeout(300);
    const id = await page.locator('h1').first().innerText();
    ok(en !== id && /Map|Dictionary/i.test(id), `language switch: lesson title changes to Indonesian (${en} → ${id})`);

    const phone = await newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    for (const hash of ['#/', '#/python/concurrency', '#/ide', '#/reference', '#/compare/loops', '#/project/python']) {
      await open(phone, hash);
      const wide = await phone.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      ok(!wide, `phone ${hash}: nothing wider than the screen`);
    }
  }
} finally {
  await browser.close();
  server?.kill();
}

console.log(`\n${checks - failures.length}/${checks} checks passed`);
if (failures.length) {
  console.log('\nFailed:\n' + failures.map((f) => '  ' + f.split('\n')[0]).join('\n'));
  process.exit(1);
}
