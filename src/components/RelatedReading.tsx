import related from '../../content/related.json';
import { lessonInfo, levelOfTopic, levelUnlocked } from '../content';
import { t, useLocale } from '../i18n';
import type { LangId } from '../langs';
import { doneDate, usePassed, useRead } from '../store';
import { DoneSeal } from './DoneStamp';

const RELATED = related as Record<string, string[]>;

/**
 * Supporting reading: chapters that help with this one. A chapter of a level that is still locked
 * opens in reading mode, so it can be read without opening its level, its practice or its exam.
 */
export default function RelatedReading({ lang, slug }: { lang: LangId; slug: string }) {
  const locale = useLocale();
  const passed = usePassed();
  const read = useRead();
  const items = (RELATED[slug] ?? []).filter((s) => lessonInfo(lang, s, locale));
  if (!items.length) return null;
  return (
    <section className="related" aria-labelledby="related-h">
      <h2 id="related-h">{t('relatedTitle')}</h2>
      <p className="muted small">{t('relatedText')}</p>
      <ul className="related-list">
        {items.map((s) => {
          const info = lessonInfo(lang, s, locale)!;
          const level = levelOfTopic(s);
          const open = levelUnlocked(passed, lang, level);
          return (
            <li key={s}>
              <a href={open ? `#/${lang}/${s}` : `#/${lang}/${s}?read=1`} className="related-card">
                <span className="related-meta">
                  {t(level)}
                  {!open && <span className="related-badge">{t('readOnly')}</span>}
                  {read.has(`${lang}/${s}`) && <DoneSeal day={doneDate(`${lang}/${s}`)} />}
                </span>
                <span className="related-title">{info.title}</span>
                <span className="related-sum">{info.summary}</span>
              </a>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
