import { CODING_COUNT, LEVELS, topicsOf, levelKey, levelUnlocked, lessonInfo, miniInfo, miniKey, projectOf, THEORY_COUNT, TOPICS } from '../content';
import { t, useLocale } from '../i18n';
import { LANG, type LangId } from '../langs';
import { usePassed, useRead } from '../store';
import MlAtlasCard from '../components/MlAtlasCard';

export default function LangPage({ lang }: { lang: LangId }) {
  const locale = useLocale();
  const l = LANG[lang];
  const read = useRead();
  const passed = usePassed();
  const available = TOPICS.filter((x) => lessonInfo(lang, x.slug, locale));
  const done = available.filter((x) => read.has(`${lang}/${x.slug}`)).length;
  // Python only: NumPy, pandas and matplotlib after the three levels, then the way on to ml-atlas
  const dataTopics = topicsOf('data').filter((x) => lessonInfo(lang, x.slug, locale));
  const dataOpen = levelUnlocked(passed, lang, 'data');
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
            <a className="btn ghost" href={`#/reference/${lang}`}>
              {t('reference')}
            </a>
          )}
          {projectOf(lang) && (
            <a className="btn ghost" href={`#/project/${lang}`}>
              {t('project')}
            </a>
          )}
        </p>
        {LEVELS.every((lv) => passed.has(levelKey(lang, lv))) && (
          <p className="cert-card">
            <strong>✓ {t('certCard')}</strong>{' '}
            <a className="btn small" href={`#/${lang}/certificate`}>
              {t('certificate')}
            </a>
          </p>
        )}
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
        {LEVELS.map((lv, li) => {
          const open = levelUnlocked(passed, lang, lv);
          const levelPassed = passed.has(levelKey(lang, lv));
          return (
          <section key={lv} className={`level-col ${open ? '' : 'is-locked'}`} aria-labelledby={`lv-${lv}`}>
            <h2 id={`lv-${lv}`}>
              {!open && <span aria-hidden="true">🔒 </span>}
              {t(lv)}
              {levelPassed && <span className="tick"> ✓</span>}
            </h2>
            {!open && <p className="muted small">{t('levelLockedShort', { before: t(LEVELS[li - 1]) })}</p>}
            <ol className="topic-list">
              {TOPICS.map((x, i) => ({ x, i }))
                .filter(({ x }) => x.level === lv)
                .map(({ x, i }) => {
                  const info = lessonInfo(lang, x.slug, locale);
                  const isRead = read.has(`${lang}/${x.slug}`);
                  return (
                    <li key={x.slug} className={info ? '' : 'is-missing'}>
                      <span className="num">{String(i + 1).padStart(2, '0')}</span>
                      {info && open ? (
                        <a href={`#/${lang}/${x.slug}`}>
                          <span className="tl-title">{info.title}</span>
                          <span className="tl-sum">{info.summary}</span>
                          <span className="tl-meta">
                            {info.minutes} {t('minutes')} · {info.runnable} {t('examples')}
                            {isRead && <span className="tick"> · {t('done')}</span>}
                            {passed.has(`${lang}/${x.slug}/practice`) && <span className="tick"> · ✓ {t('practised')}</span>}
                          </span>
                        </a>
                      ) : (
                        <span className="tl-title">{info?.title ?? x.title[locale]}</span>
                      )}
                    </li>
                  );
                })}
            </ol>
            {miniInfo(lang, lv, locale) && (
              <div className={`level-exam level-mini ${passed.has(miniKey(lang, lv)) ? 'is-passed' : ''}`}>
                <p>
                  <strong>{t('miniProject')}</strong>
                  <span className="muted small"> · {miniInfo(lang, lv, locale)!.title.replace(/^[^:]*:\s*/, '')}</span>
                </p>
                {open ? (
                  <a className="btn small ghost" href={`#/${lang}/mini/${lv}`}>
                    {passed.has(miniKey(lang, lv)) ? `✓ ${t('miniDone')}` : t('startMini')}
                  </a>
                ) : (
                  <span className="muted small">🔒 {t('locked')}</span>
                )}
              </div>
            )}
            {available.length > 0 && (
              <div className={`level-exam ${levelPassed ? 'is-passed' : ''}`}>
                <p>
                  <strong>{t('levelExamTitle', { level: t(lv) })}</strong>
                  <span className="muted small"> · {t('levelExamCard', { q: THEORY_COUNT, k: CODING_COUNT })}</span>
                </p>
                {open ? (
                  <a className={`btn small ${levelPassed ? 'ghost' : ''}`} href={`#/${lang}/level/${lv}`}>
                    {levelPassed ? `✓ ${t('examPassed')}` : t('takeLevelExam', { level: t(lv) })}
                  </a>
                ) : (
                  <span className="muted small">🔒 {t('locked')}</span>
                )}
              </div>
            )}
          </section>
          );
        })}
      </div>
      {dataTopics.length > 0 && (
        <section className={`data-track ${dataOpen ? '' : 'is-locked'}`} aria-labelledby="lv-data">
          <h2 id="lv-data">
            {!dataOpen && <span aria-hidden="true">🔒 </span>}
            {t('data')}
          </h2>
          <p className="muted">{t('dataTrackText')}</p>
          <ol className="topic-list data-list">
            {dataTopics.map((x) => {
              const info = lessonInfo(lang, x.slug, locale)!;
              const i = TOPICS.indexOf(x);
              return (
                <li key={x.slug}>
                  <span className="num">{String(i + 1).padStart(2, '0')}</span>
                  {dataOpen ? (
                    <a href={`#/${lang}/${x.slug}`}>
                      <span className="tl-title">{info.title}</span>
                      <span className="tl-sum">{info.summary}</span>
                      <span className="tl-meta">
                        {info.minutes} {t('minutes')} · {info.runnable} {t('examples')}
                        {read.has(`${lang}/${x.slug}`) && <span className="tick"> · {t('done')}</span>}
                        {passed.has(`${lang}/${x.slug}/practice`) && <span className="tick"> · ✓ {t('practised')}</span>}
                      </span>
                    </a>
                  ) : (
                    <span className="tl-title">{info.title}</span>
                  )}
                </li>
              );
            })}
          </ol>
        </section>
      )}
      {dataTopics.length > 0 && <MlAtlasCard />}
    </div>
  );
}
