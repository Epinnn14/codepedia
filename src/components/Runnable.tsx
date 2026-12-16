import { useState } from 'react';
import { t } from '../i18n';
import type { RunLang } from '../langs';
import { ideLink } from '../share';
import { useRun } from '../useRun';
import Editor from './Editor';
import Output from './Output';
import Stepper from './Stepper';

interface Props {
  lang: RunLang;
  code: string;
  stdin: string;
  expected?: string;
  title?: string;
  index: number;
  /** called when the learner runs or steps through the example */
  onRun?: () => void;
}

/** A lesson example: edit it, run it, or take it to the IDE. */
export default function Runnable({ lang, code: source, stdin: stdinOriginal, expected, title, index, onRun }: Props) {
  const original = source.replace(/\n$/, '');
  const [code, setCode] = useState(original);
  const [stdin, setStdin] = useState(stdinOriginal);
  const { running, status, result, run, stop, clear } = useRun(lang);
  const changed = code !== original || stdin !== stdinOriginal;
  const [stepping, setStepping] = useState(false);
  const go = () => {
    if (running) return;
    setStepping(false);
    onRun?.();
    run(code, stdin);
  };
  const step = () => {
    if (running) return;
    setStepping(true);
    onRun?.();
    run(code, stdin, { trace: true });
  };
  const edit = (c: string) => {
    setCode(c);
    if (stepping) {
      setStepping(false);
      clear();
    }
  };
  const id = `ex-${index}`;
  return (
    <figure className="example" aria-labelledby={`${id}-title`}>
      <figcaption className="ex-head">
        <span id={`${id}-title`} className="ex-title">
          {title ?? `${t('example')} ${index}`}
        </span>
        <span className="ex-actions">
          {changed && (
            <button
              type="button"
              className="btn ghost small"
              title={t('resetCode')}
              onClick={() => {
                setCode(original);
                setStdin(stdinOriginal);
                setStepping(false);
                clear();
              }}
            >
              {t('reset')}
            </button>
          )}
          {lang !== 'sql' && (
            <a className="btn ghost small" href={ideLink(lang, code, stdin)}>
              {t('openInIde')}
            </a>
          )}
          {running ? (
            <button type="button" className="btn small stop" onClick={stop}>
              {t('stop')}
            </button>
          ) : (
            <>
              {lang === 'python' && (
                <button type="button" className="btn ghost small" onClick={step} title={t('stepThroughTitle')}>
                  {t('stepThrough')}
                </button>
              )}
              <button type="button" className="btn small run" onClick={go} title={t('runShortcut')}>
                {t('run')}
              </button>
            </>
          )}
        </span>
      </figcaption>
      <Editor value={code} lang={lang} onChange={edit} onRun={go} label={`${title ?? 'Example'}: ${t('editHint')}`} lineNumbers={code.split('\n').length > 4} />
      {stdinOriginal !== '' && (
        <label className="ex-stdin">
          <span>{t('input')}</span>
          <textarea value={stdin} rows={Math.min(4, stdin.split('\n').length)} onChange={(e) => setStdin(e.target.value)} spellCheck={false} />
        </label>
      )}
      {stepping && result?.trace ? (
        <Stepper code={code} trace={result.trace} onClose={() => { setStepping(false); clear(); }} />
      ) : (
        <Output running={running} status={stepping && running ? status || t('stepRecording') : status} result={stepping ? (result?.trace ? null : result) : result} expected={stepping ? undefined : expected} className="ex-out" lang={lang} />
      )}
    </figure>
  );
}
