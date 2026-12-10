import { useEffect, useState } from 'react';
import LangDot from '../components/LangDot';
import LessonBody from '../components/LessonBody';
import Runnable from '../components/Runnable';
import { loadProjectCode, loadProjectDoc, projectOf } from '../content';
import { t, useLocale } from '../i18n';
import { LANG, LANGS, type LangId } from '../langs';
import type { Lesson } from '../lib/lesson';

export default function Project({ lang }: { lang?: LangId }) {
  const locale = useLocale();
  const available = LANGS.filter((l) => projectOf(l.id));
  const current = lang && projectOf(lang) ? lang : available[0]?.id;
  const [doc, setDoc] = useState<Lesson | null>(null);
  const [code, setCode] = useState<string | null>(null);
  useEffect(() => {
    if (!current) return;
    let live = true;
    void Promise.all([loadProjectDoc(current, locale), loadProjectCode(current)]).then(([d, c]) => {
      if (!live) return;
      setDoc(d);
      setCode(c);
    });
    return () => void (live = false);
  }, [current, locale]);
  return (
    <div className="project" style={current ? ({ '--accent': LANG[current].color } as React.CSSProperties) : undefined}>
      <header className="page-head">
        <h1>{t('projectTitle')}</h1>
        <p>{t('projectText')}</p>
        <div className="chips" role="group" aria-label={t('languages')}>
          {LANGS.map((l) =>
            projectOf(l.id) ? (
              <a key={l.id} className="chip" href={`#/project/${l.id}`} aria-current={l.id === current ? 'true' : undefined}>
                <LangDot lang={l.id} />
                {l.name}
              </a>
            ) : (
              <span key={l.id} className="chip is-missing" title={t('notWrittenYet')}>
                <LangDot lang={l.id} />
                {l.name}
              </span>
            ),
          )}
        </div>
      </header>
      {current && doc && (
        <article className="lesson project-doc">
          <LessonBody segments={doc.segments} lang={current} id={`project-${current}`} />
          {code && (
            <section aria-labelledby="full-h">
              <h2 id="full-h">{t('fullProgram')}</h2>
              <Runnable lang={current} code={code} stdin={projectOf(current)!.stdin} title={projectOf(current)!.file} index={99} />
            </section>
          )}
        </article>
      )}
    </div>
  );
}
