import { useEffect, useState } from 'react';
import { LEVELS, levelKey, lessonCount } from '../content';
import { t, useLocale } from '../i18n';
import { today } from '../lib/review';
import { LANG, type LangId } from '../langs';
import { load, save, usePassed } from '../store';

/**
 * A page to print or save as PDF once all three level exams of a language are passed. It is made
 * on the learner's own device and says what was done; it is not an official qualification, and the
 * page says so.
 */
export default function Certificate({ lang }: { lang: LangId }) {
  const locale = useLocale();
  const passed = usePassed();
  const l = LANG[lang];
  const done = LEVELS.every((lv) => passed.has(levelKey(lang, lv)));
  const [name, setName] = useState(() => load<string>('certName', ''));
  useEffect(() => save('certName', name), [name]);
  // the date is fixed the first time the certificate is shown
  const [date] = useState(() => {
    const key = `cert:${lang}`;
    const d = load<string | null>(key, null) ?? today();
    if (done) save(key, d);
    return d;
  });
  useEffect(() => {
    document.title = `${t('certificate')} · ${l.name} · codepedia`;
  }, [l.name, locale]);

  if (!done) {
    return (
      <div className="panel soon" style={{ '--accent': l.color } as React.CSSProperties}>
        <h1>{t('certNotYet', { lang: l.name })}</h1>
        <p>{t('certNotYetText')}</p>
        <ul>
          {LEVELS.map((lv) => (
            <li key={lv}>
              {passed.has(levelKey(lang, lv)) ? '✓ ' : '○ '}
              {t('levelExamTitle', { level: t(lv) })}
            </li>
          ))}
        </ul>
        <a className="btn" href={`#/${lang}`}>
          {l.name}
        </a>
      </div>
    );
  }
  const shown = new Date(`${date}T12:00:00`).toLocaleDateString(locale === 'id' ? 'id-ID' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
  return (
    <div className="cert-wrap" style={{ '--accent': l.color } as React.CSSProperties}>
      <div className="cert-tools no-print">
        <label htmlFor="cert-name">{t('certYourName')}</label>
        <input id="cert-name" type="text" value={name} maxLength={60} autoComplete="name" onChange={(e) => setName(e.target.value)} />
        <button type="button" className="btn" onClick={() => window.print()}>
          {t('certPrint')}
        </button>
        <p className="muted small">{t('certNote')}</p>
      </div>
      <article className="cert" aria-labelledby="cert-h">
        <p className="cert-brand">
          code<span>pedia</span>
        </p>
        <h1 id="cert-h">{t('certHeading')}</h1>
        <p className="cert-name">{name.trim() || t('certNoName')}</p>
        <p className="cert-text">{t('certText', { lang: l.name, n: lessonCount(lang) })}</p>
        <ul className="cert-levels">
          {LEVELS.map((lv) => (
            <li key={lv}>✓ {t('levelExamTitle', { level: t(lv) })}</li>
          ))}
        </ul>
        <p className="cert-date">{shown}</p>
        <p className="cert-foot">{t('certFoot')}</p>
      </article>
    </div>
  );
}
