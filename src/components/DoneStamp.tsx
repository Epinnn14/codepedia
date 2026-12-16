import { useId } from 'react';
import { t, useLocale } from '../i18n';

/** "16 Dec 2026" / "16 Des 2026" */
export function formatDay(day: string | undefined, locale: 'en' | 'id'): string {
  if (!day) return '';
  const d = new Date(`${day}T12:00:00`);
  return Number.isNaN(d.getTime()) ? '' : d.toLocaleDateString(locale === 'id' ? 'id-ID' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
}

/**
 * The mark of a finished chapter: an ink stamp like the ones libraries press into a book, with the
 * day it was finished around the edge. `fresh` presses it in with a short animation.
 */
export function DoneStamp({ day, fresh }: { day?: string; fresh?: boolean }) {
  const locale = useLocale();
  const id = useId().replace(/:/g, '');
  const date = formatDay(day, locale);
  return (
    <div className={`done-stamp${fresh ? ' is-fresh' : ''}`} role="img" aria-label={date ? `${t('doneStamp')}, ${date}` : t('doneStamp')}>
      <svg viewBox="0 0 120 120" aria-hidden="true">
        <defs>
          <path id={`top-${id}`} d="M 18,60 A 42,42 0 0 1 102,60" />
          <path id={`bot-${id}`} d="M 14,60 A 46,46 0 0 0 106,60" />
        </defs>
        <circle cx="60" cy="60" r="56" className="ds-ring" />
        <circle cx="60" cy="60" r="49" className="ds-ring thin" />
        <text className="ds-arc">
          <textPath href={`#top-${id}`} startOffset="50%" textAnchor="middle">codepedia</textPath>
        </text>
        {date && (
          <text className="ds-arc">
            <textPath href={`#bot-${id}`} startOffset="50%" textAnchor="middle">{date}</textPath>
          </text>
        )}
        <path d="M40 58 l13 13 l27 -28" className="ds-check" />
        <text x="60" y="88" textAnchor="middle" className="ds-word">{t('doneStamp').toUpperCase()}</text>
      </svg>
    </div>
  );
}

/** The small seal next to a finished chapter in a list. */
export function DoneSeal({ day }: { day?: string }) {
  const locale = useLocale();
  const date = formatDay(day, locale);
  const label = date ? `${t('doneStamp')} · ${date}` : t('doneStamp');
  return (
    <span className="done-seal" role="img" aria-label={label} title={label}>
      <svg viewBox="0 0 24 24" aria-hidden="true">
        <path
          className="seal-shape"
          d="M12 1.5l2.1 1.6 2.6-.4 1 2.4 2.4 1-.4 2.6 1.6 2.1-1.6 2.1.4 2.6-2.4 1-1 2.4-2.6-.4L12 20.1l-2.1-1.6-2.6.4-1-2.4-2.4-1 .4-2.6L2.7 10.8l1.6-2.1-.4-2.6 2.4-1 1-2.4 2.6.4z"
        />
        <path className="seal-check" d="M7.6 11.2l3 3 5.8-6" />
      </svg>
    </span>
  );
}
