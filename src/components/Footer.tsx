import { useRef, useState } from 'react';
import { t, useLocale } from '../i18n';
import { downloadProgress, restoreProgress } from '../progress';
import { useRoute } from '../router';

export const REPO = 'https://github.com/Epinnn14/codepedia';

/** A prefilled GitHub issue for the page being read: no account data, only the page address. */
export function reportLink(hash: string, locale: string) {
  const page = hash || '#/';
  const title = `Problem on ${page}`;
  const body = [`Page: ${location.origin}${location.pathname}${page}`, `Site language: ${locale}`, '', 'What is wrong or unclear:', '', '', 'What I expected:', ''].join('\n');
  return `${REPO}/issues/new?${new URLSearchParams({ title, body, labels: 'feedback' })}`;
}

export default function Footer() {
  const locale = useLocale();
  useRoute(); // re-render on navigation so the report link names the current page
  const file = useRef<HTMLInputElement>(null);
  const [note, setNote] = useState('');
  const load = async (f: File | undefined) => {
    if (!f) return;
    try {
      const n = restoreProgress(await f.text());
      setNote(t('progressLoaded', { n }));
      setTimeout(() => location.reload(), 900);
    } catch (e) {
      setNote(t('progressBadFile', { why: (e as Error).message }));
    }
    if (file.current) file.current.value = '';
  };
  return (
    <footer className="site-foot">
      <div className="foot-row">
        <a href={reportLink(location.hash, locale)} target="_blank" rel="noopener">
          {t('reportProblem')}
        </a>
        <span className="foot-progress">
          <span className="muted">{t('yourProgress')}:</span>{' '}
          <button type="button" className="linklike" onClick={downloadProgress}>
            {t('saveProgress')}
          </button>{' '}
          ·{' '}
          <button type="button" className="linklike" onClick={() => file.current?.click()}>
            {t('loadProgress')}
          </button>
          <input ref={file} type="file" accept="application/json,.json" hidden onChange={(e) => void load(e.target.files?.[0])} />
        </span>
      </div>
      {note && (
        <p className="foot-note" role="status">
          {note}
        </p>
      )}
      <p className="foot-auto">{t('autoSaved')}</p>
      <p>
        {t('footer')}{' '}
        <a href="https://github.com/Epinnn14" target="_blank" rel="noopener">
          Epinnn14
        </a>
      </p>
    </footer>
  );
}
