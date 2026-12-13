import { useEffect, useMemo, useState } from 'react';
import LangDot from '../components/LangDot';
import Markdown, { inlineMd } from '../components/Markdown';
import { type Bug, levelOfTopic, levelUnlocked, lessonInfo, loadBug, loadExam, loadLesson, topicNumber } from '../content';
import Predict, { predictable } from '../components/Predict';
import { t, useLocale } from '../i18n';
import { LANG, type LangId } from '../langs';
import type { CodeSegment, Exam as ExamT } from '../lib/lesson';
import { questionKey, recordAnswer } from '../lib/review';
import { load, markPassed, save, usePassed } from '../store';
import { Locked, Task } from './Exam';

interface Saved {
  answers: (number | null)[];
  tasks: boolean[];
  bug?: boolean;
}

export const practiceKey = (lang: LangId, slug: string) => `${lang}/${slug}/practice`;

/**
 * Practice for one chapter: its questions (each explained as soon as it is answered) and its coding
 * tasks with tests and hints. Nothing is locked or scored; finishing everything marks the chapter
 * as practised. The level exam draws from the same pool, so this is the way to get ready for it.
 */
export default function Practice({ lang, slug }: { lang: LangId; slug: string }) {
  const locale = useLocale();
  const passedSet = usePassed();
  const id = practiceKey(lang, slug);
  const info = lessonInfo(lang, slug, locale);
  const [exam, setExam] = useState<ExamT | null | 'loading'>('loading');
  const [saved, setSaved] = useState<Saved>(() => load<Saved>(`practice:${lang}/${slug}`, { answers: [], tasks: [] }));
  useEffect(() => save(`practice:${lang}/${slug}`, saved), [lang, slug, saved]);
  const [bug, setBug] = useState<Bug | null>(null);
  const [examples, setExamples] = useState<CodeSegment[]>([]);
  useEffect(() => {
    let live = true;
    setExam('loading');
    void Promise.all([loadExam(lang, slug, locale), loadBug(lang, slug), loadLesson(lang, slug, locale)]).then(([e, b, l]) => {
      if (!live) return;
      setBug(b);
      setExamples(l ? predictable(l.segments) : []);
      setExam(e);
    });
    return () => void (live = false);
  }, [lang, slug, locale]);
  const title = info ? t('practiceTitle', { title: info.title }) : '';
  useEffect(() => {
    if (title) document.title = `${title} · ${LANG[lang].name} · codepedia`;
  }, [title, lang]);

  const ready = exam && exam !== 'loading' ? exam : null;
  const answers = useMemo(() => (ready ? ready.questions.map((_, i) => saved.answers[i] ?? null) : []), [ready, saved.answers]);
  const right = ready ? answers.filter((a, i) => a !== null && ready.questions[i].options[a]?.correct).length : 0;
  const tasksDone = ready ? ready.tasks.filter((_, i) => saved.tasks[i]).length : 0;
  const bugTask = ready && bug && ready.tasks[bug.task] ? ready.tasks[bug.task] : null;
  const complete = !!ready && right === ready.questions.length && tasksDone === ready.tasks.length && (!bugTask || !!saved.bug);
  useEffect(() => {
    if (complete) markPassed(id);
  }, [complete, id]);

  if (!levelUnlocked(passedSet, lang, levelOfTopic(slug))) return <Locked lang={lang} level={levelOfTopic(slug)} />;
  if (exam === 'loading') return <p className="loading">…</p>;
  if (!ready || !info) {
    return (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        <a href={`#/${lang}`}>{LANG[lang].name}</a>
      </div>
    );
  }
  const num = String(topicNumber(slug)).padStart(2, '0');
  return (
    <div className="lesson-wrap exam-wrap" style={{ '--accent': LANG[lang].color } as React.CSSProperties}>
      <article className="lesson exam practice" aria-labelledby="practice-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href={`#/${lang}`}>
            <LangDot lang={lang} />
            {LANG[lang].name}
          </a>
          <span aria-hidden="true">›</span>
          <a href={`#/${lang}/${slug}`}>
            {num} · {info.title}
          </a>
          <span aria-hidden="true">›</span>
          <span>{t('practice')}</span>
        </nav>
        <h1 id="practice-title">{title}</h1>
        <p className="lesson-sum">{t('practiceRules')}</p>
        <p className={`exam-status ${passedSet.has(id) || complete ? 'is-passed' : ''}`} role="status">
          <strong>{passedSet.has(id) || complete ? `✓ ${t('practised')}` : t('practiceProgress', { a: right, b: ready.questions.length, c: tasksDone, d: ready.tasks.length })}</strong>
        </p>

        <section className="exam-part" aria-labelledby="pq-h">
          <h2 id="pq-h">{t('questions')}</h2>
          <ol className="exam-questions">
            {ready.questions.map((q, qi) => {
              const p = answers[qi];
              const done = p !== null;
              return (
                <li key={qi}>
                  <fieldset>
                    <legend>
                      <span className="q-no">{qi + 1}.</span> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.prompt) }} />
                    </legend>
                    {q.options.map((o, oi) => {
                      const chosen = p === oi;
                      const state = !done ? '' : o.correct ? ' is-right' : chosen ? ' is-wrong' : ' is-dim';
                      return (
                        <label key={oi} className={`option${state}`}>
                          <input type="radio" name={`${id}-q${qi}`} checked={chosen} disabled={done} onChange={() => {
                            setSaved((s) => ({ ...s, answers: answers.map((a, i) => (i === qi ? oi : a)) }));
                            recordAnswer(questionKey(lang, slug, qi), !!o.correct);
                          }} />
                          <span dangerouslySetInnerHTML={{ __html: inlineMd(o.text) }} />
                        </label>
                      );
                    })}
                    {done && (
                      <p className={`explain ${q.options[p]?.correct ? 'ok' : 'no'}`}>
                        <strong>{q.options[p]?.correct ? t('correct') : t('notQuite')}</strong> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.explain) }} />
                      </p>
                    )}
                  </fieldset>
                </li>
              );
            })}
          </ol>
          {answers.some((a) => a !== null) && (
            <p className="exam-actions">
              <button type="button" className="btn ghost" onClick={() => setSaved((s) => ({ ...s, answers: [] }))}>
                {t('tryAgain')}
              </button>
            </p>
          )}
        </section>

        {examples.length > 0 && (
          <section className="exam-part" aria-labelledby="pp-h">
            <h2 id="pp-h">{t('predictTitle')}</h2>
            <p>{t('predictText')}</p>
            {examples.map((ex, i) => (
              <Predict key={`${locale}-${i}`} example={ex} n={i + 1} lang={lang} />
            ))}
          </section>
        )}

        <section className="exam-part" aria-labelledby="pc-h">
          <h2 id="pc-h">{t('examCoding')}</h2>
          <p>{t('examCodingText')}</p>
          {ready.tasks.map((task, i) => (
            <Task
              key={`${locale}-${i}`}
              lang={lang}
              task={task}
              n={i + 1}
              from={`${num} · ${info.title}`}
              storeKey={`practice:${lang}/${slug}:task${i}`}
              passed={!!saved.tasks[i]}
              onResult={(ok) => setSaved((s) => ({ ...s, tasks: ready.tasks.map((_, k) => (k === i ? ok : !!s.tasks[k])) }))}
            />
          ))}
        </section>
        {bugTask && bug && (
          <section className="exam-part" aria-labelledby="pb-h">
            <h2 id="pb-h">{t('fixBugTitle')}</h2>
            <p>{t('fixBugText')}</p>
            <Task
              key={`${locale}-bug`}
              lang={lang}
              task={{ ...bugTask, starter: bug.code, explain: `${t('bugLineHint', { n: bug.line })}\n\n${bugTask.explain}` }}
              n={ready.tasks.length + 1}
              from={`${num} · ${info.title}`}
              storeKey={`practice:${lang}/${slug}:bug`}
              passed={!!saved.bug}
              onResult={(ok) => setSaved((s) => ({ ...s, bug: ok }))}
            />
          </section>
        )}
        {ready.intro && <Markdown text={ready.intro} />}
        <p>
          <a href={`#/${lang}/${slug}`}>← {t('backToChapter')}</a>
        </p>
      </article>
    </div>
  );
}
