import { useEffect, useState } from 'react';
import LessonBody from '../components/LessonBody';
import { GIT, gitKey, gitUnlocked, loadGitLesson } from '../content';
import { t, useLocale } from '../i18n';
import type { Lesson as L } from '../lib/lesson';
import { doneDate, toggleRead, usePassed, useRead } from '../store';
import ChapterProgress from '../components/ChapterProgress';
import { DoneSeal, DoneStamp } from '../components/DoneStamp';
import { quizSize } from './Lesson';

const ACCENT = '#c2410c';

/** Git, GitHub and CI/CD: the chapter list (#/git) or one chapter (#/git/<slug>). Opens after any Intermediate exam. */
export default function Git({ slug }: { slug?: string }) {
  const passed = usePassed();
  useEffect(() => {
    document.title = `${t('gitTitle')} · codepedia`;
  }, []);
  if (!gitUnlocked(passed)) return <GitLocked />;
  return slug ? <Chapter key={slug} slug={slug} /> : <Index />;
}

function GitLocked() {
  return (
    <div className="panel soon locked" style={{ '--accent': ACCENT } as React.CSSProperties}>
      <h1>
        <span aria-hidden="true">🔒 </span>
        {t('gitTitle')}
      </h1>
      <p>{t('gitLockedText')}</p>
      <p className="exam-card-row">
        <a className="btn" href="#/">
          {t('languages')}
        </a>
      </p>
    </div>
  );
}

function Index() {
  const locale = useLocale();
  const read = useRead();
  const done = GIT.filter((g) => read.has(gitKey(g.slug))).length;
  return (
    <div className="lang-page git-page" style={{ '--accent': ACCENT } as React.CSSProperties}>
      <header className="vol-head">
        <p className="eyebrow-line">{t('gitEyebrow')}</p>
        <h1>{t('gitTitle')}</h1>
        <p className="hero-text">{t('gitIntro')}</p>
        <div className="progress" aria-label={t('gitProgress', { n: done, total: GIT.length })}>
          <span className="bar" aria-hidden="true">
            <span style={{ width: `${(done / Math.max(1, GIT.length)) * 100}%` }} />
          </span>
          {t('gitProgress', { n: done, total: GIT.length })}
        </div>
      </header>
      <ol className="topic-list data-list git-list">
        {GIT.map((g) => (
          <li key={g.slug}>
            <span className="num">{String(g.n).padStart(2, '0')}</span>
            <a href={`#/git/${g.slug}`} className={read.has(gitKey(g.slug)) ? 'is-done' : undefined}>
              <span className="tl-title">
                {g[locale].title}
                {read.has(gitKey(g.slug)) && <DoneSeal day={doneDate(gitKey(g.slug))} />}
              </span>
              <span className="tl-sum">{g[locale].summary}</span>
              <span className="tl-meta">
                {g[locale].minutes} {t('minutes')} · {g.n <= 5 ? 'Git & GitHub' : 'CI/CD'}
                {read.has(gitKey(g.slug)) && <span className="tick"> · {t('done')}</span>}
              </span>
            </a>
          </li>
        ))}
      </ol>
      <p className="muted small">{t('gitSaved')}</p>
    </div>
  );
}

function Chapter({ slug }: { slug: string }) {
  const locale = useLocale();
  const read = useRead();
  const [lesson, setLesson] = useState<L | null | 'loading'>('loading');
  const [wasRead] = useState(() => read.has(gitKey(slug)));
  const i = GIT.findIndex((g) => g.slug === slug);
  const ch = GIT[i];
  useEffect(() => {
    let live = true;
    setLesson('loading');
    void loadGitLesson(slug, locale).then((l) => live && setLesson(l));
    return () => void (live = false);
  }, [slug, locale]);
  useEffect(() => {
    if (lesson !== 'loading' && lesson) document.title = `${lesson.meta.title} · ${t('gitTitle')} · codepedia`;
  }, [lesson]);
  if (lesson === 'loading') return <p className="loading">…</p>;
  if (!ch || !lesson) {
    return (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        <a href="#/git">{t('gitTitle')}</a>
      </div>
    );
  }
  const prev = GIT[i - 1];
  const next = GIT[i + 1];
  const key = gitKey(slug);
  const isRead = read.has(key);
  const info = ch[locale];
  return (
    <div className="lesson-wrap" style={{ '--accent': ACCENT } as React.CSSProperties}>
      <article className="lesson" aria-labelledby="lesson-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href="#/git">{t('gitTitle')}</a>
          <span aria-hidden="true">›</span>
          <span>
            {String(ch.n).padStart(2, '0')} · {ch.n <= 5 ? 'Git & GitHub' : 'CI/CD'}
          </span>
        </nav>
        <div className="title-row">
          <h1 id="lesson-title">{lesson.meta.title}</h1>
          {isRead && <DoneStamp day={doneDate(key)} fresh={!wasRead} />}
        </div>
        <p className="lesson-sum">{lesson.meta.summary}</p>
        <p className="lesson-meta">
          {lesson.meta.minutes} {t('minutes')}
        </p>
        <ChapterProgress id={key} headings={info.headings.map((h) => h.id)} questions={quizSize(lesson)} examples={0} />
        <LessonBody segments={lesson.segments} lang="python" id={`git-${slug}`} track={key} />
        <p className="read-row">
          <button type="button" className={`btn ${isRead ? '' : 'ghost'}`} aria-pressed={isRead} onClick={() => toggleRead(key)}>
            {isRead ? `✓ ${t('done')}` : t('markDone')}
          </button>
        </p>
        {!next && <p className="git-end">{t('gitEnd')}</p>}
        <nav className="pager" aria-label={`${t('previous')} / ${t('next')}`}>
          {prev ? (
            <a href={`#/git/${prev.slug}`} className="prev">
              <span>{t('previous')}</span>
              {prev[locale].title}
            </a>
          ) : (
            <span />
          )}
          {next && (
            <a href={`#/git/${next.slug}`} className="next">
              <span>{t('next')}</span>
              {next[locale].title}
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
                    href={`#/git/${slug}`}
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
        <nav aria-labelledby="git-ch-h" className="other-langs">
          <h2 id="git-ch-h">{t('gitTitle')}</h2>
          <ul>
            {GIT.map((g) => (
              <li key={g.slug}>
                {g.slug === slug ? (
                  <strong aria-current="page">{g[locale].title}</strong>
                ) : (
                  <a href={`#/git/${g.slug}`}>
                    {g[locale].title}
                    {read.has(gitKey(g.slug)) && <DoneSeal day={doneDate(gitKey(g.slug))} />}
                  </a>
                )}
              </li>
            ))}
          </ul>
        </nav>
      </aside>
    </div>
  );
}
