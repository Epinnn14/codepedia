// Checks every lesson, reference sheet and project, then writes src/generated/content-index.json and search-text.json
// (titles, headings and search text, so the site can list and search lessons without loading them).
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { headings, parseExam, parseLesson, parseReference } from '../src/lib/lesson.ts';

const root = new URL('..', import.meta.url).pathname;
const content = join(root, 'content');
const topics = JSON.parse(readFileSync(join(content, 'topics.json'), 'utf8'));
const concepts = JSON.parse(readFileSync(join(content, 'concepts.json'), 'utf8'));
const diagrams = new Set(JSON.parse(readFileSync(join(root, 'src/diagrams/names.json'), 'utf8')));
const LANGS = ['python', 'javascript', 'typescript', 'go', 'java', 'rust', 'c', 'cpp', 'csharp', 'kotlin', 'php', 'ruby'];
const FENCE = { python: 'python', javascript: 'javascript', typescript: 'typescript', go: 'go', java: 'java', rust: 'rust', c: 'c', cpp: 'cpp', csharp: 'csharp', kotlin: 'kotlin', php: 'php', ruby: 'ruby' };
const LOCALES = ['en', 'id'];
const errors = [];
const err = (file, msg) => errors.push(`${file}: ${msg}`);

const plain = (md) =>
  md
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/[#*_>|-]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();

const index = { lessons: {}, exams: {}, minis: {}, reference: {}, projects: {} };
const slugs = topics.map((t) => t.slug);

for (const lang of LANGS) {
  const dir = join(content, lang);
  if (!existsSync(dir)) continue;
  const files = readdirSync(dir);
  for (const f of files) {
    const m = f.match(/^(\d\d)-([\w-]+)\.(en|id)\.md$/);
    if (!m) {
      if (f.endsWith('.md') && !/^(reference|project\.(en|id))\.md$/.test(f)) err(`${lang}/${f}`, 'file name should be NN-slug.en.md or NN-slug.id.md');
      continue;
    }
    const [, num, slug, locale] = m;
    const file = `${lang}/${f}`;
    const ti = slugs.indexOf(slug);
    if (ti < 0) err(file, `unknown topic "${slug}" (see content/topics.json)`);
    else if (Number(num) !== ti + 1) err(file, `number should be ${String(ti + 1).padStart(2, '0')}`);
    const src = readFileSync(join(dir, f), 'utf8');
    const lesson = parseLesson(src);
    for (const k of ['title', 'summary']) if (!lesson.meta[k]) err(file, `front matter needs "${k}"`);
    if (!['beginner', 'intermediate', 'advanced', 'dsa', 'data'].includes(lesson.meta.level)) err(file, 'level must be beginner, intermediate, advanced, dsa or data');
    if (ti >= 0 && topics[ti].langs && !topics[ti].langs.includes(lang)) err(file, `topic "${slug}" is only for ${topics[ti].langs.join(', ')}`);
    if (ti >= 0 && lesson.meta.level !== topics[ti].level) err(file, `level should be ${topics[ti].level}, like the topic`);
    let runnable = 0;
    let quizzes = 0;
    for (const s of lesson.segments) {
      if (s.kind === 'code') {
        if (s.run) {
          runnable++;
          if (s.lang !== FENCE[lang]) err(file, `runnable block in "${s.lang}", expected "${FENCE[lang]}"`);
          if (s.output === undefined) err(file, `runnable block "${s.code.split('\n')[0]}" needs an \`\`\`output block after it`);
        }
        if (!s.lang) err(file, 'code block without a language');
      }
      if (s.kind === 'diagram' && !diagrams.has(s.name)) err(file, `unknown diagram "${s.name}"`);
      if (s.kind === 'quiz') {
        quizzes++;
        if (s.questions.length < 3) err(file, 'a quiz needs at least 3 questions');
        s.questions.forEach((q, i) => {
          if (q.options.filter((o) => o.correct).length !== 1) err(file, `quiz question ${i + 1} needs exactly one [x]`);
          if (q.options.length < 3) err(file, `quiz question ${i + 1} needs at least 3 options`);
          if (!q.explain) err(file, `quiz question ${i + 1} needs an explanation (> line)`);
        });
      }
      if (s.kind === 'md' && /—/.test(s.text)) err(file, 'no em dashes in the text, use a comma, colon or parentheses');
    }
    if (!runnable) err(file, 'a lesson needs at least one runnable example');
    if (quizzes !== 1) err(file, 'a lesson needs exactly one quiz');
    index.lessons[lang] ??= {};
    index.lessons[lang][slug] ??= {};
    index.lessons[lang][slug][locale] = {
      title: lesson.meta.title,
      summary: lesson.meta.summary,
      minutes: lesson.meta.minutes,
      level: lesson.meta.level,
      headings: headings(lesson),
      runnable,
      text: plain(lesson.segments.filter((s) => s.kind === 'md').map((s) => s.text).join(' ')).slice(0, 4000),
    };
  }
  for (const [slug, byLocale] of Object.entries(index.lessons[lang] ?? {})) {
    for (const l of LOCALES) if (!byLocale[l]) err(`${lang}/${slug}`, `missing the ${l === 'en' ? 'English' : 'Indonesian'} version`);
  }
  // chapter exams: one per lesson, in both locales
  const exams = join(dir, 'exams');
  const examFiles = existsSync(exams) ? readdirSync(exams).filter((f) => f.endsWith('.md')) : [];
  for (const f of examFiles) {
    const file = `${lang}/exams/${f}`;
    const m = f.match(/^(\d\d)-([\w-]+)\.(en|id)\.md$/);
    if (!m) {
      err(file, 'file name should be NN-slug.en.md or NN-slug.id.md');
      continue;
    }
    const [, num, slug, locale] = m;
    if (!index.lessons[lang]?.[slug]?.[locale]) err(file, 'an exam needs its lesson');
    if (Number(num) !== slugs.indexOf(slug) + 1) err(file, 'wrong topic number');
    const src = readFileSync(join(exams, f), 'utf8');
    if (/—/.test(src)) err(file, 'no em dashes, use a comma, colon or parentheses');
    const exam = parseExam(src);
    if (!exam.title) err(file, 'front matter needs "title"');
    if (exam.questions.length < 3) err(file, 'an exam needs at least 3 theory questions');
    exam.questions.forEach((q, i) => {
      if (q.options.filter((o) => o.correct).length !== 1) err(file, `question ${i + 1} needs exactly one [x]`);
      if (q.options.length < 3) err(file, `question ${i + 1} needs at least 3 options`);
      if (!q.explain) err(file, `question ${i + 1} needs an explanation (> line)`);
    });
    if (exam.tasks.length < 2) err(file, 'an exam needs at least 2 coding tasks');
    exam.tasks.forEach((t, i) => {
      const what = `task ${i + 1}${t.title ? ` "${t.title}"` : ''}`;
      if (!t.title) err(file, `${what} needs a "## " title`);
      if (!t.statement) err(file, `${what} needs a statement`);
      if (t.lang !== FENCE[lang]) err(file, `${what}: starter and solution must be \`\`\`${FENCE[lang]} blocks`);
      if (!t.starter.trim() || !t.solution.trim()) err(file, `${what} needs a starter and a solution`);
      if (t.tests.length < 3) err(file, `${what} needs at least 3 tests`);
      if (t.explain.length < 80) err(file, `${what} needs an explanation (<!-- explain -->) of theory and practice`);
      else if (t.explain.split(/\n\s*\n/).length < 2) err(file, `${what}: the explanation needs a theory and a practice paragraph (they become the hints)`);
    });
    index.exams[lang] ??= {};
    index.exams[lang][slug] ??= {};
    index.exams[lang][slug][locale] = { questions: exam.questions.length, tasks: exam.tasks.length };
  }
  for (const slug of Object.keys(index.lessons[lang] ?? {})) {
    for (const l of LOCALES) if (!index.exams[lang]?.[slug]?.[l]) err(`${lang}/${slug}`, `missing the ${l === 'en' ? 'English' : 'Indonesian'} chapter exam (content/${lang}/exams/)`);
  }
  // fix-the-bug tasks: content/<lang>/bugs.json, one exam solution per chapter with one line changed
  const bugsFile = join(dir, 'bugs.json');
  if (existsSync(bugsFile)) {
    const bugs = JSON.parse(readFileSync(bugsFile, 'utf8'));
    for (const [slug, bug] of Object.entries(bugs)) {
      const what = `${lang}/bugs.json ${slug}`;
      const n = String(slugs.indexOf(slug) + 1).padStart(2, '0');
      const examFile = join(exams, `${n}-${slug}.en.md`);
      if (!existsSync(examFile)) {
        err(what, 'no chapter exam with this slug');
        continue;
      }
      const tasks = parseExam(readFileSync(examFile, 'utf8')).tasks;
      const sol = tasks[bug.task]?.solution;
      if (!sol) {
        err(what, `task ${bug.task + 1} does not exist`);
        continue;
      }
      const a = sol.split('\n');
      const b = String(bug.code ?? '').split('\n');
      const changed = a.map((l, i) => (l !== b[i] ? i + 1 : 0)).filter(Boolean);
      if (a.length !== b.length || changed.length !== 1 || changed[0] !== bug.line) err(what, `the bug must change exactly line ${bug.line} of the model solution`);
    }
  }
  // mini projects: content/<lang>/mini/<level>.<locale>.md, one coding task in the exam format
  const minis = join(dir, 'mini');
  if (existsSync(minis)) {
    for (const f of readdirSync(minis).filter((x) => x.endsWith('.md'))) {
      const file = `${lang}/mini/${f}`;
      const m = f.match(/^(beginner|intermediate|advanced)\.(en|id)\.md$/);
      if (!m) {
        err(file, 'file name should be <level>.en.md or <level>.id.md');
        continue;
      }
      const src = readFileSync(join(minis, f), 'utf8');
      if (/—/.test(src)) err(file, 'no em dashes, use a comma, colon or parentheses');
      const mini = parseExam(src);
      if (!mini.title) err(file, 'front matter needs "title"');
      if (mini.tasks.length !== 1) err(file, 'a mini project has exactly one coding task');
      for (const t of mini.tasks) {
        if (t.lang !== FENCE[lang]) err(file, `starter and solution must be \`\`\`${FENCE[lang]} blocks`);
        if (!t.starter.trim() || !t.solution.trim()) err(file, 'needs a starter and a solution');
        if (t.tests.length < 3) err(file, 'needs at least 3 tests');
        if (t.explain.split(/\n\s*\n/).length < 2) err(file, 'the explanation needs a theory and a practice paragraph (they become the hints)');
      }
      index.minis[lang] ??= {};
      index.minis[lang][m[1]] ??= {};
      index.minis[lang][m[1]][m[2]] = { title: mini.title };
    }
    for (const [level, locs] of Object.entries(index.minis[lang] ?? {})) {
      for (const l of LOCALES) if (!locs[l]) err(`${lang}/mini/${level}`, `missing the ${l} version`);
    }
  }
  const ref = join(dir, 'reference.md');
  if (existsSync(ref)) {
    const r = parseReference(readFileSync(ref, 'utf8'));
    for (const k of Object.keys(r)) if (!concepts.some((c) => c.id === k)) err(`${lang}/reference.md`, `unknown concept "${k}"`);
    index.reference[lang] = r;
  }
  const proj = join(dir, 'project');
  if (existsSync(proj)) {
    const main = readdirSync(proj).find((f) => !f.endsWith('.md') && !f.endsWith('.txt'));
    if (!main) err(`${lang}/project`, 'no program file');
    const locales = LOCALES.filter((l) => existsSync(join(dir, `project.${l}.md`)));
    if (locales.length !== LOCALES.length) err(`${lang}/project`, 'needs project.en.md and project.id.md');
    index.projects[lang] = { file: main, stdin: existsSync(join(proj, 'input.txt')) ? readFileSync(join(proj, 'input.txt'), 'utf8') : '' };
  }
}

// level exams draw from the chapter exams of a level: both locales must line up, and the pool must be big enough
for (const lang of LANGS) {
  const ex = index.exams[lang];
  if (!ex) continue;
  for (const slug of Object.keys(ex)) {
    const [a, b] = LOCALES.map((l) => ex[slug][l]);
    if (a && b && (a.questions !== b.questions || a.tasks !== b.tasks)) err(`${lang}/exams/${slug}`, 'the English and Indonesian exams need the same number of questions and tasks (level exams pick by position)');
  }
  for (const level of ['beginner', 'intermediate', 'advanced']) {
    const slugs = topics.filter((t) => t.level === level && ex[t.slug]).map((t) => t.slug);
    if (!slugs.length) continue;
    const q = slugs.reduce((n, s) => n + (ex[s].en?.questions ?? 0), 0);
    const withTasks = slugs.filter((s) => ex[s].en?.tasks).length;
    if (q < 10) err(`${lang}/${level}`, `the level exam needs at least 10 theory questions in its chapters, found ${q}`);
    if (withTasks < 3) err(`${lang}/${level}`, `the level exam needs coding tasks in at least 3 chapters, found ${withTasks}`);
  }
}

// the Difference page: a note, a fun fact and a table cell for every concept
const differences = JSON.parse(readFileSync(join(content, 'differences.json'), 'utf8'));
for (const c of concepts) {
  const d = differences[c.id];
  if (!d) {
    err('differences.json', `missing concept "${c.id}"`);
    continue;
  }
  for (const part of ['label', 'note', 'fact']) for (const l of LOCALES) if (!d[part]?.[l]) err('differences.json', `${c.id}: missing ${part}.${l}`);
  for (const lang of LANGS) {
    const cell = d.table?.[lang];
    if (!cell || (typeof cell === 'object' && LOCALES.some((l) => !cell[l]))) err('differences.json', `${c.id}: missing table.${lang} (code, or { en, id } for a note)`);
  }
}
for (const k of Object.keys(differences)) if (!concepts.some((c) => c.id === k)) err('differences.json', `unknown concept "${k}"`);

// CS tracks (Git, SQL, tools, maths, security): shared by every language; their runnable examples are SQL or Python
const tracks = JSON.parse(readFileSync(join(content, 'tracks.json'), 'utf8'));
index.tracks = {};
for (const track of tracks) {
  const dir = join(content, track.id);
  if (!existsSync(dir)) continue;
  const bySlug = {};
  for (const f of readdirSync(dir).sort()) {
    const file = `${track.id}/${f}`;
    const m = f.match(/^(\d\d)-([\w-]+)\.(en|id)\.md$/);
    if (!m) {
      if (f.endsWith('.md')) err(file, 'file name should be NN-slug.en.md or NN-slug.id.md');
      continue;
    }
    const [, num, slug, locale] = m;
    const lesson = parseLesson(readFileSync(join(dir, f), 'utf8'));
    for (const k of ['title', 'summary', 'minutes']) if (!lesson.meta[k]) err(file, `front matter needs "${k}"`);
    let quizzes = 0;
    let runnable = 0;
    for (const s of lesson.segments) {
      if (s.kind === 'code' && !s.lang) err(file, 'code block without a language');
      if (s.kind === 'code' && s.run) {
        runnable++;
        if (!['sql', 'python'].includes(s.lang)) err(file, `runnable block in "${s.lang}": track examples run SQL or Python`);
        if (s.output === undefined) err(file, `runnable block "${s.code.split('\n')[0]}" needs an \`\`\`output block after it`);
      }
      if (s.kind === 'diagram' && !diagrams.has(s.name)) err(file, `unknown diagram "${s.name}"`);
      if (s.kind === 'quiz') {
        quizzes++;
        if (s.questions.length < 3) err(file, 'a quiz needs at least 3 questions');
        s.questions.forEach((q, i) => {
          if (q.options.filter((o) => o.correct).length !== 1) err(file, `quiz question ${i + 1} needs exactly one [x]`);
          if (q.options.length < 3) err(file, `quiz question ${i + 1} needs at least 3 options`);
          if (!q.explain) err(file, `quiz question ${i + 1} needs an explanation (> line)`);
        });
      }
      if (s.kind === 'md' && /—/.test(s.text)) err(file, 'no em dashes in the text, use a comma, colon or parentheses');
    }
    if (quizzes !== 1) err(file, 'a chapter needs exactly one quiz');
    const entry = (bySlug[slug] ??= { slug, n: Number(num) });
    if (entry.n !== Number(num)) err(file, `the English and Indonesian files of "${slug}" need the same number`);
    entry[locale] = {
      title: lesson.meta.title,
      summary: lesson.meta.summary,
      minutes: lesson.meta.minutes,
      headings: headings(lesson),
      runnable,
      text: plain(lesson.segments.filter((s) => s.kind === 'md').map((s) => s.text).join(' ')).slice(0, 4000),
    };
  }
  const list = Object.values(bySlug).sort((a, b) => a.n - b.n);
  list.forEach((g, i) => {
    if (g.n !== i + 1) err(`${track.id}/${g.slug}`, `number should be ${String(i + 1).padStart(2, '0')}`);
    for (const l of LOCALES) if (!g[l]) err(`${track.id}/${g.slug}`, `missing the ${l === 'en' ? 'English' : 'Indonesian'} version`);
  });
  index.tracks[track.id] = list;
}

if (errors.length) {
  console.error(errors.map((e) => `✗ ${e}`).join('\n'));
  console.error(`\n${errors.length} problem(s) in content/`);
  process.exit(1);
}
mkdirSync(join(root, 'src/generated'), { recursive: true });
// the lesson text is only needed by search, so it goes to its own file that loads when search opens
const searchText = {};
for (const [track, list] of Object.entries(index.tracks))
  for (const g of list)
    for (const loc of LOCALES) {
      searchText[`${track}/${g.slug}/${loc}`] = g[loc].text;
      delete g[loc].text;
    }
for (const [lang, lessons] of Object.entries(index.lessons))
  for (const [slug, locs] of Object.entries(lessons))
    for (const [loc, info] of Object.entries(locs)) {
      searchText[`${lang}/${slug}/${loc}`] = info.text;
      delete info.text;
    }
// the reference sheets are only needed by the Reference and Difference pages, which load on demand
writeFileSync(join(root, 'src/generated/reference.json'), JSON.stringify(index.reference));
delete index.reference;
writeFileSync(join(root, 'src/generated/content-index.json'), JSON.stringify(index));
writeFileSync(join(root, 'src/generated/search-text.json'), JSON.stringify(searchText));
const n = Object.values(index.lessons).reduce((a, l) => a + Object.keys(l).length, 0);
const e = Object.values(index.exams).reduce((a, l) => a + Object.keys(l).length, 0);
console.log(`content: ${n} lessons and ${e} chapter exams in ${Object.keys(index.lessons).length} language(s), all good`);
