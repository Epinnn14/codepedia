import { describe, expect, it } from 'vitest';
import { parseFrontMatter, parseInfo, parseLesson, parseQuiz, parseReference, slugify } from '../src/lib/lesson';

const LESSON = `---
title: Loops
level: beginner
minutes: 10
summary: Repeat things.
---

## Counting

Some text.

\`\`\`python run stdin="3\\n" title="count.py"
n = int(input())
print(n)
\`\`\`
\`\`\`output
3
3
\`\`\`

\`\`\`text
static
\`\`\`

<!-- diagram: call-stack -->

<!-- quiz -->
1. Which is a loop?
   - [ ] if
   - [x] for
   - [ ] def
   > for repeats.
<!-- /quiz -->
`;

describe('lesson format', () => {
  it('reads front matter', () => {
    const { meta, body } = parseFrontMatter(LESSON);
    expect(meta).toMatchObject({ title: 'Loops', level: 'beginner', minutes: '10' });
    expect(body.trimStart().startsWith('## Counting')).toBe(true);
  });

  it('reads code fence options', () => {
    const info = parseInfo('python run stdin="a\\nb" title="x.py"');
    expect(info.lang).toBe('python');
    expect(info.flags.has('run')).toBe(true);
    expect(info.attrs).toEqual({ stdin: 'a\nb', title: 'x.py' });
  });

  it('splits a lesson into segments', () => {
    const l = parseLesson(LESSON);
    const kinds = l.segments.map((s) => s.kind);
    expect(kinds).toContain('diagram');
    expect(kinds.filter((k) => k === 'quiz')).toHaveLength(1);
    const code = l.segments.filter((s) => s.kind === 'code');
    expect(code).toHaveLength(2);
    const run = code[0] as Extract<(typeof l.segments)[number], { kind: 'code' }>;
    expect(run.run).toBe(true);
    expect(run.code).toBe('n = int(input())\nprint(n)\n');
    expect(run.output).toBe('3\n3\n');
    expect((code[1] as typeof run).run).toBe(false);
  });

  it('reads a quiz', () => {
    const q = parseQuiz('1. Q?\n   - [ ] a\n   - [x] b\n   - [ ] c\n   > because\n2. R?\n   - [x] d\n   - [ ] e\n   - [ ] f\n   > why');
    expect(q).toHaveLength(2);
    expect(q[0].options.map((o) => o.correct)).toEqual([false, true, false]);
    expect(q[1].explain).toBe('why');
  });

  it('reads a reference sheet', () => {
    const r = parseReference('# x\n\n## hello\n```python\nprint(1)\n```\n\n## if\n```python\nif a:\n    b()\n```\n');
    expect(r).toEqual({ hello: 'print(1)\n', if: 'if a:\n    b()\n' });
  });

  it('makes heading ids', () => {
    expect(slugify('Loop over items, not indexes')).toBe('loop-over-items-not-indexes');
    expect(slugify('try … except')).not.toMatch(/[^a-z0-9-]/);
  });
});

import { normalizeOutput, parseExam } from '../src/lib/lesson';

const EXAM = `---
title: Exam: Loops
---
Pass with 100%.

<!-- quiz -->
1. Q?
   - [ ] a
   - [x] b
   - [ ] c
   > because
<!-- /quiz -->

<!-- task -->
## Sum from 1 to n

Read **n**, print the sum.

\`\`\`text
example
\`\`\`

\`\`\`python starter
n = int(input())
\`\`\`

\`\`\`python solution
n = int(input())
print(sum(range(1, n + 1)))
\`\`\`

\`\`\`tests
in:
5
out:
15
---
in:
out:
nothing read
\`\`\`

<!-- explain -->
Use a loop or the formula.
<!-- /task -->
`;

describe('exam format', () => {
  it('reads theory, tasks and tests', () => {
    const e = parseExam(EXAM);
    expect(e.title).toBe('Exam: Loops');
    expect(e.intro).toBe('Pass with 100%.');
    expect(e.questions).toHaveLength(1);
    expect(e.tasks).toHaveLength(1);
    const t = e.tasks[0];
    expect(t.title).toBe('Sum from 1 to n');
    expect(t.statement).toBe('Read **n**, print the sum.\n\n```text\nexample\n```');
    expect(t.lang).toBe('python');
    expect(t.starter).toBe('n = int(input())\n');
    expect(t.solution).toContain('sum(range');
    expect(t.tests).toEqual([
      { input: '5\n', output: '15\n' },
      { input: '', output: 'nothing read\n' },
    ]);
    expect(t.explain).toBe('Use a loop or the formula.');
  });

  it('ignores trailing spaces and blank lines when comparing output', () => {
    expect(normalizeOutput('1 2 \r\n3\n\n')).toBe(normalizeOutput('1 2\n3'));
    expect(normalizeOutput('1\n\n2')).not.toBe(normalizeOutput('1\n2'));
  });
});
