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
import AxeBuilder from '@axe-core/playwright';

const { compressToEncodedURIComponent } = lz;

const root = new URL('..', import.meta.url).pathname;
const online = process.argv.includes('--online');
const quick = process.argv.includes('--quick');
const GREETING = 'hello what can we build now?';
const LANGS = ['python', 'javascript', 'typescript', 'go', 'java', 'rust', 'c', 'cpp', 'csharp', 'kotlin', 'php', 'ruby'];
const TOPIC_ORDER = JSON.parse(readFileSync(new URL('../content/topics.json', import.meta.url), 'utf8')).map((t) => t.slug);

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

/** a code task box: replace its code and run the tests */
const solve = async (page, box, code) => {
  await box.locator('.cm-content').click();
  await page.keyboard.press('Control+A');
  await page.keyboard.press('Delete');
  await page.keyboard.insertText(code);
  await box.locator('.btn.run').click();
};

const failures = [];
let checks = 0;
const ok = (cond, what) => {
  checks++;
  if (!cond) failures.push(what);
  console.log(`${cond ? '✓' : '✗'} ${what}`);
};

const browser = await chromium.launch();
/** unlocked: start with the Beginner and Intermediate exams passed, so every lesson opens */
const newPage = async (opts = {}, locale = 'en', unlocked = false) => {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, ...opts });
  await ctx.addInitScript((l) => localStorage.setItem('codepedia:locale', l), locale);
  if (unlocked) await ctx.addInitScript(() => localStorage.setItem('codepedia:passed', JSON.stringify(['python/level/beginner', 'python/level/intermediate'])));
  const page = await ctx.newPage();
  page.errors = [];
  page.on('pageerror', (e) => page.errors.push(e.message));
  page.on('console', (m) => m.type() === 'error' && page.errors.push(m.text().slice(0, 300)));
  return page;
};
const open = async (page, hash) => {
  await page.goto(base + hash);
  await page.waitForLoadState('networkidle');
  // pages load on first visit; a hash change does not reload, so wait for the page itself
  await page.waitForFunction(() => !document.querySelector('main .loading'), null, { timeout: 30_000 });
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
    // the later levels open after their level exams; this check is about the lessons, so open them
    const page = await newPage({}, 'en', true);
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

  // ---------- Step through: a Python example runs line by line with its variables
  {
    const page = await newPage({}, 'en', true);
    await open(page, '#/python/searching');
    ok((await page.locator('figure.diagram svg').count()) === 1, 'dsa: the searching chapter shows its binary search diagram');
    const ex = page.locator('figure.example').nth(1);
    await ex.getByRole('button', { name: 'Step through' }).click();
    const st = ex.locator('.stepper');
    await st.waitFor({ timeout: 90_000 });
    ok((await st.locator('.st-now').innerText()).includes('Line 1 runs next'), 'step through: it starts before the first line');
    await st.getByRole('button', { name: /Last step/ }).click();
    ok((await st.locator('.st-now').innerText()).includes('The program finished'), 'step through: the last step says the program finished');
    ok((await st.locator('.st-out pre').innerText()).trim() === '5\n-1', 'step through: the last step shows the whole output');
    await st.locator('input[type=range]').fill('12');
    const vars = await st.locator('.st-frame th').allInnerTexts();
    ok(vars.includes('lo') && vars.includes('hi') && vars.includes('mid'), `step through: inside binary_search the variables lo, mid and hi are shown (${vars.join(', ')})`);
    await open(page, '#/python/linked-trees');
    const ll = page.locator('figure.example').first();
    await ll.getByRole('button', { name: 'Step through' }).click();
    await ll.locator('.stepper').waitFor({ timeout: 90_000 });
    for (let i = 0; i < 40 && (await ll.locator('.st-ref.is-shared').count()) === 0; i++) await ll.getByRole('button', { name: /Next/ }).click();
    ok((await ll.locator('.st-ref.is-shared').count()) === 2 && (await ll.locator('.st-now').innerText()).includes('Line 10'), 'step through: head and node share one number while they point at the same node');
    await ll.locator('.cm-content').click();
    await page.keyboard.type('#');
    ok((await ll.locator('.stepper').count()) === 0, 'step through: editing the code closes the step view');
    ok(page.errors.length === 0, `step through: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- chapter progress: saved as you go, finished automatically, a stamp; supporting reading
  {
    const page = await newPage();
    await open(page, '#/python/intro');
    await page.locator('.ch-progress').waitFor();
    for (let y = 0; y < 40; y++) await page.mouse.wheel(0, 500);
    await page.waitForTimeout(300);
    const qs = page.locator('.quiz fieldset');
    for (let i = 0; i < (await qs.count()); i++) await qs.nth(i).locator('label.option').first().click();
    await page.waitForTimeout(300);
    ok((await page.locator('.ch-progress .chp-pct').innerText()) === '100%', 'progress: reading every section and answering the quiz reaches 100%');
    const saved = await page.evaluate(() => JSON.parse(localStorage.getItem('codepedia:read') ?? '[]'));
    ok(saved.includes('python/intro') && (await page.locator('.done-stamp').count()) === 1, 'progress: the chapter is finished and saved on its own, with a stamp');
    await page.reload();
    await page.locator('.quiz').waitFor();
    ok((await page.locator('.quiz .explain').count()) === (await page.locator('.quiz fieldset').count()), 'progress: quiz answers are still there after a reload');
    await open(page, '#/python');
    ok((await page.locator('.topic-list .done-seal').count()) >= 1, 'progress: the chapter list shows the seal of a finished chapter');
    await open(page, '#/python/intro');
    const card = page.locator('.related-card', { hasText: 'Errors and exceptions' });
    ok((await card.locator('.related-badge').count()) === 1, 'reading: a chapter of a locked level is offered as supporting reading');
    await card.click();
    await page.locator('.reading-note').waitFor();
    ok((await page.locator('.practice-card, .ch-progress, .read-row').count()) === 0 && (await page.locator('figure.example').count()) > 0, 'reading: it can be read, without progress, practice or exam');
    await open(page, '#/python/errors');
    ok((await page.locator('.panel.locked').count()) === 1, 'reading: the level itself stays locked');
    ok((await page.locator('.site-foot').innerText()).includes('Epinnn14') && !(await page.locator('.site-foot').innerText()).includes('MIT'), 'footer: says who made it and that progress saves itself');
    ok(page.errors.length === 0, `progress: no console errors ${page.errors.join(' | ')}`);
    await page.context().close();
  }

  // ---------- Git, GitHub and CI/CD: open to everyone, practice terminal, progress saved
  {
    const fresh = await newPage();
    await open(fresh, '#/git');
    ok((await fresh.locator('.panel.locked').count()) === 0 && (await fresh.locator('.git-list li').count()) === 7, 'git: the track is open without any exam');
    await open(fresh, '#/');
    ok((await fresh.locator('.git-card.is-locked').count()) === 0 && (await fresh.locator('.git-card a[href="#/tracks"]').count()) === 1, 'git: the home page links to the open tracks');
    await open(fresh, '#/security/injection');
    ok((await fresh.locator('figure.example').count()) > 0, 'tracks: a chapter opens without any exam');
    await fresh.context().close();

    const page = await newPage({}, 'en', true);
    await open(page, '#/git');
    ok((await page.locator('.git-list li').count()) === 7, 'git: the seven chapters are listed');
    for (const slug of ['git-basics', 'git-history', 'branches', 'github', 'collaboration', 'ci', 'cd']) {
      await open(page, `#/git/${slug}`);
      ok((await page.locator('.quiz').count()) === 1 && (await page.locator('figure.diagram, pre.code-static').count()) > 0, `git/${slug}: the chapter shows its text, examples and quiz`);
    }
    await open(page, '#/git/git-basics');
    const sim = page.locator('.gitsim');
    for (const c of ['edit main.py', 'git add main.py', 'git commit -m "Add main.py"']) {
      await sim.locator('input').fill(c);
      await sim.locator('input').press('Enter');
    }
    ok((await sim.locator('.gitsim-area').nth(2).innerText()).includes('Add main.py') && (await sim.locator('.gitsim-area').nth(1).innerText()).includes('empty'), 'git: the practice terminal commits a staged file into the history');
    await page.locator('.read-row .btn').click();
    const read = await page.evaluate(() => JSON.parse(localStorage.getItem('codepedia:read') ?? '[]'));
    ok(read.includes('git/git-basics'), 'git: a finished chapter is saved in the browser');
    await open(page, '#/git/branches');
    const s2 = page.locator('.gitsim');
    for (const c of ['git switch -c feature', 'git commit -m "A"', 'git switch main', 'git commit -m "B"', 'git merge feature']) {
      await s2.locator('input').fill(c);
      await s2.locator('input').press('Enter');
    }
    ok((await s2.locator('.gs-merge').count()) === 1, 'git: merging two branches draws a merge commit');
    await open(page, '#/git');
    ok((await page.locator('.progress').innerText()).includes('1 of 7'), 'git: the chapter list shows the progress');
    await open(page, '#/tracks');
    ok((await page.locator('.track-card').count()) >= 5, 'tracks: the hub lists the CS tracks');
    await open(page, '#/tools/pipes');
    const sh = page.locator('.shellsim');
    for (const c of ['cd project/data', 'grep -c ERROR server.log', 'cut -d, -f2 sales.csv | sort | uniq -c']) {
      await sh.locator('input').fill(c);
      await sh.locator('input').press('Enter');
    }
    const shLog = await sh.locator('.gitsim-log').innerText();
    ok(shLog.includes('\n2\n') && shLog.includes('4 Jakarta'), 'tools: the practice shell runs pipes on its files');
    for (const slug of ['select', 'grouping', 'joins', 'changing-data', 'design', 'advanced-queries']) {
      await open(page, `#/sql/${slug}`);
      const sqlEx = page.locator('figure.example').first();
      const expected = await outputOf(page, await sqlEx.elementHandle());
      await sqlEx.locator('.btn.run').click();
      await waitDone(sqlEx, 60_000);
      const got = await outputOf(page, await sqlEx.elementHandle());
      ok(got.trimEnd() === expected.trimEnd(), `sql/${slug}: the first query prints what the lesson says${got.trimEnd() === expected.trimEnd() ? '' : `\n--- expected\n${expected}\n--- got\n${got}`}`);
    }
    for (const [path, diagram] of [['math/sets', 'circle.d-venn'], ['security/injection', null], ['security/passwords', 'svg[aria-label*="salt"]']]) {
      await open(page, `#/${path}`);
      if (diagram) ok((await page.locator(`figure.diagram ${diagram}`).count()) >= 1, `${path}: the diagram is drawn`);
      const pyEx = page.locator('figure.example').first();
      const expected = await outputOf(page, await pyEx.elementHandle());
      await pyEx.locator('.btn.run').click();
      await waitDone(pyEx, 90_000);
      const got = await outputOf(page, await pyEx.elementHandle());
      ok(got.trimEnd() === expected.trimEnd(), `${path}: the first example prints what the lesson says${got.trimEnd() === expected.trimEnd() ? '' : `\n--- expected\n${expected}\n--- got\n${got}`}`);
    }
    ok(page.errors.length === 0, `git: no console errors ${page.errors.join(' | ')}`);
    await page.context().close();
  }

  // ---------- Python for data and algorithms: open without exams, draws charts, then points to ml-atlas
  {
    const page = await newPage();
    await open(page, '#/python');
    ok((await page.locator('section.data-track').count()) === 2 && (await page.locator('section.data-track.is-locked').count()) === 0, 'tracks: data structures and algorithms and Python for data are open without any exam');
    ok((await page.locator('section[aria-labelledby="lv-dsa"] .data-list a').count()) === 7, 'dsa: the seven algorithm chapters open before any exam');
    await open(page, '#/python/complexity');
    ok((await page.locator('.panel.locked').count()) === 0, 'dsa: a chapter opens before any exam');
    await open(page, '#/python');
    ok((await page.locator('.next-site a[href*="ml-atlas"]').count()) === 1, 'data: the language page points to ml-atlas');
    await open(page, '#/javascript');
    ok((await page.locator('section.data-track, .next-site').count()) === 0, 'data: other languages have no data track');

    const open2 = await newPage({}, 'en', true);
    await open(open2, '#/python');
    ok((await open2.locator('section[aria-labelledby="lv-data"]:not(.is-locked) .data-list a').count()) === 6, 'data: the six data chapters open');
    ok((await open2.locator('section[aria-labelledby="lv-dsa"]:not(.is-locked) .data-list a').count()) === 7, 'dsa: the seven algorithm chapters open');
    await open(open2, '#/python/matplotlib');
    const ex = open2.locator('figure.example').first();
    await ex.locator('.btn.run').click();
    await waitDone(ex, 90_000);
    ok((await ex.locator('img.out-figure').count()) === 1, 'data: a matplotlib example shows its chart');
    await open(open2, '#/python/data-project');
    ok((await open2.locator('.next-site').count()) === 2 && (await open2.locator('.next-site a[href*="data-atlas"]').count()) === 1, 'data: the last data chapter ends with the ml-atlas and data-atlas cards');
    ok((await open2.locator('header a.site-jump[href*="ml-atlas"]').count()) === 1 && (await open2.locator('header a.site-jump[href*="data-atlas"]').count()) === 1, 'sites: the header links to ml-atlas and data-atlas');
    await open2.evaluate(() => localStorage.setItem('ml-atlas:progress', JSON.stringify({ passed: { 'a/b': 1, 'a/c': 2 }, levels: { 'level-1': 1 }, visited: { 'k-means': 5 } })));
    await open2.reload();
    await open2.waitForSelector('.next-site');
    ok((await open2.locator('.next-site-status').innerText()).includes('2 exercises passed, 1 of 3'), 'sites: the ml-atlas card shows progress made in ml-atlas');
    ok((await open2.locator('.next-site a.btn').first().getAttribute('href')).endsWith('#/lesson/k-means'), 'sites: the card continues at the last ml-atlas lesson');
    ok(page.errors.length === 0 && open2.errors.length === 0, `data: no console errors ${[...page.errors, ...open2.errors].join(' | ')}`);
  }

  // ---------- a level exam: Intermediate is locked, wrong answers are explained, 100% opens it
  {
    const page = await newPage();
    await open(page, '#/python/collections');
    ok((await page.locator('.panel.locked').count()) === 1, 'level: an Intermediate lesson is locked before the Beginner exam');
    await open(page, '#/python');
    ok((await page.locator('.level-col.is-locked').count()) === 2, 'level: the language page shows Intermediate and Advanced as locked');
    await open(page, '#/python/functions');
    await page.locator('.exam-card a[href$="/level/beginner"]').click();
    await page.waitForSelector('.exam-questions');
    const qs = page.locator('.exam-questions > li');
    ok((await qs.count()) === 10 && (await page.locator('section.task').count()) === 3, 'level exam: ten theory questions and three coding tasks');
    const exams = {};
    const examOf = (slug) => {
      const n = String(TOPIC_ORDER.indexOf(slug) + 1).padStart(2, '0');
      return (exams[slug] ??= parseExam(readFileSync(join(root, `content/python/exams/${n}-${slug}.en.md`), 'utf8')));
    };
    const drawn = () => page.evaluate(() => JSON.parse(localStorage.getItem('codepedia:exam:python/level/beginner')));
    let state = await drawn();
    // first a wrong answer everywhere: every question still shows its explanation
    for (const [i, [slug, k]] of state.qs.entries()) await qs.nth(i).locator('label').nth(examOf(slug).questions[k].options.findIndex((o) => !o.correct)).click();
    await page.locator('.exam-part .btn', { hasText: 'Check answers' }).click();
    ok((await page.locator('.exam-questions .explain.no').count()) === 10, 'level exam: every wrong answer gets an explanation');
    await page.locator('.exam-part .btn', { hasText: 'new questions' }).click();
    state = await drawn();
    for (const [i, [slug, k]] of state.qs.entries()) await qs.nth(i).locator('label').nth(examOf(slug).questions[k].options.findIndex((o) => o.correct)).click();
    await page.locator('.exam-part .btn', { hasText: 'Check answers' }).click();
    ok((await page.locator('.exam-questions .explain.ok').count()) === 10, 'level exam: right answers are explained too');
    for (const [i, [slug, k]] of state.ts.entries()) {
      const task = examOf(slug).tasks[k];
      const box = page.locator('section.task').nth(i);
      await box.locator('.btn.run').click(); // the starter fails, with explanation
      await box.locator('.test-results').waitFor({ timeout: 60_000 });
      if (i === 0) ok((await box.locator('.task-explain').count()) === 1, 'level exam: a failed task shows the explanation');
      await solve(page, box, task.solution);
      await box.locator('.test-results.is-ok').waitFor({ timeout: 60_000 });
    }
    ok((await page.locator('.exam-status.is-passed').count()) > 0, 'level exam: all right gives "Passed with 100%"');
    await open(page, '#/python/collections');
    ok((await page.locator('.panel.locked').count()) === 0 && (await page.locator('figure.example').count()) > 0, 'level: passing the Beginner exam opens Intermediate');
    await open(page, '#/python');
    ok((await page.locator('.level-col.is-locked').count()) === 1, 'level: Advanced stays locked until the Intermediate exam');
    ok(page.errors.length === 0, `level exam: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- chapter practice, hints one at a time, the mini project, the footer
  {
    const page = await newPage();
    await open(page, '#/python/variables/practice');
    await page.waitForSelector('.exam-questions');
    const n = String(TOPIC_ORDER.indexOf('variables') + 1).padStart(2, '0');
    const ex = parseExam(readFileSync(join(root, `content/python/exams/${n}-variables.en.md`), 'utf8'));
    await page.locator('.exam-questions > li').first().locator('label').nth(ex.questions[0].options.findIndex((o) => !o.correct)).click();
    ok((await page.locator('.exam-questions .explain.no').count()) === 1, 'practice: a wrong answer is explained at once');
    const box = page.locator('section.task').first();
    await box.locator('.hint-row .btn').click();
    ok((await box.locator('.hint').count()) === 1 && (await box.locator('.task-explain .btn', { hasText: /solution/i }).count()) === 0, 'practice: "Need a hint?" shows one hint and no solution yet');
    await box.locator('.task-explain .btn').click();
    ok((await box.locator('.hint').count()) === 2 && (await box.locator('.task-explain .btn', { hasText: /solution/i }).count()) === 1, 'practice: the last hint offers the model solution');
    const href = await page.locator('.site-foot a').first().getAttribute('href');
    ok(/github\.com\/.+\/issues\/new/.test(href ?? '') && href.includes(encodeURIComponent('#/python/variables/practice')), 'footer: "Report a problem" opens an issue for this page');

    // predict the output, then fix the bug
    ok((await page.locator('.predict').count()) >= 1, 'practice: "Predict the output" shows programs from the chapter');
    await page.locator('.predict').first().locator('.btn').click();
    ok((await page.locator('.predict-result').count()) === 1, 'practice: the real output can be shown');
    {
      const p2 = await newPage();
      await open(p2, '#/python/intro/practice');
      const crash = p2.locator('.predict').filter({ hasText: 'Print("This one does not")' });
      await crash.locator('textarea').fill('This line runs');
      await crash.locator('.btn').click();
      ok((await crash.locator('.predict-result > p > strong').first().innerText()) === 'Exactly right.', 'practice: a program that crashes only asks for what it prints before the error');
      ok((await crash.locator('.predict-why').innerText()).includes('line 2') && (await crash.locator('.predict-why details').count()) === 1, 'practice: the error is explained, with the full message folded away');
      await p2.context().close();
    }
    const bugs = JSON.parse(readFileSync(join(root, 'content/python/bugs.json'), 'utf8'));
    const bugBox = page.locator('#pb-h + p + section.task');
    ok((await bugBox.count()) === 1, 'practice: a "Fix the bug" task is shown');
    await bugBox.locator('.btn.run').click();
    await bugBox.locator('.test-results').waitFor({ timeout: 60_000 });
    ok((await bugBox.locator('.test-results.is-ok').count()) === 0 && (await bugBox.locator('.hint').first().innerText()).includes(`line ${bugs.variables.line}`), 'practice: the planted bug fails a test and the first hint names its line');
    await solve(page, bugBox, ex.tasks[bugs.variables.task].solution);
    await bugBox.locator('.test-results.is-ok').waitFor({ timeout: 60_000 });
    ok(true, 'practice: the fixed program passes');

    await open(page, '#/python/mini/intermediate');
    ok((await page.locator('.panel.locked').count()) === 1, 'mini project: the Intermediate one is locked before the Beginner exam');
    await open(page, '#/python/mini/beginner');
    const mini = parseExam(readFileSync(join(root, 'content/python/mini/beginner.en.md'), 'utf8'));
    const mbox = page.locator('section.task');
    await mbox.locator('.btn.run').click();
    await mbox.locator('.test-results').waitFor({ timeout: 60_000 });
    ok((await mbox.locator('.test-results.is-ok').count()) === 0 && (await mbox.locator('.hint').count()) === 1, 'mini project: the starter fails its tests and the first hint appears');
    await solve(page, mbox, mini.tasks[0].solution);
    await mbox.locator('.test-results.is-ok').waitFor({ timeout: 60_000 });
    ok((await page.locator('.exam-status.is-passed').count()) === 1, 'mini project: the model solution passes and marks it done');
    await open(page, '#/python');
    ok((await page.locator('.level-mini.is-passed').count()) === 1, 'mini project: the language page shows it as done');
    await open(page, '#/python/variables');
    await open(page, '#/');
    ok((await page.locator('.continue a.btn').innerText()).includes('Python'), 'home: "Pick up where you left off" links to the last chapter');
    await open(page, '#/python/certificate');
    ok((await page.locator('.cert').count()) === 0, 'certificate: not shown before the three level exams are passed');
    await open(page, '#/ai');
    await page.locator('.linefit .btn', { hasText: '20 steps' }).click();
    const err = Number((await page.locator('.linefit-readout strong').innerText()).replace(/[^\d.e+-]/g, ''));
    ok(err < 10, `ai page: twenty learning steps bring the error down (${err})`);
    ok(page.errors.length === 0, `practice and mini project: no console errors ${page.errors.join(' | ')}`);
  }

  // ---------- accessibility: no serious or critical axe findings, light and dark
  for (const theme of ['light', 'dark']) {
    const page = await newPage({}, 'en', true);
    await page.context().addInitScript((th) => localStorage.setItem('codepedia:theme', th), theme);
    for (const hash of ['#/', '#/python', '#/python/variables', '#/python/variables/practice', '#/python/level/beginner', '#/python/mini/beginner', '#/ide', '#/reference', '#/difference/loops', '#/project/python', '#/ai', '#/python/certificate', '#/git', '#/git/branches']) {
      await open(page, hash);
      await page.waitForTimeout(300);
      const r = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze();
      const bad = r.violations.filter((v) => v.impact === 'serious' || v.impact === 'critical');
      ok(!bad.length, `axe ${theme} ${hash}: no serious problems${bad.map((v) => `\n  ${v.id}: ${v.nodes.map((x) => x.target.join(' ')).slice(0, 3).join(', ')}`).join('')}`);
    }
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
    const page = await newPage({}, 'en', true);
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

    const phone = await newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }, 'en', true);
    for (const hash of ['#/', '#/python/concurrency', '#/ide', '#/reference', '#/difference/loops', '#/reference/python', '#/reference?langs=go,rust,c', '#/python/level/beginner', '#/python/mini/beginner', '#/python/variables/practice', '#/project/python', '#/ai', '#/git', '#/git/branches', '#/git/ci']) {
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
