import { lessonInfo, projectOf, TOPICS } from '../content';
import { t, useLocale } from '../i18n';
import { LANG, type LangId } from '../langs';
import { usePassed, useRead } from '../store';

export default function LangPage({ lang }: { lang: LangId }) {
  const locale = useLocale();
  const l = LANG[lang];
  const read = useRead();
  const passed = usePassed();
  const available = TOPICS.filter((x) => lessonInfo(lang, x.slug, locale));
  const done = available.filter((x) => read.has(`${lang}/${x.slug}`)).length;
  return (
    <div className="lang-page" style={{ '--accent': l.color } as React.CSSProperties}>
      <header className="vol-head">
        <p className="eyebrow-line">
          {t('runsWith')} {l.engine} · {l.online ? t('onlineOnly') : l.download ? t('firstDownload', { mb: l.download }) : t('inBrowser')}
        </p>
        <h1>{l.name}</h1>
        <p className="vol-links">
          <a className="btn" href={`#/ide?lang=${lang}`}>
            {t('tryInIde', { lang: l.name })}
          </a>
          {available.length > 0 && (
            <a className="btn ghost" href={`#/reference?langs=${lang}`}>
              {t('reference')}
            </a>
          )}
          {projectOf(lang) && (
            <a className="btn ghost" href={`#/project/${lang}`}>
              {t('project')}
            </a>
          )}
        </p>
        {available.length > 0 && (
          <p className="progress">
            <span className="bar" aria-hidden="true">
              <span style={{ width: `${(done / available.length) * 100}%` }} />
            </span>
            {t('progress', { n: done, total: available.length })}
          </p>
        )}
      </header>
      {!available.length && (
        <div className="panel soon">
          <h2>{t('comingSoon')}</h2>
          <p>{t('comingSoonText', { lang: l.name })}</p>
          <a className="btn" href={`#/ide?lang=${lang}`}>
            {t('openIde')}
          </a>
        </div>
      )}
      <div className="levels toc-levels">
        {(['beginner', 'intermediate', 'advanced'] as const).map((lv) => (
          <section key={lv} className="level-col" aria-labelledby={`lv-${lv}`}>
            <h2 id={`lv-${lv}`}>{t(lv)}</h2>
            <ol className="topic-list">
              {TOPICS.map((x, i) => ({ x, i }))
                .filter(({ x }) => x.level === lv)
                .map(({ x, i }) => {
                  const info = lessonInfo(lang, x.slug, locale);
                  const isRead = read.has(`${lang}/${x.slug}`);
                  return (
                    <li key={x.slug} className={info ? '' : 'is-missing'}>
                      <span className="num">{String(i + 1).padStart(2, '0')}</span>
                      {info ? (
                        <a href={`#/${lang}/${x.slug}`}>
                          <span className="tl-title">{info.title}</span>
                          <span className="tl-sum">{info.summary}</span>
                          <span className="tl-meta">
                            {info.minutes} {t('minutes')} · {info.runnable} {t('examples')}
                            {isRead && <span className="tick"> · {t('done')}</span>}
                            {passed.has(`${lang}/${x.slug}`) && <span className="tick"> · ✓ {t('examPassedShort')}</span>}
                          </span>
                        </a>
                      ) : (
                        <span className="tl-title">{x.title[locale]}</span>
                      )}
                    </li>
                  );
                })}
            </ol>
          </section>
        ))}
      </div>
    </div>
  );
}
