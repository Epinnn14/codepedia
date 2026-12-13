import { useState } from 'react';
import { t } from '../i18n';
import type { LangId } from '../langs';
import { ideLink } from '../share';
import { useRun } from '../useRun';
import Editor from './Editor';
import Output from './Output';

interface Props {
  lang: LangId;
  code: string;
  stdin: string;
  expected?: string;
  title?: string;
  index: number;
}

/** A lesson example: edit it, run it, or take it to the IDE. */
export default function Runnable({ lang, code: source, stdin: stdinOriginal, expected, title, index }: Props) {
  const original = source.replace(/\n$/, '');
  const [code, setCode] = useState(original);
  const [stdin, setStdin] = useState(stdinOriginal);
  const { running, status, result, run, stop, clear } = useRun(lang);
  const changed = code !== original || stdin !== stdinOriginal;
  const go = () => (running ? undefined : run(code, stdin));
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
                clear();
              }}
            >
              {t('reset')}
            </button>
          )}
          <a className="btn ghost small" href={ideLink(lang, code, stdin)}>
            {t('openInIde')}
          </a>
          {running ? (
            <button type="button" className="btn small stop" onClick={stop}>
              {t('stop')}
            </button>
          ) : (
            <button type="button" className="btn small run" onClick={go} title={t('runShortcut')}>
              {t('run')}
            </button>
          )}
        </span>
      </figcaption>
      <Editor value={code} lang={lang} onChange={setCode} onRun={go} label={`${title ?? 'Example'}: ${t('editHint')}`} lineNumbers={code.split('\n').length > 4} />
      {stdinOriginal !== '' && (
        <label className="ex-stdin">
          <span>{t('input')}</span>
          <textarea value={stdin} rows={Math.min(4, stdin.split('\n').length)} onChange={(e) => setStdin(e.target.value)} spellCheck={false} />
        </label>
      )}
      <Output running={running} status={status} result={result} expected={expected} className="ex-out" lang={lang} />
    </figure>
  );
}
