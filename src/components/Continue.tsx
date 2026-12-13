import { LEVELS, levelKey, lessonCount, lessonInfo, miniKey, TOPICS } from '../content';
import { t, useLocale } from '../i18n';
import { dueQuestions, useMissed } from '../lib/review';
import { LANG, LANGS, type LangId } from '../langs';
import { load, usePassed, useRead } from '../store';

export interface LastVisit {
  lang: LangId;
  slug: string;
}

/**
 * Where the learner left off: the last chapter opened, how far each started language has come, and
 * how many earlier questions are waiting in the warm-up. Shown on Home only once there is progress.
 */
export default function Continue() {
  const locale = useLocale();
  const read = useRead();
  const passed = usePassed();
  const missed = useMissed();
  const last = load<LastVisit | null>('last', null);
  const started = LANGS.filter((l) => TOPICS.some((x) => read.has(`${l.id}/${x.slug}`)) || passed.has(levelKey(l.id, 'beginner')) || (last && last.lang === l.id));
  if (!started.length) return null;
  const lastInfo = last && LANG[last.lang] ? lessonInfo(last.lang, last.slug, locale) : null;
  return (
    <section className="continue" aria-labelledby="continue-h">
      <h2 id="continue-h">{t('continueTitle')}</h2>
      {last && lastInfo && (
        <p className="continue-main">
          <a className="btn" href={`#/${last.lang}/${last.slug}`}>
            {t('continueAt', { lang: LANG[last.lang].name, title: lastInfo.title })}
          </a>
        </p>
      )}
      <ul className="continue-list">
        {started.map((l) => {
          const done = TOPICS.filter((x) => read.has(`${l.id}/${x.slug}`)).length;
          const levels = LEVELS.filter((lv) => passed.has(levelKey(l.id, lv))).length;
          const minis = LEVELS.filter((lv) => passed.has(miniKey(l.id, lv))).length;
          const due = dueQuestions(missed, l.id).length;
          return (
            <li key={l.id} style={{ '--accent': l.color } as React.CSSProperties}>
              <a href={`#/${l.id}`}>
                <strong>{l.name}</strong>
              </a>
              <span className="bar" aria-hidden="true">
                <span style={{ width: `${(done / Math.max(1, lessonCount(l.id))) * 100}%` }} />
              </span>
              <span className="muted small">
                {t('continueStats', { n: done, total: lessonCount(l.id), levels, minis })}
                {due > 0 && <> · {t('continueDue', { n: due })}</>}
                {levels === LEVELS.length && (
                  <>
                    {' · '}
                    <a href={`#/${l.id}/certificate`}>{t('certificate')}</a>
                  </>
                )}
              </span>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
