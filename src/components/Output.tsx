import { duration, t } from '../i18n';
import type { RunResult } from '../runtimes';

interface Props {
  running: boolean;
  status: string;
  result: RunResult | null;
  /** shown before the first run (the lesson's expected output) */
  expected?: string;
  className?: string;
}

/** What a program printed: output, errors, and how the run ended. */
export default function Output({ running, status, result, expected, className }: Props) {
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
  const { stdout, stderr, compileError, stopped, ok, ms } = result;
  return (
    <div className={`output ${ok ? 'is-ok' : 'is-error'} ${className ?? ''}`} role="status" aria-live="polite">
      {compileError ? (
        <>
          <p className="out-label">{t('compileError')}</p>
          <pre className="out-text out-err">{compileError}</pre>
        </>
      ) : (
        <>
          {stdout || !stderr ? <pre className="out-text">{stdout || (stopped ? '' : t('noOutput'))}</pre> : null}
          {stderr ? <pre className="out-text out-err">{stderr}</pre> : null}
        </>
      )}
      <p className="out-foot">
        {stopped === 'timeout' ? t('timeout') : stopped === 'user' ? t('stoppedByYou') : ok ? t('finished', { ms: duration(ms) }) : t('failed', { ms: duration(ms) })}
      </p>
    </div>
  );
}
