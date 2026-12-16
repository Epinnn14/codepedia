import { useEffect, useState } from 'react';
import ChapterProgress from '../components/ChapterProgress';
import { DoneSeal, DoneStamp } from '../components/DoneStamp';
import LessonBody from '../components/LessonBody';
import { groupOf, loadTrackLesson, trackChapters, trackKey, trackMeta, TRACKS_META, tracksUnlocked, type TrackMeta } from '../content';
import { t, useLocale } from '../i18n';
import type { Lesson as L } from '../lib/lesson';
import { doneDate, toggleRead, usePassed, useRead } from '../store';
import { quizSize } from './Lesson';

/**
 * The CS tracks: the list of tracks (#/tracks), one track's chapters (#/sql) or one chapter
 * (#/sql/joins). They open after the Intermediate exam in any language.
 */
export default function Track({ track, slug }: { track?: string; slug?: string }) {
  const passed = usePassed();
  const meta = track ? trackMeta(track) : undefined;
  const locale = useLocale();
  useEffect(() => {
    document.title = `${meta ? meta.title[locale] : t('tracksTitle')} · codepedia`;
  }, [meta, locale]);
  if (!tracksUnlocked(passed)) return <Locked title={meta ? meta.title[locale] : t('tracksTitle')} />;
  if (!meta) return <Hub />;
  return slug ? <Chapter key={slug} meta={meta} slug={slug} /> : <Index meta={meta} />;
}

function Locked({ title }: { title: string }) {
  return (
    <div className="panel soon locked">
      <h1>
        <span aria-hidden="true">🔒 </span>
        {title}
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

function Hub() {
  const locale = useLocale();
  const read = useRead();
  return (
    <div className="lang-page tracks-hub">
      <header className="vol-head">
        <p className="eyebrow-line">{t('tracksEyebrow')}</p>
        <h1>{t('tracksTitle')}</h1>
        <p className="hero-text">{t('tracksIntro')}</p>
      </header>
      <ul className="track-cards">
        {TRACKS_META.map((m) => {
          const chapters = trackChapters(m.id);
          const done = chapters.filter((c) => read.has(trackKey(m.id, c.slug))).length;
          return (
            <li key={m.id} style={{ '--accent': m.color } as React.CSSProperties}>
              <a href={`#/${m.id}`} className="track-card">
                <span className="track-name">{m.title[locale]}</span>
                <span className="track-sum">{m.summary[locale]}</span>
                <span className="track-meta">
                  {t('chaptersN', { n: chapters.length })} · {t('gitProgress', { n: done, total: chapters.length })}
                  {done === chapters.length && chapters.length > 0 && <DoneSeal />}
                </span>
                <span className="chp-bar" aria-hidden="true">
                  <span style={{ width: `${(done / Math.max(1, chapters.length)) * 100}%` }} />
                </span>
              </a>
            </li>
          );
        })}
      </ul>
      <p className="muted small">
        {t('tracksOssu')}{' '}
        <a href="https://github.com/ossu/computer-science" target="_blank" rel="noopener">
          OSSU Computer Science
        </a>
      </p>
    </div>
  );
}

function Index({ meta }: { meta: TrackMeta }) {
  const locale = useLocale();
  const read = useRead();
  const chapters = trackChapters(meta.id);
  const done = chapters.filter((g) => read.has(trackKey(meta.id, g.slug))).length;
  return (
    <div className="lang-page git-page" style={{ '--accent': meta.color } as React.CSSProperties}>
      <header className="vol-head">
        <p className="eyebrow-line">
          <a href="#/tracks">{t('tracksTitle')}</a> · {t('tracksEyebrowOne', { n: chapters.length })}
        </p>
        <h1>{meta.title[locale]}</h1>
        <p className="hero-text">{meta.summary[locale]}</p>
        <div className="progress" aria-label={t('gitProgress', { n: done, total: chapters.length })}>
          <span className="bar" aria-hidden="true">
            <span style={{ width: `${(done / Math.max(1, chapters.length)) * 100}%` }} />
          </span>
          {t('gitProgress', { n: done, total: chapters.length })}
        </div>
      </header>
      <ol className="topic-list data-list git-list">
        {chapters.map((g) => {
          const key = trackKey(meta.id, g.slug);
          return (
            <li key={g.slug}>
              <span className="num">{String(g.n).padStart(2, '0')}</span>
              <a href={`#/${meta.id}/${g.slug}`} className={read.has(key) ? 'is-done' : undefined}>
                <span className="tl-title">
                  {g[locale].title}
                  {read.has(key) && <DoneSeal day={doneDate(key)} />}
                </span>
                <span className="tl-sum">{g[locale].summary}</span>
                <span className="tl-meta">
                  {g[locale].minutes} {t('minutes')} · {groupOf(meta, g.n)}
                  {g[locale].runnable > 0 && ` · ${g[locale].runnable} ${t('examples')}`}
                </span>
              </a>
            </li>
          );
        })}
      </ol>
      <Further meta={meta} />
      <p className="muted small">{t('gitSaved')}</p>
    </div>
  );
}

function Further({ meta }: { meta: TrackMeta }) {
  if (!meta.further.length) return null;
  return (
    <section className="further" aria-labelledby="further-h">
      <h2 id="further-h">{t('furtherTitle')}</h2>
      <ul>
        {meta.further.map((f) => (
          <li key={f.url}>
            <a href={f.url} target="_blank" rel="noopener">
              {f.title}
            </a>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Chapter({ meta, slug }: { meta: TrackMeta; slug: string }) {
  const locale = useLocale();
  const read = useRead();
  const key = trackKey(meta.id, slug);
  const [lesson, setLesson] = useState<L | null | 'loading'>('loading');
  const [wasRead] = useState(() => read.has(key));
  const chapters = trackChapters(meta.id);
  const i = chapters.findIndex((g) => g.slug === slug);
  const ch = chapters[i];
  useEffect(() => {
    let live = true;
    setLesson('loading');
    void loadTrackLesson(meta.id, slug, locale).then((l) => live && setLesson(l));
    return () => void (live = false);
  }, [meta.id, slug, locale]);
  useEffect(() => {
    if (lesson !== 'loading' && lesson) document.title = `${lesson.meta.title} · ${meta.title[locale]} · codepedia`;
  }, [lesson, meta, locale]);
  if (lesson === 'loading') return <p className="loading">…</p>;
  if (!ch || !lesson) {
    return (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        <a href={`#/${meta.id}`}>{meta.title[locale]}</a>
      </div>
    );
  }
  const prev = chapters[i - 1];
  const next = chapters[i + 1];
  const isRead = read.has(key);
  const info = ch[locale];
  return (
    <div className="lesson-wrap" style={{ '--accent': meta.color } as React.CSSProperties}>
      <article className="lesson" aria-labelledby="lesson-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href={`#/${meta.id}`}>{meta.title[locale]}</a>
          <span aria-hidden="true">›</span>
          <span>
            {String(ch.n).padStart(2, '0')} · {groupOf(meta, ch.n)}
          </span>
        </nav>
        <div className="title-row">
          <h1 id="lesson-title">{lesson.meta.title}</h1>
          {isRead && <DoneStamp day={doneDate(key)} fresh={!wasRead} />}
        </div>
        <p className="lesson-sum">{lesson.meta.summary}</p>
        <p className="lesson-meta">
          {lesson.meta.minutes} {t('minutes')}
          {info.runnable > 0 && ` · ${info.runnable} ${t('examples')}`}
        </p>
        <ChapterProgress id={key} headings={info.headings.map((h) => h.id)} questions={quizSize(lesson)} examples={info.runnable} />
        <LessonBody segments={lesson.segments} lang="python" id={`${meta.id}-${slug}`} track={key} />
        <p className="read-row">
          <button type="button" className={`btn ${isRead ? '' : 'ghost'}`} aria-pressed={isRead} onClick={() => toggleRead(key)}>
            {isRead ? `✓ ${t('done')}` : t('markDone')}
          </button>
        </p>
        {!next && (
          <>
            <p className="git-end">{t('trackEnd')}</p>
            <Further meta={meta} />
          </>
        )}
        <nav className="pager" aria-label={`${t('previous')} / ${t('next')}`}>
          {prev ? (
            <a href={`#/${meta.id}/${prev.slug}`} className="prev">
              <span>{t('previous')}</span>
              {prev[locale].title}
            </a>
          ) : (
            <span />
          )}
          {next && (
            <a href={`#/${meta.id}/${next.slug}`} className="next">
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
                    href={`#/${meta.id}/${slug}`}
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
        <nav aria-labelledby="track-ch-h" className="other-langs">
          <h2 id="track-ch-h">{meta.title[locale]}</h2>
          <ul>
            {chapters.map((g) => (
              <li key={g.slug}>
                {g.slug === slug ? (
                  <strong aria-current="page">{g[locale].title}</strong>
                ) : (
                  <a href={`#/${meta.id}/${g.slug}`}>
                    {g[locale].title}
                    {read.has(trackKey(meta.id, g.slug)) && <DoneSeal day={doneDate(trackKey(meta.id, g.slug))} />}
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
