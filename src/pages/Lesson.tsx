import { useEffect, useState } from 'react';
import LessonBody from '../components/LessonBody';
import LangDot from '../components/LangDot';
import { examInfo, lessonInfo, loadLesson, TOPICS, topicNumber } from '../content';
import { t, useLocale } from '../i18n';
import { LANG, LANGS, type LangId } from '../langs';
import type { Lesson as L } from '../lib/lesson';
import { toggleRead, usePassed, useRead } from '../store';

export default function Lesson({ lang, slug }: { lang: LangId; slug: string }) {
  const locale = useLocale();
  const [lesson, setLesson] = useState<L | null | 'loading'>('loading');
  const read = useRead();
  const passedSet = usePassed();
  const ex = examInfo(lang, slug, locale);
  const id = `${lang}/${slug}`;
  const info = lessonInfo(lang, slug, locale);
  useEffect(() => {
    let live = true;
    setLesson('loading');
    void loadLesson(lang, slug, locale).then((l) => live && setLesson(l));
    return () => void (live = false);
  }, [lang, slug, locale]);
  useEffect(() => {
    if (lesson !== 'loading' && lesson) document.title = `${lesson.meta.title} · ${LANG[lang].name} · codepedia`;
  }, [lesson, lang]);

  if (lesson === 'loading') return <p className="loading">…</p>;
  if (!lesson || !info) {
    return (
      <div className="panel soon">
        <h1>{t('noLessonInLang', { lang: LANG[lang].name })}</h1>
        <p>
          <a href={`#/${lang}`}>{LANG[lang].name}</a>
        </p>
      </div>
    );
  }
  const num = topicNumber(slug);
  const prev = TOPICS.slice(0, num - 1).reverse().find((x) => lessonInfo(lang, x.slug, locale));
  const next = TOPICS.slice(num).find((x) => lessonInfo(lang, x.slug, locale));
  const isRead = read.has(id);
  return (
    <div className="lesson-wrap" style={{ '--accent': LANG[lang].color } as React.CSSProperties}>
      <article className="lesson" aria-labelledby="lesson-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href={`#/${lang}`}>
            <LangDot lang={lang} />
            {LANG[lang].name}
          </a>
          <span aria-hidden="true">›</span>
          <span>
            {String(num).padStart(2, '0')} · {t(lesson.meta.level)}
          </span>
        </nav>
        <h1 id="lesson-title">{lesson.meta.title}</h1>
        <p className="lesson-sum">{lesson.meta.summary}</p>
        <p className="lesson-meta">
          {lesson.meta.minutes} {t('minutes')} · {info.runnable} {t('examples')}
        </p>
        <LessonBody segments={lesson.segments} lang={lang} id={id.replace('/', '-')} />
        <p className="read-row">
          <button type="button" className={`btn ${isRead ? '' : 'ghost'}`} aria-pressed={isRead} onClick={() => toggleRead(id)}>
            {isRead ? `✓ ${t('done')}` : t('markDone')}
          </button>
        </p>
        {ex && (
          <section className={`exam-card ${passedSet.has(id) ? 'is-passed' : ''}`} aria-labelledby="exam-card-h">
            <h2 id="exam-card-h">{t('exam')}</h2>
            <p>{t('examCard', { q: ex.questions, k: ex.tasks })}</p>
            <p className="exam-card-row">
              <a className={`btn ${passedSet.has(id) ? 'ghost' : ''}`} href={`#/${lang}/${slug}/exam`}>
                {passedSet.has(id) ? t('retakeExam') : t('takeExam')}
              </a>
              {passedSet.has(id) && <strong className="tick">✓ {t('examPassed')}</strong>}
            </p>
          </section>
        )}
        <nav className="pager" aria-label={`${t('previous')} / ${t('next')}`}>
          {prev ? (
            <a href={`#/${lang}/${prev.slug}`} className="prev">
              <span>{t('previous')}</span>
              {lessonInfo(lang, prev.slug, locale)!.title}
            </a>
          ) : (
            <span />
          )}
          {next && (
            <a href={`#/${lang}/${next.slug}`} className="next">
              <span>{t('next')}</span>
              {lessonInfo(lang, next.slug, locale)!.title}
            </a>
          )}
        </nav>
      </article>
      <aside className="lesson-side">
        {info.headings.length > 1 && (
          <nav aria-labelledby="toc-h" className="toc">
            <h2 id="toc-h">{t('onThisPage')}</h2>
            <ol>
              {info.headings.map((h) => (
                <li key={h.id}>
                  <a
                    href={`#/${lang}/${slug}`}
                    onClick={(e) => {
                      e.preventDefault();
                      document.getElementById(h.id)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
                    }}
                  >
                    {h.text}
                  </a>
                </li>
              ))}
            </ol>
          </nav>
        )}
        <nav aria-labelledby="other-h" className="other-langs">
          <h2 id="other-h">{t('sameTopic')}</h2>
          <ul>
            {LANGS.filter((l) => l.id !== lang).map((l) =>
              lessonInfo(l.id, slug, locale) ? (
                <li key={l.id}>
                  <a href={`#/${l.id}/${slug}`}>
                    <LangDot lang={l.id} />
                    {l.name}
                  </a>
                </li>
              ) : (
                <li key={l.id} className="is-missing">
                  <LangDot lang={l.id} />
                  {l.name} <span className="muted">· {t('notWrittenYet')}</span>
                </li>
              ),
            )}
          </ul>
        </nav>
      </aside>
    </div>
  );
}
