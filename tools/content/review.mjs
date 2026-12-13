// prints each runnable example's code and output (for reviewing generated outputs)
import { readFileSync } from 'node:fs';
import { parseLesson } from '../../src/lib/lesson.ts';
for (const f of process.argv.slice(2)) {
  const l = parseLesson(readFileSync(f, 'utf8'));
  let n = 0;
  for (const s of l.segments) if (s.kind === 'code' && s.run) {
    n++;
    console.log(`----- ${f.split('/').pop()} #${n}${s.stdin ? ' stdin=' + JSON.stringify(s.stdin) : ''}\n${s.code}>>>\n${s.output}`);
  }
}
