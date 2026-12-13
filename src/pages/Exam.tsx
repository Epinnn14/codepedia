import { useEffect, useMemo, useRef, useState } from 'react';
import Editor from '../components/Editor';
import LangDot from '../components/LangDot';
import Markdown, { inlineMd } from '../components/Markdown';
import { ErrorNote } from '../components/Output';
import { CODING_COUNT, type Level, LEVELS, type Section, sectionBefore, levelKey, levelUnlocked, lessonInfo, loadLevelPool, THEORY_COUNT, topicNumber, topicsOf } from '../content';
import { highlight } from '../highlight';
import { useLanguages } from '../editor-langs';
import { t, useLocale } from '../i18n';
import { LANG, type LangId } from '../langs';
import { type Exam as ExamT, type ExamTask, normalizeOutput, type QuizQuestion } from '../lib/lesson';
import { runtime, type RunResult } from '../runtimes';
import { questionKey, recordAnswer } from '../lib/review';
import { load, markPassed, save, usePassed } from '../store';


interface TestResult {
  pass: boolean;
  result: RunResult;
}
/** questions and tasks are kept as [chapter slug, index], so switching EN/ID keeps the same exam */
interface Saved {
  qs: [string, number][];
  ts: [string, number][];
  answers: (number | null)[];
  checked: boolean;
  tasks: boolean[];
}
type Pool = { slug: string; exam: ExamT }[];

const shuffle = <T,>(xs: T[]): T[] => {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};
const drawQuestions = (pool: Pool): [string, number][] =>
  shuffle(pool.flatMap((c) => c.exam.questions.map((_, i) => [c.slug, i] as [string, number]))).slice(0, THEORY_COUNT);
/** coding tasks come from different chapters, so one exam covers more of the level */
const drawTasks = (pool: Pool): [string, number][] =>
  shuffle(pool.filter((c) => c.exam.tasks.length))
    .slice(0, CODING_COUNT)
    .map((c) => [c.slug, Math.floor(Math.random() * c.exam.tasks.length)] as [string, number])
    .sort((a, b) => topicNumber(a[0]) - topicNumber(b[0]));
const valid = (pool: Pool, picks: [string, number][], kind: 'questions' | 'tasks') =>
  picks.length > 0 && picks.every(([slug, i]) => pool.find((c) => c.slug === slug)?.exam[kind][i]);

/**
 * A level exam (Beginner, Intermediate, Advanced): ten theory questions drawn at random from the
 * level's chapters, checked together, then three coding tasks run against tests in the browser.
 * 100% passes the level and opens the next one. Every question and every task shows its
 * explanation once it has been checked, whether the answer was right or not.
 */
export default function Exam({ lang, level }: { lang: LangId; level: Level }) {
  const locale = useLocale();
  const [pool, setPool] = useState<Pool | 'loading'>('loading');
  const id = levelKey(lang, level);
  const passedSet = usePassed();
  const [saved, setSaved] = useState<Saved>(() => load<Saved>(`exam:${id}`, { qs: [], ts: [], answers: [], checked: false, tasks: [] }));
  useEffect(() => save(`exam:${id}`, saved), [id, saved]);

  useEffect(() => {
    let live = true;
    setPool('loading');
    void loadLevelPool(lang, level, locale).then((p) => live && setPool(p));
    return () => void (live = false);
  }, [lang, level, locale]);
  // the first visit (or content that changed since) draws a fresh exam
  useEffect(() => {
    if (pool === 'loading' || !pool.length) return;
    setSaved((s) => {
      const qsOk = valid(pool, s.qs, 'questions');
      const tsOk = valid(pool, s.ts, 'tasks');
      if (qsOk && tsOk) return s;
      return {
        qs: qsOk ? s.qs : drawQuestions(pool),
        ts: tsOk ? s.ts : drawTasks(pool),
        answers: qsOk ? s.answers : [],
        checked: qsOk ? s.checked : false,
        tasks: tsOk ? s.tasks : [],
      };
    });
  }, [pool]);
  const title = t('levelExamTitle', { level: t(level) });
  useEffect(() => {
    document.title = `${title} · ${LANG[lang].name} · codepedia`;
  }, [title, lang]);

  const ready = pool !== 'loading' && pool.length > 0 && valid(pool, saved.qs, 'questions') && valid(pool, saved.ts, 'tasks') ? pool : null;
  const chapter = (slug: string) => ready!.find((c) => c.slug === slug)!.exam;
  const questions: { slug: string; q: QuizQuestion }[] = ready ? saved.qs.map(([slug, i]) => ({ slug, q: chapter(slug).questions[i] })) : [];
  const tasks: { slug: string; i: number; task: ExamTask }[] = ready ? saved.ts.map(([slug, i]) => ({ slug, i, task: chapter(slug).tasks[i] })) : [];
  const answers = useMemo(() => Array.from({ length: questions.length }, (_, i) => saved.answers[i] ?? null), [saved.answers, questions.length]);
  const theoryRight = saved.checked ? answers.filter((a, i) => a !== null && questions[i]?.q.options[a]?.correct).length : 0;
  const tasksPassed = tasks.filter((_, i) => saved.tasks[i]).length;
  const score = ready ? Math.round((100 * (theoryRight + tasksPassed)) / (questions.length + tasks.length)) : 0;
  useEffect(() => {
    if (ready && score === 100) markPassed(id);
  }, [ready, score, id]);

  const back = (
    <a href={`#/${lang}`}>
      <LangDot lang={lang} />
      {LANG[lang].name}
    </a>
  );
  if (!levelUnlocked(passedSet, lang, level)) return <Locked lang={lang} level={level} />;
  if (pool === 'loading' || (pool.length && !ready)) return <p className="loading">…</p>;
  if (!ready) {
    return (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        {back}
      </div>
    );
  }

  const passed = passedSet.has(id);
  const next = LEVELS[LEVELS.indexOf(level) + 1];
  const pick = (qi: number, oi: number) => setSaved((s) => ({ ...s, answers: answers.map((a, i) => (i === qi ? oi : a)) }));
  const answered = answers.filter((a) => a !== null).length;
  const chapterName = (slug: string) => `${String(topicNumber(slug)).padStart(2, '0')} · ${lessonInfo(lang, slug, locale)?.title ?? slug}`;

  return (
    <div className="lesson-wrap exam-wrap" style={{ '--accent': LANG[lang].color } as React.CSSProperties}>
      <article className="lesson exam" aria-labelledby="exam-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          {back}
          <span aria-hidden="true">›</span>
          <span>{title}</span>
        </nav>
        <h1 id="exam-title">{title}</h1>
        <p className="lesson-sum">{t('levelExamRules', { q: THEORY_COUNT, k: CODING_COUNT, n: topicsOf(level).length })}</p>
        <ExamStatus passed={passed || score === 100} score={score} a={theoryRight} b={questions.length} c={tasksPassed} d={tasks.length} />
        {(passed || score === 100) && next && (
          <p className="exam-next">
            <a className="btn" href={`#/${lang}/${topicsOf(next)[0].slug}`}>
              {t('levelOpened', { level: t(next) })} →
            </a>
          </p>
        )}

        <section className="exam-part" aria-labelledby="theory-h">
          <h2 id="theory-h">{t('examTheory')}</h2>
          <ol className="exam-questions">
            {questions.map(({ slug, q }, qi) => {
              const p = answers[qi];
              return (
                <li key={`${slug}-${qi}`}>
                  <fieldset>
                    <legend>
                      <span className="q-no">{qi + 1}.</span> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.prompt) }} />
                    </legend>
                    <p className="q-from muted small">{chapterName(slug)}</p>
                    {q.options.map((o, oi) => {
                      const chosen = p === oi;
                      const state = !saved.checked ? (chosen ? ' is-chosen' : '') : o.correct ? ' is-right' : chosen ? ' is-wrong' : ' is-dim';
                      return (
                        <label key={oi} className={`option${state}`}>
                          <input type="radio" name={`${id}-q${qi}`} checked={chosen} disabled={saved.checked} onChange={() => pick(qi, oi)} />
                          <span dangerouslySetInnerHTML={{ __html: inlineMd(o.text) }} />
                        </label>
                      );
                    })}
                    {saved.checked && (
                      <p className={`explain ${p !== null && q.options[p]?.correct ? 'ok' : 'no'}`}>
                        <strong>{p !== null && q.options[p]?.correct ? t('correct') : t('notQuite')}</strong>{' '}
                        <span dangerouslySetInnerHTML={{ __html: inlineMd(q.explain) }} />{' '}
                        <a href={`#/${lang}/${slug}`}>{t('readChapter')}</a>
                      </p>
                    )}
                  </fieldset>
                </li>
              );
            })}
          </ol>
          <p className="exam-actions">
            {saved.checked ? (
              <>
                <strong>{t('score', { n: theoryRight, total: questions.length })}</strong>
                {theoryRight < questions.length && (
                  <button type="button" className="btn ghost" onClick={() => setSaved((s) => ({ ...s, checked: false, answers: [], qs: drawQuestions(ready) }))}>
                    {t('newQuestions')}
                  </button>
                )}
              </>
            ) : (
              <>
                <button type="button" className="btn" disabled={answered < questions.length} onClick={() => {
                    saved.qs.forEach(([slug, k], i) => recordAnswer(questionKey(lang, slug, k), !!questions[i]?.q.options[answers[i] ?? -1]?.correct));
                    setSaved((s) => ({ ...s, checked: true }));
                  }}>
                  {t('checkAnswers')}
                </button>
                <span className="muted">{t('answerAllFirst', { n: answered, total: questions.length })}</span>
              </>
            )}
          </p>
        </section>

        <section className="exam-part" aria-labelledby="coding-h">
          <h2 id="coding-h">{t('examCoding')}</h2>
          <p>{t('examCodingText')}</p>
          {tasks.map(({ slug, i: ti, task }, i) => (
            <Task
              key={`${locale}-${slug}-${ti}`}
              lang={lang}
              task={task}
              n={i + 1}
              from={chapterName(slug)}
              storeKey={`exam:${id}:${slug}:${ti}`}
              passed={!!saved.tasks[i]}
              onResult={(ok) => setSaved((s) => ({ ...s, tasks: tasks.map((_, k) => (k === i ? ok : !!s.tasks[k])) }))}
            />
          ))}
        </section>

        <ExamStatus passed={passed || score === 100} score={score} a={theoryRight} b={questions.length} c={tasksPassed} d={tasks.length} />
        {level === 'advanced' && passedSet.has(levelKey(lang, 'advanced')) && (
          <p className="cert-card">
            <strong>✓ {t('certCard')}</strong>{' '}
            <a className="btn small" href={`#/${lang}/certificate`}>
              {t('certificate')}
            </a>
          </p>
        )}
        <p>
          <a href={`#/${lang}`}>← {t('backToLang', { lang: LANG[lang].name })}</a>
        </p>
      </article>
    </div>
  );
}

/** Shown in place of a lesson or exam whose level is still closed. */
export function Locked({ lang, level }: { lang: LangId; level: Section }) {
  const before = sectionBefore(level) ?? 'beginner';
  return (
    <div className="panel soon locked" style={{ '--accent': LANG[lang].color } as React.CSSProperties}>
      <h1>
        <span aria-hidden="true">🔒 </span>
        {t('levelLocked', { level: t(level) })}
      </h1>
      <p>{t('levelLockedText', { before: t(before), level: t(level) })}</p>
      <p className="exam-card-row">
        <a className="btn" href={`#/${lang}/level/${before}`}>
          {t('takeLevelExam', { level: t(before) })}
        </a>
        <a className="btn ghost" href={`#/${lang}`}>
          {LANG[lang].name}
        </a>
      </p>
    </div>
  );
}

function ExamStatus({ passed, score, a, b, c, d }: { passed: boolean; score: number; a: number; b: number; c: number; d: number }) {
  return (
    <p className={`exam-status ${passed ? 'is-passed' : ''}`} role="status">
      <strong>{passed ? `✓ ${t('examPassed')}` : t('examNotYet', { score })}</strong>
      <span>{t('examScore', { a, b, c, d })}</span>
    </p>
  );
}

export function Task({ lang, task, n, from, storeKey, passed, onResult }: { lang: LangId; task: ExamTask; n: number; from: string; storeKey: string; passed: boolean; onResult: (ok: boolean) => void }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  const locale = useLocale();
  const [code, setCode] = useState(() => load<string>(storeKey, task.starter));
  useEffect(() => save(storeKey, code), [storeKey, code]);
  const [running, setRunning] = useState<string | null>(null);
  const [results, setResults] = useState<TestResult[] | null>(null);
  const [showSolution, setShowSolution] = useState(false);
  // hints are the explanation's paragraphs (theory, then practice), handed out one at a time
  const hintParts = useMemo(() => task.explain.trim().split(/\n\s*\n/), [task.explain]);
  const [hints, setHints] = useState(0);
  const stopped = useRef(false);
  const alive = useRef(true);
  useEffect(() => {
    alive.current = true; // StrictMode mounts twice in development
    return () => void (alive.current = false);
  }, []);

  const runTests = async () => {
    if (running) return;
    stopped.current = false;
    const out: TestResult[] = [];
    setResults(null);
    for (const [k, test] of task.tests.entries()) {
      if (!alive.current || stopped.current) break;
      setRunning(t('runningTest', { n: k + 1, total: task.tests.length }));
      const r = await runtime(lang).run(code, test.input, (s) => alive.current && setRunning(s || t('runningTest', { n: k + 1, total: task.tests.length })), { echoInput: false });
      out.push({ pass: r.ok && normalizeOutput(r.stdout) === normalizeOutput(test.output), result: r });
      if (r.compileError || r.stopped === 'user') break;
    }
    if (!alive.current) return;
    setRunning(null);
    setResults(out);
    const ok = out.length === task.tests.length && out.every((x) => x.pass);
    if (!ok) setHints((h) => Math.max(h, 1)); // a wrong answer always gets the first part of the explanation
    onResult(ok);
  };
  const stop = () => {
    stopped.current = true;
    runtime(lang).stop();
  };

  const passCount = results?.filter((r) => r.pass).length ?? 0;
  const compileError = results?.find((r) => r.result.compileError)?.result.compileError;
  return (
    <section className={`task ${passed ? 'is-passed' : ''}`} aria-labelledby={`${storeKey}-h`}>
      <h3 id={`${storeKey}-h`}>
        <span className="task-no">{t('taskN', { n })}</span> {task.title} {passed && <span className="tick">✓</span>}
      </h3>
      <p className="q-from muted small">{from}</p>
      <Markdown text={task.statement} />
      <Editor value={code} lang={lang} onChange={setCode} onRun={runTests} label={`${t('taskN', { n })}: ${task.title}`} lineNumbers />
      <p className="exam-actions">
        {running ? (
          <button type="button" className="btn stop" onClick={stop}>
            {t('stop')}
          </button>
        ) : (
          <button type="button" className="btn run" onClick={runTests}>
            {t('runTests')}
          </button>
        )}
        <button
          type="button"
          className="btn ghost"
          disabled={!!running || code === task.starter}
          onClick={() => {
            setCode(task.starter);
            setResults(null);
          }}
        >
          {t('startOver')}
        </button>
        {running && (
          <span className="muted" role="status">
            <span className="spinner" aria-hidden="true" /> {running}
          </span>
        )}
      </p>

      {results && (
        <div className={`test-results ${passCount === task.tests.length ? 'is-ok' : 'is-error'}`} role="status">
          <p className="tr-sum">
            <strong>{t('testsPass', { n: passCount, total: task.tests.length })}</strong>
          </p>
          {compileError ? (
            <>
              <p>{t('compileFailed')}</p>
              <pre className="out-text out-err">{compileError}</pre>
              <ErrorNote lang={lang} text={compileError} locale={locale} />
            </>
          ) : (
            <ol className="tests">
              {results.map((r, k) => (
                <li key={k} className={r.pass ? 'pass' : 'fail'}>
                  <details open={!r.pass}>
                    <summary>
                      {r.pass ? '✓' : '✗'} {t('testN', { n: k + 1 })}
                    </summary>
                    <div className="test-io">
                      <div>
                        <span>{t('input')}</span>
                        <pre>{task.tests[k].input || t('nothing')}</pre>
                      </div>
                      <div>
                        <span>{t('expected')}</span>
                        <pre>{task.tests[k].output || t('nothing')}</pre>
                      </div>
                      <div>
                        <span>{t('yourOutput')}</span>
                        <pre>{r.result.stopped ? (r.result.stopped === 'timeout' ? t('timeout') : t('stoppedByYou')) : r.result.stdout || t('nothing')}</pre>
                      </div>
                      {r.result.stderr && (
                        <div className="wide">
                          <span>{t('errors')}</span>
                          <pre className="out-err">{r.result.stderr}</pre>
                          <ErrorNote lang={lang} text={r.result.stderr} locale={locale} />
                        </div>
                      )}
                    </div>
                  </details>
                </li>
              ))}
            </ol>
          )}
        </div>
      )}

      {!passed && hints === 0 && !running && (
        <p className="hint-row">
          <button type="button" className="btn ghost small" onClick={() => setHints(1)}>
            {t('needHint')}
          </button>
        </p>
      )}
      {(passed || hints > 0) && (
        <div className="task-explain">
          <h4>{passed ? t('explanation') : t('hints')}</h4>
          {passed ? (
            <Markdown text={task.explain} />
          ) : (
            hintParts.slice(0, hints).map((h, k) => (
              <div key={k} className="hint">
                <span className="hint-no">{t('hintN', { n: k + 1, total: hintParts.length })}</span>
                <Markdown text={h} />
              </div>
            ))
          )}
          {!passed && hints < hintParts.length && (
            <button type="button" className="btn ghost small" onClick={() => setHints(hints + 1)}>
              {t('nextHint', { n: hints + 1, total: hintParts.length })}
            </button>
          )}
          {(passed || hints >= hintParts.length) && (
            <>
              {' '}
              <button type="button" className="btn ghost small" aria-expanded={showSolution} onClick={() => setShowSolution(!showSolution)}>
                {showSolution ? t('hideSolution') : t('showSolution')}
              </button>
              {showSolution && (
                <>
                  <p className="muted">{t('solutionNote')}</p>
                  <pre className="code-static">
                    <code dangerouslySetInnerHTML={{ __html: highlight(task.solution.replace(/\n$/, ''), lang) }} />
                  </pre>
                </>
              )}
            </>
          )}
        </div>
      )}
    </section>
  );
}
