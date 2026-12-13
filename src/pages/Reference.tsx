import { useEffect } from 'react';
import LangDot from '../components/LangDot';
import { CONCEPTS, TOPICS } from '../content';
import { referenceOf } from '../reference-data';
import { highlight } from '../highlight';
import { useLanguages } from '../editor-langs';
import { t, useLocale } from '../i18n';
import { LANG, LANGS, type LangId } from '../langs';
import { useRoute } from '../router';

/**
 * The syntax of every concept. #/reference/python shows one language; #/reference?langs=go,rust
 * puts up to three side by side, with the language named above every column and every snippet.
 */
export default function Reference({ lang }: { lang?: string }) {
  useLanguages(); // render again when a grammar for highlighting arrives
  const locale = useLocale();
  const { query } = useRoute();
  const withRef = LANGS.filter((l) => Object.keys(referenceOf(l.id)).length);
  const has = (x: string): x is LangId => x in LANG && withRef.some((l) => l.id === x);
  const many = !lang && query.has('langs');
  const single: LangId = lang && has(lang) ? lang : withRef[0]?.id ?? 'python';
  const picked: LangId[] = many ? (query.get('langs') ?? '').split(',').filter(has).slice(0, 3) : [single];
  useEffect(() => {
    document.title = `${many ? t('referenceTitle') : t('referenceOf', { lang: LANG[single].name })} · codepedia`;
  }, [many, single, locale]);

  const toggle = (id: LangId) => {
    const next = picked.includes(id) ? picked.filter((x) => x !== id) : [...picked, id].slice(-3);
    location.hash = `/reference?langs=${next.join(',')}`;
  };
  return (
    <div className="reference">
      <header className="page-head">
        <h1>
          {many ? (
            t('referenceTitle')
          ) : (
            <>
              <LangDot lang={single} />
              {t('referenceOf', { lang: LANG[single].name })}
            </>
          )}
        </h1>
        <p>{many ? t('referenceManyText') : t('referenceOneText')}</p>
        <div className="seg ref-mode" role="group" aria-label={t('referenceMode')}>
          <a href={`#/reference/${picked[0] ?? single}`} aria-current={!many ? 'true' : undefined}>
            {t('referenceOne')}
          </a>
          <a href={`#/reference?langs=${(picked.length ? picked : [single]).join(',')}`} aria-current={many ? 'true' : undefined}>
            {t('referenceMany')}
          </a>
        </div>
        <div className="chips" role="group" aria-label={t('languages')}>
          {LANGS.map((l) => {
            const ok = withRef.some((x) => x.id === l.id);
            const on = picked.includes(l.id);
            return many ? (
              <button key={l.id} type="button" className="chip" aria-pressed={on} disabled={!ok} onClick={() => toggle(l.id)}>
                <LangDot lang={l.id} />
                {l.name}
              </button>
            ) : (
              <a key={l.id} className="chip" href={`#/reference/${l.id}`} aria-current={on ? 'true' : undefined}>
                <LangDot lang={l.id} />
                {l.name}
              </a>
            );
          })}
        </div>
      </header>
      {picked.length === 0 ? (
        <p className="panel">{t('referenceManyText')}</p>
      ) : (
        <div className={`ref-table ${many ? 'is-many' : 'is-one'}`} style={{ '--cols': picked.length } as React.CSSProperties}>
          {many && (
            <div className="ref-head" aria-hidden="true">
              <span />
              <div className="ref-cells">
                {picked.map((id) => (
                  <span key={id} className="ref-col" style={{ '--accent': LANG[id].color } as React.CSSProperties}>
                    <LangDot lang={id} />
                    {LANG[id].name}
                  </span>
                ))}
              </div>
            </div>
          )}
          {TOPICS.map((tp) => {
            const list = CONCEPTS.filter((c) => c.topic === tp.slug);
            if (!list.length) return null;
            return (
              <section key={tp.slug} aria-labelledby={`r-${tp.slug}`}>
                <h2 id={`r-${tp.slug}`}>{tp.title[locale]}</h2>
                {list.map((c) => (
                  <div key={c.id} className="ref-row">
                    <h3>
                      <a href={`#/difference/${c.id}`}>{c.title[locale]}</a>
                    </h3>
                    <div className="ref-cells">
                      {picked.map((id) => {
                        const code = referenceOf(id)[c.id];
                        return (
                          <div key={id} className="ref-cell" style={{ '--accent': LANG[id].color } as React.CSSProperties}>
                            <span className="ref-lang">
                              <LangDot lang={id} />
                              {LANG[id].name}
                            </span>
                            {code ? (
                              <pre className="code-static">
                                <code dangerouslySetInnerHTML={{ __html: highlight(code.replace(/\n$/, ''), id) }} />
                              </pre>
                            ) : (
                              <p className="muted small">{t('notWrittenYet')}</p>
                            )}
                          </div>
                        );
                      })}
                    </div>
                  </div>
                ))}
              </section>
            );
          })}
        </div>
      )}
    </div>
  );
}
