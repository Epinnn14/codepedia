import { useEffect, useMemo, useRef, useState } from 'react';
import Editor from '../components/Editor';
import LangDot from '../components/LangDot';
import Markdown, { inlineMd } from '../components/Markdown';
import { lessonInfo, loadExam, topicNumber } from '../content';
import { highlight } from '../highlight';
import { t, useLocale } from '../i18n';
import { LANG, type LangId } from '../langs';
import { type Exam as ExamT, type ExamTask, normalizeOutput } from '../lib/lesson';
import { runtime, type RunResult } from '../runtimes';
import { load, markPassed, save, usePassed } from '../store';

interface TestResult {
  pass: boolean;
  result: RunResult;
}
interface Saved {
  answers: (number | null)[];
  checked: boolean;
  tasks: boolean[];
}

/**
 * A chapter exam: theory questions checked together, then coding tasks run against tests in the
 * browser. 100% (every question, every task) marks the chapter as passed. Every question and every
 * task shows its explanation after it has been checked, whether the answer was right or not.
 */
export default function Exam({ lang, slug }: { lang: LangId; slug: string }) {
  const locale = useLocale();
  const [exam, setExam] = useState<ExamT | null | 'loading'>('loading');
  const id = `${lang}/${slug}`;
  const info = lessonInfo(lang, slug, locale);
  const passedSet = usePassed();
  const [saved, setSaved] = useState<Saved>(() => load<Saved>(`exam:${id}`, { answers: [], checked: false, tasks: [] }));
  useEffect(() => save(`exam:${id}`, saved), [id, saved]);

  useEffect(() => {
    let live = true;
    setExam('loading');
    void loadExam(lang, slug, locale).then((e) => live && setExam(e));
    return () => void (live = false);
  }, [lang, slug, locale]);
  useEffect(() => {
    if (exam !== 'loading' && exam) document.title = `${exam.title} · ${LANG[lang].name} · codepedia`;
  }, [exam, lang]);

  const ready = exam && exam !== 'loading' ? exam : null;
  const total = ready ? ready.questions.length : 0;
  const answers = useMemo(() => Array.from({ length: total }, (_, i) => saved.answers[i] ?? null), [saved.answers, total]);
  const theoryRight = ready && saved.checked ? answers.filter((a, i) => a !== null && ready.questions[i]?.options[a]?.correct).length : 0;
  const tasksPassed = ready ? ready.tasks.filter((_, i) => saved.tasks[i]).length : 0;
  const score = ready ? Math.round((100 * (theoryRight + tasksPassed)) / (ready.questions.length + ready.tasks.length)) : 0;
  useEffect(() => {
    if (ready && score === 100) markPassed(id);
  }, [ready, score, id]);

  if (exam === 'loading') return <p className="loading">…</p>;
  if (!exam || !info) {
    return (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        <a href={`#/${lang}`}>{LANG[lang].name}</a>
      </div>
    );
  }

  const passed = passedSet.has(id);

  const pick = (qi: number, oi: number) => setSaved((s) => ({ ...s, answers: answers.map((a, i) => (i === qi ? oi : a)) }));
  const answered = answers.filter((a) => a !== null).length;

  return (
    <div className="lesson-wrap exam-wrap" style={{ '--accent': LANG[lang].color } as React.CSSProperties}>
      <article className="lesson exam" aria-labelledby="exam-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href={`#/${lang}`}>
            <LangDot lang={lang} />
            {LANG[lang].name}
          </a>
          <span aria-hidden="true">›</span>
          <a href={`#/${lang}/${slug}`}>
            {String(topicNumber(slug)).padStart(2, '0')} · {info.title}
          </a>
          <span aria-hidden="true">›</span>
          <span>{t('exam')}</span>
        </nav>
        <h1 id="exam-title">{t('examTitle', { title: info.title })}</h1>
        <p className="lesson-sum">{t('examRules')}</p>
        {exam.intro && <Markdown text={exam.intro} />}
        <ExamStatus passed={passed || score === 100} score={score} a={theoryRight} b={exam.questions.length} c={tasksPassed} d={exam.tasks.length} />

        <section className="exam-part" aria-labelledby="theory-h">
          <h2 id="theory-h">{t('examTheory')}</h2>
          <ol className="exam-questions">
            {exam.questions.map((q, qi) => {
              const p = answers[qi];
              return (
                <li key={qi}>
                  <fieldset>
                    <legend>
                      <span className="q-no">{qi + 1}.</span> <span dangerouslySetInnerHTML={{ __html: inlineMd(q.prompt) }} />
                    </legend>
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
                        <span dangerouslySetInnerHTML={{ __html: inlineMd(q.explain) }} />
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
                <strong>{t('score', { n: theoryRight, total: exam.questions.length })}</strong>
                <button type="button" className="btn ghost" onClick={() => setSaved((s) => ({ ...s, checked: false, answers: [] }))}>
                  {t('answerAgain')}
                </button>
              </>
            ) : (
              <>
                <button type="button" className="btn" disabled={answered < exam.questions.length} onClick={() => setSaved((s) => ({ ...s, checked: true }))}>
                  {t('checkAnswers')}
                </button>
                <span className="muted">{t('answerAllFirst', { n: answered, total: exam.questions.length })}</span>
              </>
            )}
          </p>
        </section>

        <section className="exam-part" aria-labelledby="coding-h">
          <h2 id="coding-h">{t('examCoding')}</h2>
          <p>{t('examCodingText')}</p>
          {exam.tasks.map((task, i) => (
            <Task
              key={`${locale}-${i}`}
              lang={lang}
              task={task}
              n={i + 1}
              storeKey={`exam:${id}:task${i}`}
              passed={!!saved.tasks[i]}
              onResult={(ok) => setSaved((s) => ({ ...s, tasks: exam.tasks.map((_, k) => (k === i ? ok : !!s.tasks[k])) }))}
            />
          ))}
        </section>

        <ExamStatus passed={passed || score === 100} score={score} a={theoryRight} b={exam.questions.length} c={tasksPassed} d={exam.tasks.length} />
        <p>
          <a href={`#/${lang}/${slug}`}>← {t('backToLesson')}</a>
        </p>
      </article>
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

function Task({ lang, task, n, storeKey, passed, onResult }: { lang: LangId; task: ExamTask; n: number; storeKey: string; passed: boolean; onResult: (ok: boolean) => void }) {
  const [code, setCode] = useState(() => load<string>(storeKey, task.starter));
  useEffect(() => save(storeKey, code), [storeKey, code]);
  const [running, setRunning] = useState<string | null>(null);
  const [results, setResults] = useState<TestResult[] | null>(null);
  const [showSolution, setShowSolution] = useState(false);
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
    onResult(out.length === task.tests.length && out.every((x) => x.pass));
  };
  const stop = () => {
    stopped.current = true;
    runtime(lang).stop();
  };

  const passCount = results?.filter((r) => r.pass).length ?? 0;
  const compileError = results?.find((r) => r.result.compileError)?.result.compileError;
  const checkedOnce = results !== null || passed;
  return (
    <section className={`task ${passed ? 'is-passed' : ''}`} aria-labelledby={`${storeKey}-h`}>
      <h3 id={`${storeKey}-h`}>
        <span className="task-no">{t('taskN', { n })}</span> {task.title} {passed && <span className="tick">✓</span>}
      </h3>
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

      {checkedOnce && (
        <div className="task-explain">
          <h4>{t('explanation')}</h4>
          <Markdown text={task.explain} />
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
        </div>
      )}
    </section>
  );
}
