import { useEffect, useRef, useState } from 'react';
import { chapterProgress, markSeen, useChapter } from '../lib/chapter';
import { t, useLocale } from '../i18n';
import { doneDate, markRead, useRead } from '../store';
import { DoneSeal, formatDay } from './DoneStamp';

/**
 * A bar that stays at the top of an open chapter: how much of it has been read, the quiz answers,
 * and whether an example was run. Everything is saved as it happens, and the chapter is marked as
 * finished on its own once every section is read and the whole quiz is answered.
 */
export default function ChapterProgress({ id, headings, questions, examples }: { id: string; headings: string[]; questions: number; examples: number }) {
  const locale = useLocale();
  const state = useChapter(id);
  const read = useRead();
  const done = read.has(id);
  const p = chapterProgress(state, headings, questions);
  const [justDone, setJustDone] = useState(false);
  const wasComplete = useRef(p.complete);

  // a section counts as read once its heading has scrolled into the upper part of the screen
  useEffect(() => {
    const els = headings.map((h) => document.getElementById(h)).filter((e): e is HTMLElement => !!e);
    if (!('IntersectionObserver' in window)) return;
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) if (e.isIntersecting || e.boundingClientRect.top < 0) markSeen(id, e.target.id);
      },
      { rootMargin: '0px 0px -35% 0px' },
    );
    els.forEach((e) => io.observe(e));
    return () => io.disconnect();
  }, [id, headings.join('|')]);

  useEffect(() => {
    if (p.complete && !wasComplete.current && !done) {
      markRead(id);
      setJustDone(true);
    }
    wasComplete.current = p.complete;
  }, [p.complete, done, id]);

  const pct = done ? 100 : p.pct;
  return (
    <div className={`ch-progress${done ? ' is-done' : ''}`} role="region" aria-label={t('chapterProgress')}>
      <div className="chp-row">
        <span className="chp-label">{t('chapterProgress')}</span>
        <span className="chp-bar" role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={pct} aria-label={t('chapterProgress')}>
          <span style={{ width: `${pct}%` }} />
        </span>
        <strong className="chp-pct">{pct}%</strong>
      </div>
      <div className="chp-row chp-steps">
        <span className={p.seen === headings.length ? 'is-ok' : ''}>{t('chpSections', { n: p.seen, total: headings.length })}</span>
        {questions > 0 && <span className={p.answered === questions ? 'is-ok' : ''}>{t('chpQuiz', { n: p.answered, total: questions })}</span>}
        {examples > 0 && <span className={state.ran ? 'is-ok' : ''}>{state.ran ? t('chpRan') : t('chpNotRan')}</span>}
        {done ? (
          <span className="chp-done" role="status">
            <DoneSeal day={doneDate(id)} /> {justDone ? t('chpJustDone') : t('chpDoneOn', { date: formatDay(doneDate(id), locale) || '' })}
          </span>
        ) : (
          <span className="chp-hint">{t('chpHint')}</span>
        )}
      </div>
    </div>
  );
}
