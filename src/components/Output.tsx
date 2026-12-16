import { duration, t, useLocale } from '../i18n';
import type { RunLang } from '../langs';
import { friendlyError } from '../lib/friendly-errors';
import { inlineMd } from './Markdown';
import type { RunResult } from '../runtimes';

interface Props {
  running: boolean;
  status: string;
  result: RunResult | null;
  /** shown before the first run (the lesson's expected output) */
  expected?: string;
  className?: string;
  /** to explain common error messages in plain words */
  lang?: RunLang;
}

/** What a program printed: output, errors, and how the run ended. */
export default function Output({ running, status, result, expected, className, lang }: Props) {
  const locale = useLocale();
  if (running) {
    return (
      <div className={`output is-running ${className ?? ''}`} role="status" aria-live="polite">
        <span className="spinner" aria-hidden="true" />
        {status || t('running')}
      </div>
    );
  }
  if (!result) {
    if (expected === undefined) return <div className={`output is-empty ${className ?? ''}`} />;
    return (
      <div className={`output is-expected ${className ?? ''}`}>
        <pre className="out-text">{expected || t('noOutput')}</pre>
      </div>
    );
  }
  const { stdout, stderr, compileError, stopped, ok, ms, images } = result;
  return (
    <div className={`output ${ok ? 'is-ok' : 'is-error'} ${className ?? ''}`} role="status" aria-live="polite">
      {compileError ? (
        <>
          <p className="out-label">{t('compileError')}</p>
          <pre className="out-text out-err">{compileError}</pre>
        </>
      ) : (
        <>
          {stdout || (!stderr && !images?.length) ? <pre className="out-text">{stdout || (stopped ? '' : t('noOutput'))}</pre> : null}
          {stderr ? <pre className="out-text out-err">{stderr}</pre> : null}
        </>
      )}
      {images?.map((src, i) => (
        <img key={i} className="out-figure" src={src} alt={t('figureN', { n: i + 1 })} />
      ))}
      {lang && !ok && <ErrorNote lang={lang} text={compileError || stderr} locale={locale} />}
      <p className="out-foot">
        {stopped === 'timeout' ? t('timeout') : stopped === 'user' ? t('stoppedByYou') : ok ? t('finished', { ms: duration(ms) }) : t('failed', { ms: duration(ms) })}
      </p>
    </div>
  );
}

/** "What this usually means": a plain-language note under a common error message. */
export function ErrorNote({ lang, text, locale }: { lang: RunLang; text: string; locale: 'en' | 'id' }) {
  const note = friendlyError(lang, text, locale);
  if (!note) return null;
  return (
    <p className="out-hint">
      <strong>{t('errorMeans')}</strong> <span dangerouslySetInnerHTML={{ __html: inlineMd(note) }} />
    </p>
  );
}
