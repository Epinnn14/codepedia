import type { LangId } from '../langs';
import { useLanguages } from '../editor-langs';
import type { Segment } from '../lib/lesson';
import Diagram from '../diagrams';
import Markdown from './Markdown';
import Quiz from './Quiz';
import Runnable from './Runnable';
import { highlight } from '../highlight';
import { markRan, saveQuiz, useChapter } from '../lib/chapter';

/** Renders a parsed lesson: text, runnable examples, static code, diagrams and the quiz. */
export default function LessonBody({ segments, lang, id, track }: { segments: Segment[]; lang: LangId; id: string; track?: string }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  // track: the chapter whose progress (examples run, quiz answers) is saved; none in reading mode
  const saved = useChapter(track ?? '');
  let n = 0;
  return (
    <>
      {segments.map((s, i) => {
        if (s.kind === 'md') return <Markdown key={i} text={s.text} />;
        if (s.kind === 'diagram') return <Diagram key={i} name={s.name} />;
        if (s.kind === 'quiz')
          return <Quiz key={i} questions={s.questions} id={`${id}-quiz`} initial={track ? saved.quiz : undefined} onChange={track ? (p) => saveQuiz(track, p) : undefined} />;
        if (s.run) {
          n++;
          return <Runnable key={`${id}-${i}`} lang={s.lang === 'sql' ? 'sql' : lang} code={s.code} stdin={s.stdin} expected={s.output} title={s.title} index={n} onRun={track ? () => markRan(track) : undefined} />;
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
