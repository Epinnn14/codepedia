import type { LangId } from '../langs';
import { useLanguages } from '../editor-langs';
import type { Segment } from '../lib/lesson';
import Diagram from '../diagrams';
import Markdown from './Markdown';
import Quiz from './Quiz';
import Runnable from './Runnable';
import { highlight } from '../highlight';

/** Renders a parsed lesson: text, runnable examples, static code, diagrams and the quiz. */
export default function LessonBody({ segments, lang, id }: { segments: Segment[]; lang: LangId; id: string }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  let n = 0;
  return (
    <>
      {segments.map((s, i) => {
        if (s.kind === 'md') return <Markdown key={i} text={s.text} />;
        if (s.kind === 'diagram') return <Diagram key={i} name={s.name} />;
        if (s.kind === 'quiz') return <Quiz key={i} questions={s.questions} id={`${id}-quiz`} />;
        if (s.run) {
          n++;
          return <Runnable key={`${id}-${i}`} lang={lang} code={s.code} stdin={s.stdin} expected={s.output} title={s.title} index={n} />;
        }
        return (
          <pre key={i} className="code-static" data-lang={s.lang}>
            {s.title && <span className="code-title">{s.title}</span>}
            <code dangerouslySetInnerHTML={{ __html: highlight(s.code.replace(/\n$/, ''), s.lang) }} />
          </pre>
        );
      })}
    </>
  );
}
