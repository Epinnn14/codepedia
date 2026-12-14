import { useId, useState } from 'react';
import { highlight } from '../highlight';
import { useLanguages } from '../editor-langs';
import { t } from '../i18n';
import { splitCrash } from '../lib/crash';
import { type CodeSegment, normalizeOutput } from '../lib/lesson';
import type { LangId } from '../langs';
import { useLocale } from '../i18n';
import { friendlyError } from '../lib/friendly-errors';
import { inlineMd } from './Markdown';

/**
 * Predict, then check: read a short program from the chapter, write what it will print, and compare
 * with what it really prints. Guessing first is what turns reading code into understanding it;
 * the lines that differ are marked so the surprise is easy to find.
 */
export default function Predict({ example, n, lang }: { example: CodeSegment; n: number; lang: string }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  const locale = useLocale();
  const id = useId();
  const [guess, setGuess] = useState('');
  const [shown, setShown] = useState(false);
  const full = normalizeOutput(example.output ?? '');
  // a program that stops with an error: the answer is only what it printed before, the error is explained below
  const crash = splitCrash(lang, full);
  const want = crash ? normalizeOutput(crash.printed) : full;
  const right = normalizeOutput(guess) === want;
  const mine = normalizeOutput(guess).split('\n');
  return (
    <section className={`predict ${shown ? (right ? 'is-right' : 'is-wrong') : ''}`} aria-labelledby={`${id}-h`}>
      <h3 id={`${id}-h`}>
        <span className="task-no">{t('programN', { n })}</span> {example.title ?? ''}
      </h3>
      <pre className="code-static" data-lang={lang}>
        <code dangerouslySetInnerHTML={{ __html: highlight(example.code.replace(/\n$/, ''), lang) }} />
      </pre>
      <label className="predict-label" htmlFor={`${id}-in`}>
        {t('yourPrediction')}
      </label>
      <textarea
        id={`${id}-in`}
        className="predict-input"
        rows={Math.min(8, Math.max(2, want.split('\n').length + 1))}
        spellCheck={false}
        value={guess}
        readOnly={shown}
        onChange={(e) => setGuess(e.target.value)}
      />
      <p className="exam-actions">
        {shown ? (
          <button
            type="button"
            className="btn ghost"
            onClick={() => {
              setShown(false);
              setGuess('');
            }}
          >
            {t('tryAgain')}
          </button>
        ) : (
          <button type="button" className="btn" onClick={() => setShown(true)}>
            {guess.trim() || (crash && !want) ? t('checkPrediction') : t('showOutput')}
          </button>
        )}
      </p>
      {shown && (
        <div className="predict-result" role="status">
          <p>
            <strong>{right ? t('predictRight') : guess.trim() ? t('predictWrong') : t('predictShown')}</strong>
          </p>
          {crash && <p className="predict-sub">{t('predictAppears')}</p>}
          {want || crash ? (
            <pre className="out-text">
              {want &&
                want.split('\n').map((line, i) => (
                  <span key={i} className={guess.trim() && mine[i] !== line ? 'diff-line' : undefined}>
                    {line}
                    {'\n'}
                  </span>
                ))}
              {crash && <span className="out-err">{crash.message}</span>}
            </pre>
          ) : (
            <p className="muted">{t('predictNothing')}</p>
          )}
          {crash && (
            <div className="predict-why">
              <h4>{t('predictExplain')}</h4>
              <p>
                <strong>{t('predictWhatWrong')}</strong>{' '}
                <span dangerouslySetInnerHTML={{ __html: inlineMd(friendlyError(lang as LangId, crash.error, locale) ?? t('predictGenericWrong')) }} />
              </p>
              <p>
                <strong>{t('predictWhyStops')}</strong>{' '}
                {crash.line ? t('predictStopsLine', { line: crash.line }) : t('predictStops')}{' '}
                {want ? t('predictSoAnswer') : t('predictSoNothing')}
              </p>
              <details>
                <summary>{t('predictFullError')}</summary>
                <pre className="out-text out-err">{crash.error}</pre>
              </details>
            </div>
          )}
        </div>
      )}
    </section>
  );
}

/** Up to two short examples of a lesson that print something and read no input. */
export function predictable(segments: { kind: string }[]): CodeSegment[] {
  const ok = (segments.filter((s) => s.kind === 'code') as CodeSegment[]).filter((s) => {
    const out = normalizeOutput(s.output ?? '');
    return s.run && !s.stdin && out && out.split('\n').length <= 8 && s.code.trim().split('\n').length <= 22;
  });
  return ok.length <= 2 ? ok : [ok[0], ok[ok.length - 1]];
}
