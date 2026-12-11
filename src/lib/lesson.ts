/**
 * The lesson format (shared by the site and the Node scripts):
 *
 *   ---
 *   title: Variables, values and types
 *   level: beginner
 *   minutes: 15
 *   summary: One sentence for the topic list.
 *   ---
 *   Markdown text…
 *
 *   ```python run stdin="Ana\n"        <- a runnable example (stdin and title are optional)
 *   name = input()
 *   ```
 *   ```output                          <- what it prints; checked by `npm run check`
 *   Ana
 *   ```
 *   <!-- diagram: call-stack -->       <- a drawn diagram (src/diagrams)
 *   <!-- quiz --> … <!-- /quiz -->     <- multiple-choice questions with explanations
 */
export interface FrontMatter {
  title: string;
  level: 'beginner' | 'intermediate' | 'advanced';
  minutes: number;
  summary: string;
}

export interface CodeSegment {
  kind: 'code';
  lang: string;
  code: string;
  run: boolean;
  stdin: string;
  title?: string;
  /** expected output (```output block right after) */
  output?: string;
}
export interface QuizQuestion {
  prompt: string;
  options: { text: string; correct: boolean }[];
  explain: string;
}
export type Segment =
  | { kind: 'md'; text: string }
  | CodeSegment
  | { kind: 'quiz'; questions: QuizQuestion[] }
  | { kind: 'diagram'; name: string };

export interface Lesson {
  meta: FrontMatter;
  segments: Segment[];
}

export function parseFrontMatter(src: string): { meta: Record<string, string>; body: string } {
  const m = src.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!m) return { meta: {}, body: src };
  const meta: Record<string, string> = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^(\w+):\s*(.*)$/);
    if (kv) meta[kv[1]] = kv[2].trim().replace(/^"(.*)"$/, '$1');
  }
  return { meta, body: src.slice(m[0].length) };
}

/** `python run stdin="a\nb" title="Two lines"` → { lang, flags, attrs } */
export function parseInfo(info: string) {
  const [lang = '', ...rest] = info.trim().split(/\s+/);
  const attrs: Record<string, string> = {};
  const flags = new Set<string>();
  const re = /(\w+)="((?:[^"\\]|\\.)*)"|(\w+)/g;
  const tail = info.trim().slice(lang.length);
  let m: RegExpExecArray | null;
  while ((m = re.exec(tail))) {
    if (m[1]) attrs[m[1]] = m[2].replace(/\\n/g, '\n').replace(/\\"/g, '"').replace(/\\\\/g, '\\');
    else if (m[3]) flags.add(m[3]);
  }
  void rest;
  return { lang, flags, attrs };
}

export function parseQuiz(src: string): QuizQuestion[] {
  const qs: QuizQuestion[] = [];
  let cur: QuizQuestion | null = null;
  for (const raw of src.split(/\r?\n/)) {
    const line = raw.replace(/\s+$/, '');
    const q = line.match(/^\d+\.\s+(.*)$/);
    const o = line.match(/^\s+-\s+\[( |x)\]\s+(.*)$/);
    const e = line.match(/^\s+>\s?(.*)$/);
    if (q) {
      cur = { prompt: q[1], options: [], explain: '' };
      qs.push(cur);
    } else if (o && cur) cur.options.push({ text: o[2], correct: o[1] === 'x' });
    else if (e && cur) cur.explain += (cur.explain ? ' ' : '') + e[1];
  }
  return qs;
}

export function parseLesson(src: string): Lesson {
  const { meta, body } = parseFrontMatter(src);
  const segments: Segment[] = [];
  const lines = body.split(/\r?\n/);
  let md: string[] = [];
  const flush = () => {
    const text = md.join('\n');
    if (text.trim()) segments.push({ kind: 'md', text });
    md = [];
  };
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const fence = line.match(/^(```+|~~~+)(.*)$/);
    const diagram = line.match(/^<!--\s*diagram:\s*([\w-]+)\s*-->$/);
    if (diagram) {
      flush();
      segments.push({ kind: 'diagram', name: diagram[1] });
      continue;
    }
    if (/^<!--\s*quiz\s*-->$/.test(line)) {
      flush();
      const start = i + 1;
      while (i < lines.length && !/^<!--\s*\/quiz\s*-->$/.test(lines[i])) i++;
      segments.push({ kind: 'quiz', questions: parseQuiz(lines.slice(start, i).join('\n')) });
      continue;
    }
    if (fence) {
      const close = fence[1];
      const info = parseInfo(fence[2]);
      const start = i + 1;
      i++;
      while (i < lines.length && !lines[i].startsWith(close)) i++;
      const code = lines.slice(start, i).join('\n');
      if (info.lang === 'output') {
        const prev = segments.at(-1);
        if (prev?.kind === 'code' && md.join('').trim() === '') {
          prev.output = code.endsWith('\n') || code === '' ? code : code + '\n';
          md = [];
          continue;
        }
      }
      flush();
      segments.push({
        kind: 'code',
        lang: info.lang,
        code: code + '\n',
        run: info.flags.has('run'),
        stdin: info.attrs.stdin ?? '',
        title: info.attrs.title,
      });
      continue;
    }
    md.push(line);
  }
  flush();
  return {
    meta: {
      title: meta.title ?? '',
      level: (meta.level as FrontMatter['level']) ?? 'beginner',
      minutes: Number(meta.minutes ?? 10),
      summary: meta.summary ?? '',
    },
    segments,
  };
}

/** "## Heading" lines of a lesson, for its table of contents */
export function headings(lesson: Lesson): { id: string; text: string }[] {
  const out: { id: string; text: string }[] = [];
  for (const s of lesson.segments) {
    if (s.kind !== 'md') continue;
    for (const m of s.text.matchAll(/^##\s+(.+)$/gm)) out.push({ id: slugify(m[1]), text: m[1].replace(/`/g, '') });
  }
  return out;
}

export function slugify(s: string): string {
  return s
    .toLowerCase()
    .replace(/`/g, '')
    .replace(/[^\p{L}\p{N}]+/gu, '-')
    .replace(/^-|-$/g, '');
}

/** reference.md: "## concept-id" followed by one code block */
export function parseReference(src: string): Record<string, string> {
  const out: Record<string, string> = {};
  const re = /^##\s+([\w-]+)\s*\n+```[^\n]*\n([\s\S]*?)\n```/gm;
  let m: RegExpExecArray | null;
  while ((m = re.exec(src))) out[m[1]] = m[2] + '\n';
  return out;
}

/**
 * A chapter exam: content/<lang>/exams/NN-topic.<locale>.md
 *
 *   ---
 *   title: Exam: Loops
 *   ---
 *   Intro text.
 *   <!-- quiz --> … <!-- /quiz -->          theory questions, each with an explanation
 *   <!-- task -->                             one coding task (repeat for more)
 *   ## Sum from 1 to n
 *   What to write, the input and the output.
 *   ```python starter                       what the editor starts with
 *   ```python solution                      a model answer, checked by `npm run check`
 *   ```tests                                in: / out: pairs, separated by a line "---"
 *   <!-- explain -->                          theory + practice, shown after every check
 *   <!-- /task -->
 */
export interface ExamTest {
  input: string;
  output: string;
}
export interface ExamTask {
  title: string;
  statement: string;
  lang: string;
  starter: string;
  solution: string;
  tests: ExamTest[];
  explain: string;
}
export interface Exam {
  title: string;
  intro: string;
  questions: QuizQuestion[];
  tasks: ExamTask[];
}

const lines2text = (ls: string[]) => (ls.length ? ls.join('\n') + '\n' : '');

export function parseTests(src: string): ExamTest[] {
  const tests: ExamTest[] = [];
  for (const part of src.split(/^---[ \t]*$/m)) {
    const ls = part.replace(/^\n+/, '').replace(/\n+$/, '').split('\n');
    const i = ls.findIndex((l) => /^in:\s*$/.test(l));
    const o = ls.findIndex((l) => /^out:\s*$/.test(l));
    if (i < 0 || o < i) continue;
    tests.push({ input: lines2text(ls.slice(i + 1, o)), output: lines2text(ls.slice(o + 1)) });
  }
  return tests;
}

function fenceBlock(src: string, kind: string): { lang: string; code: string } | null {
  const m = new RegExp('^(```+)([\\w+#-]*)[ \\t]+' + kind + '[ \\t]*\\n([\\s\\S]*?)\\n?\\1[ \\t]*$', 'm').exec(src);
  return m ? { lang: m[2], code: m[3] + '\n' } : null;
}

export function parseExam(src: string): Exam {
  const { meta, body } = parseFrontMatter(src);
  const quiz = /<!--\s*quiz\s*-->([\s\S]*?)<!--\s*\/quiz\s*-->/.exec(body);
  const firstMark = body.search(/<!--\s*(quiz|task)\s*-->/);
  const tasks: ExamTask[] = [];
  for (const m of body.matchAll(/<!--\s*task\s*-->([\s\S]*?)<!--\s*\/task\s*-->/g)) {
    const t = m[1];
    const title = /^##\s+(.+)$/m.exec(t);
    const starter = fenceBlock(t, 'starter');
    const solution = fenceBlock(t, 'solution');
    const tests = /^```tests[ \t]*\n([\s\S]*?)\n?```[ \t]*$/m.exec(t);
    const explainAt = t.search(/<!--\s*explain\s*-->/);
    const afterTitle = title ? t.slice(t.indexOf(title[0]) + title[0].length) : t;
    // the statement may hold its own example blocks; it ends where the starter code begins
    const firstFence = afterTitle.search(/^```+[\w+#-]*[ \t]+starter[ \t]*$/m);
    tasks.push({
      title: title?.[1].trim() ?? '',
      statement: (firstFence >= 0 ? afterTitle.slice(0, firstFence) : afterTitle).trim(),
      lang: starter?.lang ?? solution?.lang ?? '',
      starter: starter?.code ?? '',
      solution: solution?.code ?? '',
      tests: tests ? parseTests(tests[1]) : [],
      explain: explainAt >= 0 ? t.slice(explainAt).replace(/<!--\s*explain\s*-->/, '').trim() : '',
    });
  }
  return {
    title: meta.title ?? '',
    intro: (firstMark >= 0 ? body.slice(0, firstMark) : body).trim(),
    questions: quiz ? parseQuiz(quiz[1]) : [],
    tasks,
  };
}

/** Output comparison for exam tests: trailing spaces on each line and trailing blank lines do not count. */
export const normalizeOutput = (s: string) =>
  s
    .replace(/\r/g, '')
    .split('\n')
    .map((l) => l.trimEnd())
    .join('\n')
    .replace(/\n+$/, '');
