import { useState } from 'react';
import { t } from '../i18n';
import type { QuizQuestion } from '../lib/lesson';
import { inlineMd } from './Markdown';

/** Multiple choice; every answer shows why it is right or wrong. */
export default function Quiz({ questions, id, initial, onChange }: { questions: QuizQuestion[]; id: string; initial?: (number | null)[]; onChange?: (picked: (number | null)[]) => void }) {
  const [picked, setPickedState] = useState<(number | null)[]>(() => questions.map((_, i) => initial?.[i] ?? null));
  // called from click handlers only, so saving the answers never happens during a render
  const setPicked = (f: (all: (number | null)[]) => (number | null)[]) => {
    const next = f(picked);
    setPickedState(next);
    onChange?.(next);
  };
  const answered = picked.filter((p) => p !== null).length;
  const right = picked.filter((p, i) => p !== null && questions[i].options[p].correct).length;
  return (
    <section className="quiz" aria-labelledby={`${id}-h`}>
      <h2 id={`${id}-h`}>{t('quiz')}</h2>
      <ol>
        {questions.map((q, qi) => {
          const p = picked[qi];
          return (
            <li key={qi}>
              <fieldset>
                <legend>
                  <span className="q-no">{qi + 1}.</span> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.prompt) }} />
                </legend>
                {q.options.map((o, oi) => {
                  const chosen = p === oi;
                  const state = p === null ? '' : o.correct ? ' is-right' : chosen ? ' is-wrong' : ' is-dim';
                  return (
                    <label key={oi} className={`option${state}`}>
                      <input
                        type="radio"
                        name={`${id}-${qi}`}
                        checked={chosen}
                        disabled={p !== null}
                        onChange={() => setPicked((all) => all.map((x, i) => (i === qi ? oi : x)))}
                      />
                      <span dangerouslySetInnerHTML={{ __html: inlineMd(o.text) }} />
                    </label>
                  );
                })}
                {p !== null && (
                  <p className={`explain ${q.options[p].correct ? 'ok' : 'no'}`} role="status">
                    <strong>{q.options[p].correct ? t('correct') : t('notQuite')}</strong> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.explain) }} />
                  </p>
                )}
              </fieldset>
            </li>
          );
        })}
      </ol>
      {answered === questions.length && (
        <p className="quiz-score">
          {t('score', { n: right, total: questions.length })}{' '}
          <button type="button" className="btn ghost small" onClick={() => setPicked(() => questions.map(() => null))}>
            {t('tryAgain')}
          </button>
        </p>
      )}
    </section>
  );
}
