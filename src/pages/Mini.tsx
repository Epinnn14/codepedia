import { useEffect, useState } from 'react';
import LangDot from '../components/LangDot';
import Markdown from '../components/Markdown';
import { type Level, levelUnlocked, loadMini, miniKey } from '../content';
import { t, useLocale } from '../i18n';
import { LANG, type LangId } from '../langs';
import type { Exam as ExamT } from '../lib/lesson';
import { markPassed, usePassed } from '../store';
import { Locked, Task } from './Exam';

/**
 * The mini project of a level: one bigger program that combines the level's chapters. It reuses the
 * exam task (tests, hints, model solution) and marks the level's mini project as done when it passes.
 */
export default function Mini({ lang, level }: { lang: LangId; level: Level }) {
  const locale = useLocale();
  const passedSet = usePassed();
  const id = miniKey(lang, level);
  const [mini, setMini] = useState<ExamT | null | 'loading'>('loading');
  useEffect(() => {
    let live = true;
    setMini('loading');
    void loadMini(lang, level, locale).then((m) => live && setMini(m));
    return () => void (live = false);
  }, [lang, level, locale]);
  const title = mini && mini !== 'loading' ? mini.title ?? '' : '';
  useEffect(() => {
    if (title) document.title = `${title} · ${LANG[lang].name} · codepedia`;
  }, [title, lang]);

  if (!levelUnlocked(passedSet, lang, level)) return <Locked lang={lang} level={level} />;
  if (mini === 'loading') return <p className="loading">…</p>;
  if (!mini || !mini.tasks[0]) {
    return (
      <div className="panel soon">
        <h1>{t('notFound')}</h1>
        <a href={`#/${lang}`}>{LANG[lang].name}</a>
      </div>
    );
  }
  const done = passedSet.has(id);
  return (
    <div className="lesson-wrap exam-wrap" style={{ '--accent': LANG[lang].color } as React.CSSProperties}>
      <article className="lesson exam mini" aria-labelledby="mini-title">
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href={`#/${lang}`}>
            <LangDot lang={lang} />
            {LANG[lang].name}
          </a>
          <span aria-hidden="true">›</span>
          <span>{t(level)}</span>
          <span aria-hidden="true">›</span>
          <span>{t('miniProject')}</span>
        </nav>
        <h1 id="mini-title">{title}</h1>
        {mini.intro && <Markdown text={mini.intro} />}
        <p className={`exam-status ${done ? 'is-passed' : ''}`} role="status">
          <strong>{done ? `✓ ${t('miniDone')}` : t('miniStatus')}</strong>
        </p>
        <Task
          key={`${locale}-${level}`}
          lang={lang}
          task={mini.tasks[0]}
          n={1}
          from={t(level)}
          storeKey={`mini:${lang}/${level}`}
          passed={done}
          onResult={(ok) => ok && markPassed(id)}
        />
        <p>
          <a href={`#/${lang}`}>← {t('backToLang', { lang: LANG[lang].name })}</a>
        </p>
      </article>
    </div>
  );
}
